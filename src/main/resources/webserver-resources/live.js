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

			var stuck = log.scrollHeight - log.scrollTop - log.clientHeight < 40;
			log.insertAdjacentHTML( "beforeend", event.data );
			room.dataset.after = event.lastEventId;

			var added = log.lastElementChild;
			added.classList.add( "is-new" );
			setTimeout( function() { added.classList.remove( "is-new" ); }, 1600 );

			if( stuck ) {
				log.scrollTop = log.scrollHeight;
			}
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
			note.textContent = response.status === 429 ? "Not so fast. Give it a second." : response.ok ? "" : "That didn't go through (" + response.status + ").";
			return response;
		} ).catch( function() {
			note.textContent = "That didn't go through. Is the server up?";
		} );
	}

	form.addEventListener( "submit", function( event ) {
		event.preventDefault();
		var name = form.elements.name.value.trim();
		var text = form.elements.text;

		try {
			localStorage.setItem( "live-name", name );
		}
		catch( e ) {}

		post( "/live/say", { name: name, text: text.value } ).then( function( response ) {
			if( response && response.ok ) {
				text.value = "";
			}
		} );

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

	function megabytes( bytes ) {
		return Math.round( bytes / 1048576 ) + " MB";
	}

	log.scrollTop = log.scrollHeight;
	connect();
} )();
