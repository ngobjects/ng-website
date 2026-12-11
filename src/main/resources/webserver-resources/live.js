/*
 * Baðstofan, the live room on /live. Opens the room's event stream and keeps the page up to date from it: messages, reactions, who's here, and the server's pulse.
 * Saying something and reacting are plain POSTs; what comes of them arrives over the stream, for everyone at once, ourselves included.
 */
( function() {
	var room = document.querySelector( ".live" );

	if( !room || !window.EventSource ) {
		return;
	}

	var log = room.querySelector( ".live-log" );
	var form = room.querySelector( ".live-say" );
	var floats = room.querySelector( ".live-float" );
	var wire = room.querySelector( "[data-live=wire]" );
	var spark = room.querySelector( "[data-live=spark]" );
	var state = room.querySelector( "[data-live=state]" );
	var note = room.querySelector( "[data-live=note]" );
	var still = window.matchMedia( "(prefers-reduced-motion: reduce)" );

	var heap = [];
	var wireLines = [];
	var source;

	function live( name ) {
		return room.querySelectorAll( "[data-live=" + name + "], [data-pulse=" + name + "]" );
	}

	function set( name, value ) {
		live( name ).forEach( function( e ) { e.textContent = value; } );
	}

	function connect() {
		source = new EventSource( "/live/stream?after=" + room.dataset.after );
		room.classList.remove( "is-live" );
		set( "state", "Connecting…" );

		source.onopen = function() {
			room.classList.add( "is-live" );
			set( "state", "Live" );
		};

		source.onerror = function() {
			room.classList.remove( "is-live" );

			// The browser reconnects by itself, unless the server turned us away (the room's full)
			if( source.readyState === EventSource.CLOSED ) {
				set( "state", "The room's full. Trying again shortly…" );
				setTimeout( connect, 30000 );
			}
			else {
				set( "state", "Reconnecting…" );
			}
		};

		[ "message", "presence", "pulse", "react" ].forEach( function( name ) {
			source.addEventListener( name, function( event ) {
				onWire( name, event );
				handlers[ name ]( event );
			} );
		} );
	}

	var handlers = {
		message: function( event ) {
			// A reconnect may resend what we already have
			if( document.getElementById( "m" + event.lastEventId ) ) {
				return;
			}

			log.insertAdjacentHTML( "beforeend", event.data );
			room.dataset.after = event.lastEventId;

			var added = log.lastElementChild;
			added.classList.add( "is-new" );
			setTimeout( function() { added.classList.remove( "is-new" ); }, 1600 );

			follow();
		},

		presence: function( event ) {
			set( "here", event.data );
		},

		pulse: function( event ) {
			var p = JSON.parse( event.data );
			set( "uptime", duration( p.uptime ) );
			set( "here", p.here );
			set( "threads", p.threads );
			set( "load", p.load.toFixed( 2 ) + " on " + p.cpus + " cores" );
			set( "events", p.events.toLocaleString( "en" ) );
			set( "streams", p.streams.toLocaleString( "en" ) );
			set( "heap", megabytes( p.heapUsed ) + " of " + megabytes( p.heapTotal ) + " · Java " + p.java );

			// Against the heap the JVM has taken, which moves; the max is usually far off
			heap.push( p.heapUsed / p.heapTotal );

			if( heap.length > 60 ) {
				heap.shift();
			}

			spark.setAttribute( "points", heap.map( function( v, i ) {
				return ( i * 2 ).toFixed( 1 ) + "," + ( 31 - v * 30 ).toFixed( 1 );
			} ).join( " " ) );
		},

		react: function( event ) {
			var reaction = room.querySelector( "[data-reaction=" + event.data + "]" );

			if( !reaction ) {
				return;
			}

			var count = reaction.querySelector( ".live-count" );
			count.textContent = Number( count.textContent ) + 1;
			reaction.classList.remove( "is-bumped" );
			void reaction.offsetWidth;
			reaction.classList.add( "is-bumped" );

			// Reactions float up the page, unless the visitor would rather things kept still
			if( !still.matches ) {
				var e = document.createElement( "span" );
				e.textContent = reaction.querySelector( ".live-emoji" ).textContent;
				e.style.left = ( 8 + Math.random() * 84 ) + "%";
				e.style.setProperty( "--drift", ( Math.random() * 80 - 40 ).toFixed( 0 ) + "px" );
				floats.appendChild( e );
				setTimeout( function() { e.remove(); }, 3000 );
			}
		}
	};

	/**
	 * Shows the event as it came over the wire. The browser hides the raw stream from us, so it's put back together from the event's fields.
	 */
	function onWire( name, event ) {
		var lines = [];

		if( name === "message" ) {
			lines.push( "id: " + event.lastEventId );
		}

		lines.push( "event: " + name );
		event.data.split( "\n" ).forEach( function( line ) {
			lines.push( "data: " + ( line.length > 72 ? line.slice( 0, 71 ) + "…" : line ) );
		} );

		wireLines.push( lines.join( "\n" ) );

		if( wireLines.length > 5 ) {
			wireLines.shift();
		}

		wire.textContent = wireLines.join( "\n\n" );
	}

	function post( url, body ) {
		return fetch( url, {
			method: "POST",
			headers: { "Content-Type": "application/x-www-form-urlencoded" },
			body: new URLSearchParams( body )
		} ).then( function( response ) {
			note.textContent = complaint( response.status );
			return response;
		} ).catch( function() {
			note.textContent = "That didn't go through. Is the server up?";
		} );
	}

	function complaint( status ) {
		return status === 429 ? "Not so fast. Give it a few seconds." :
			status === 413 ? "That image is too large." :
			status === 415 ? "That's not an image the server can read. Try a JPEG, PNG or GIF." :
			status >= 200 && status < 300 ? "" : "That didn't go through (" + status + ").";
	}

	/*
	 * Images: pasted, dropped or picked. The browser shrinks them before they're sent (it reads more formats than the server, and turns phone photos the right way up), then they go with the message as a multipart form.
	 */
	var MAX_SIDE = 1600;
	var attached = null;
	var attachedBox = room.querySelector( "[data-live=attached]" );
	var picker = form.elements.image;

	function attach( file ) {
		if( !file || !/^image\//.test( file.type ) ) {
			note.textContent = "That's not an image.";
			return;
		}

		note.textContent = "Getting the image ready…";

		shrink( file ).then( function( blob ) {
			attached = blob;
			attachedBox.querySelector( "img" ).src = URL.createObjectURL( blob );
			live( "attached-info" ).forEach( function( e ) { e.textContent = kilobytes( blob.size ) + ( blob.size < file.size ? ", shrunk from " + kilobytes( file.size ) : "" ); } );
			attachedBox.hidden = false;
			note.textContent = "";
			form.elements.text.focus();
		} );
	}

	function detach() {
		if( attached ) {
			URL.revokeObjectURL( attachedBox.querySelector( "img" ).src );
		}

		attached = null;
		attachedBox.hidden = true;
	}

	/**
	 * @return A promise of the image at most MAX_SIDE across, as a JPEG (or a PNG, if it was one). The file as it is if the browser can't read it; the server then says what it thinks.
	 */
	function shrink( file ) {
		if( !window.createImageBitmap ) {
			return Promise.resolve( file );
		}

		return createImageBitmap( file, { imageOrientation: "from-image" } ).then( function( bitmap ) {
			var scale = Math.min( 1, MAX_SIDE / Math.max( bitmap.width, bitmap.height ) );

			// Already small enough, in a format the server reads: sent as it is (the server draws it anew anyway)
			if( scale === 1 && file.size < 2 * 1024 * 1024 && /^image\/(jpeg|png)$/.test( file.type ) ) {
				bitmap.close();
				return file;
			}

			var canvas = document.createElement( "canvas" );
			canvas.width = Math.round( bitmap.width * scale );
			canvas.height = Math.round( bitmap.height * scale );
			canvas.getContext( "2d" ).drawImage( bitmap, 0, 0, canvas.width, canvas.height );
			bitmap.close();

			return new Promise( function( resolve ) {
				canvas.toBlob( function( blob ) { resolve( blob || file ); }, file.type === "image/png" ? "image/png" : "image/jpeg", 0.88 );
			} );
		} ).catch( function() {
			return file;
		} );
	}

	picker.addEventListener( "change", function() {
		attach( picker.files[ 0 ] );
		picker.value = "";
	} );

	attachedBox.querySelector( "[data-live=detach]" ).addEventListener( "click", detach );

	window.addEventListener( "paste", function( event ) {
		var items = event.clipboardData ? Array.prototype.slice.call( event.clipboardData.items ) : [];
		var image = items.filter( function( item ) { return item.kind === "file" && /^image\//.test( item.type ); } )[ 0 ];

		if( image ) {
			event.preventDefault();
			attach( image.getAsFile() );
		}
	} );

	// Dropping: the whole window takes the image, with a sign saying so while it's dragged over
	var dragging = 0;

	function carriesFiles( event ) {
		return event.dataTransfer && Array.prototype.indexOf.call( event.dataTransfer.types, "Files" ) !== -1;
	}

	window.addEventListener( "dragenter", function( event ) {
		if( carriesFiles( event ) ) {
			dragging++;
			room.classList.add( "is-dropping" );
		}
	} );

	window.addEventListener( "dragleave", function( event ) {
		if( carriesFiles( event ) && --dragging <= 0 ) {
			dragging = 0;
			room.classList.remove( "is-dropping" );
		}
	} );

	window.addEventListener( "dragover", function( event ) {
		if( carriesFiles( event ) ) {
			event.preventDefault();
		}
	} );

	window.addEventListener( "drop", function( event ) {
		if( carriesFiles( event ) ) {
			event.preventDefault();
			dragging = 0;
			room.classList.remove( "is-dropping" );
			attach( event.dataTransfer.files[ 0 ] );
		}
	} );

	/*
	 * Saying something: always a multipart form, with or without an image, sent with XMLHttpRequest so we can show the upload's progress
	 */
	form.addEventListener( "submit", function( event ) {
		event.preventDefault();
		var name = form.elements.name.value.trim();
		var text = form.elements.text;

		if( !text.value.trim() && !attached ) {
			text.focus();
			return;
		}

		try {
			localStorage.setItem( "live-name", name );
		}
		catch( e ) {}

		var data = new FormData();
		data.append( "name", name );
		data.append( "text", text.value );

		if( attached ) {
			data.append( "image", attached, attached.type === "image/png" ? "image.png" : "image.jpg" );
		}

		var request = new XMLHttpRequest();
		request.open( "POST", "/live/say" );

		if( attached ) {
			request.upload.onprogress = function( e ) {
				if( e.lengthComputable ) {
					note.textContent = "Sending… " + Math.round( e.loaded / e.total * 100 ) + "%";
				}
			};
		}

		request.onload = function() {
			note.textContent = complaint( request.status );

			if( request.status >= 200 && request.status < 300 ) {
				text.value = "";
				detach();
			}
		};

		request.onerror = function() {
			note.textContent = "That didn't go through. Is the server up?";
		};

		request.send( data );
		text.focus();
	} );

	room.querySelectorAll( "[data-reaction]" ).forEach( function( button ) {
		button.addEventListener( "click", function() {
			post( "/live/react", { reaction: button.dataset.reaction } );
		} );
	} );

	try {
		form.elements.name.value = localStorage.getItem( "live-name" ) || "";
	}
	catch( e ) {}

	function duration( seconds ) {
		var d = Math.floor( seconds / 86400 ), h = Math.floor( seconds % 86400 / 3600 ), m = Math.floor( seconds % 3600 / 60 ), s = seconds % 60;
		return d ? d + "d " + h + "h" : h ? h + "h " + m + "m" : m ? m + "m " + s + "s" : s + "s";
	}

	function kilobytes( bytes ) {
		return Math.round( bytes / 1024 ) + " KB";
	}

	function megabytes( bytes ) {
		return Math.round( bytes / 1048576 ) + " MB";
	}

	/*
	 * The log follows the conversation, staying at the bottom as messages come in and their images load, unless the visitor has scrolled up to read
	 */
	var atBottom = true;

	function follow() {
		if( atBottom ) {
			log.scrollTop = log.scrollHeight;
		}
	}

	log.addEventListener( "scroll", function() {
		atBottom = log.scrollHeight - log.scrollTop - log.clientHeight < 40;
	} );

	// Image loads don't bubble, but they can be caught on the way down
	log.addEventListener( "load", follow, true );

	follow();
	connect();
} )();
