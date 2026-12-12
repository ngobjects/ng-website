package ng.website;

import java.io.IOException;
import java.io.InputStream;
import java.io.InterruptedIOException;
import java.io.UncheckedIOException;
import java.lang.management.ManagementFactory;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.time.Instant;
import java.time.ZoneId;
import java.time.format.DateTimeFormatter;
import java.util.ArrayDeque;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.concurrent.BlockingQueue;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.CopyOnWriteArraySet;
import java.util.concurrent.Executors;
import java.util.concurrent.LinkedBlockingQueue;
import java.util.concurrent.ScheduledExecutorService;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicLong;
import java.util.function.Function;

import ng.appserver.http.NGRequest;
import ng.appserver.http.NGRequestBody;
import ng.appserver.http.NGResponse;
import ng.appserver.http.NGResponses;

/**
 * Baðstofan, the site's live room: everyone on /live holds one server-sent event stream from here, and gets the room's messages, reactions, head count and the server's pulse over it.
 *
 * Each stream is an InputStream the adaptor reads until it ends, with the events queued on it. The adaptor blocks a thread on every open stream, so there's a cap on them.
 */

public class Live {

	/**
	 * How many streams may be open at once. Each one holds an adaptor thread.
	 */
	private static final int MAX_LISTENERS = 48;

	/**
	 * Events a stream may have waiting before we take it for dead and close it
	 */
	private static final int MAX_QUEUED = 64;

	private static final int MAX_MESSAGES = 50;
	private static final int MAX_NAME_LENGTH = 24;
	private static final int MAX_TEXT_LENGTH = 280;

	/**
	 * The largest upload we'll read. The browser shrinks images before sending them, so this is for the ones it couldn't.
	 */
	private static final int MAX_UPLOAD_LENGTH = 12 * 1024 * 1024;

	/**
	 * The longest a form field's value may be, read from a multipart body
	 */
	private static final int MAX_FIELD_LENGTH = 4 * 1024;

	private static final Duration MESSAGE_INTERVAL = Duration.ofSeconds( 2 );
	private static final Duration IMAGE_INTERVAL = Duration.ofSeconds( 10 );
	private static final Duration REACTION_INTERVAL = Duration.ofMillis( 200 );

	/**
	 * The reactions anyone can send, by the key that's sent
	 */
	public static final List<Reaction> REACTIONS = List.of(
			new Reaction( "wave", "👋", "Wave" ),
			new Reaction( "heart", "❤️", "Love it" ),
			new Reaction( "party", "🎉", "Celebrate" ),
			new Reaction( "mind", "🤯", "Mind blown" ),
			new Reaction( "shark", "🦈", "Hákarl" ) );

	public record Reaction( String key, String emoji, String label ) {}

	/**
	 * A message said in the room, with an image or without (null)
	 */
	public record Message( long id, String name, String text, LiveImage image, Instant time ) {

		private static final DateTimeFormatter TIME = DateTimeFormatter.ofPattern( "HH:mm" ).withZone( ZoneId.of( "Atlantic/Reykjavik" ) );

		public String timeString() {
			return TIME.format( time );
		}

		public String isoTime() {
			return time.toString();
		}

		/**
		 * @return The name's colour: a hue picked from the name, so the same name keeps its colour
		 */
		public String style() {
			return "--hue: " + Math.floorMod( name.hashCode() * 37, 360 );
		}

		public String elementID() {
			return "m" + id;
		}

		public boolean hasImage() {
			return image != null;
		}

		public boolean hasText() {
			return !text.isEmpty();
		}

		public String imageURL() {
			return "/live/image/" + id;
		}

		public String imageAlt() {
			return "An image from " + name;
		}
	}

	private static final Instant STARTED = Instant.now();

	private static final Set<Listener> _listeners = new CopyOnWriteArraySet<>();
	private static final ArrayDeque<Message> _messages = new ArrayDeque<>();
	private static final AtomicLong _lastMessageID = new AtomicLong();
	private static final AtomicLong _eventsSent = new AtomicLong();
	private static final AtomicLong _streamsServed = new AtomicLong();
	private static final Map<String, Instant> _lastSaid = new ConcurrentHashMap<>();
	private static final Map<String, Instant> _lastReacted = new ConcurrentHashMap<>();
	private static final Map<String, Instant> _lastImage = new ConcurrentHashMap<>();

	static {
		final ScheduledExecutorService timer = Executors.newSingleThreadScheduledExecutor( Thread.ofVirtual().name( "live-timer" ).factory() );

		// The pulse goes out every other second, to whoever's there
		timer.scheduleAtFixedRate( () -> {
			if( !_listeners.isEmpty() ) {
				broadcast( "pulse", null, pulse() );
			}
		}, 2, 2, TimeUnit.SECONDS );

		// A comment every fifteen seconds keeps quiet streams open, and finds the ones whose browsers have gone
		timer.scheduleAtFixedRate( () -> {
			for( final Listener listener : _listeners ) {
				listener.send( ": ping\n\n" );
			}

			final Instant hourAgo = Instant.now().minus( Duration.ofHours( 1 ) );
			_lastSaid.values().removeIf( hourAgo::isAfter );
			_lastReacted.values().removeIf( hourAgo::isAfter );
			_lastImage.values().removeIf( hourAgo::isAfter );
		}, 15, 15, TimeUnit.SECONDS );
	}

	/**
	 * @return A stream of the room's events, starting with the messages said after the one with the request's "after" id, rendered by the given function
	 */
	public static NGResponse stream( final NGRequest request, final Function<Message, String> renderer ) {
		if( _listeners.size() >= MAX_LISTENERS ) {
			final NGResponse response = NGResponses.of( 503, "The room is full" );
			response.setHeader( "Retry-After", "30" );
			return response;
		}

		final Listener listener = new Listener();
		_streamsServed.incrementAndGet();

		// Tells the browser how long to wait before reconnecting, should the stream drop
		listener.send( "retry: 3000\n\n" );

		// A browser reconnecting by itself sends the id of the last message it got, newer than the page's
		final long after = Math.max( parseLong( request.formValueForKey( "after" ) ), parseLong( request.headerForKey( "Last-Event-ID" ) ) );

		for( final Message message : messages() ) {
			if( message.id() > after ) {
				listener.send( event( "message", String.valueOf( message.id() ), renderer.apply( message ) ) );
			}
		}

		_listeners.add( listener );
		broadcast( "presence", null, String.valueOf( _listeners.size() ) );
		listener.send( event( "pulse", null, pulse() ) );

		final NGResponse response = NGResponses.streaming( listener );
		response.setHeader( "Content-Type", "text/event-stream; charset=utf-8" );
		response.setHeader( "Cache-Control", "no-cache" );

		// Keeps proxies such as nginx from buffering the stream
		response.setHeader( "X-Accel-Buffering", "no" );
		return response;
	}

	/**
	 * Says the request's message in the room, rendered by the given function. The message is a form: a name, a text and an image, any of which may be left out, as long as there's a text or an image.
	 */
	public static NGResponse say( final NGRequest request, final Function<Message, String> renderer ) {
		if( !"POST".equals( request.method() ) ) {
			return NGResponses.of( 405, "POST only" );
		}

		final Said said;

		try {
			said = request.body() instanceof NGRequestBody.Multipart multipart ? readParts( request, multipart ) : new Said( request.formValueForKey( "name" ), request.formValueForKey( "text" ), null );
		}
		catch( final TooLargeException e ) {
			return NGResponses.of( 413, "That's too large" );
		}

		final String name = clean( said.name(), MAX_NAME_LENGTH );
		final String text = clean( said.text(), MAX_TEXT_LENGTH );

		if( text.isEmpty() && said.image() == null ) {
			return NGResponses.of( 400, "Say something" );
		}

		if( tooSoon( _lastSaid, request, MESSAGE_INTERVAL ) || (said.image() != null && tooSoon( _lastImage, request, IMAGE_INTERVAL )) ) {
			return NGResponses.of( 429, "Not so fast" );
		}

		LiveImage image = null;

		if( said.image() != null ) {
			try {
				image = LiveImage.of( said.image() );
			}
			catch( final LiveImage.NotAnImageException e ) {
				return NGResponses.of( 415, e.getMessage() );
			}
		}

		final Message message = new Message( _lastMessageID.incrementAndGet(), name.isEmpty() ? "Gestur" : name, text, image, Instant.now() );

		synchronized( _messages ) {
			_messages.addLast( message );

			while( _messages.size() > MAX_MESSAGES ) {
				_messages.removeFirst();
			}
		}

		broadcast( "message", String.valueOf( message.id() ), renderer.apply( message ) );
		return NGResponses.of( 204, "" );
	}

	/**
	 * @return The image of the message with the id at the end of the request's URL. It's gone once the message is.
	 */
	public static NGResponse image( final NGRequest request ) {
		final long id = parseLong( request.uri().substring( request.uri().lastIndexOf( '/' ) + 1 ) );

		for( final Message message : messages() ) {
			if( message.id() == id && message.image() != null ) {
				final NGResponse response = NGResponses.ok( message.image().bytes() );
				response.setHeader( "Content-Type", message.image().contentType() );
				response.setHeader( "Cache-Control", "public, max-age=3600, immutable" );
				response.setHeader( "X-Content-Type-Options", "nosniff" );
				return response;
			}
		}

		return NGResponses.of( 404, "That image is gone" );
	}

	/**
	 * What was said, as it came in: name and text as sent, the image as uploaded
	 */
	private record Said( String name, String text, byte[] image ) {}

	/**
	 * Thrown when a request carries more than we'll read
	 */
	private static class TooLargeException extends Exception {}

	/**
	 * @return What was said in the request's parts, read as they arrive, so nothing's read past the limits and nothing's kept in temporary files
	 */
	private static Said readParts( final NGRequest request, final NGRequestBody.Multipart multipart ) throws TooLargeException {
		final Long contentLength = request.contentLength();

		if( contentLength != null && contentLength > MAX_UPLOAD_LENGTH + MAX_FIELD_LENGTH * 2 ) {
			throw new TooLargeException();
		}

		String name = null;
		String text = null;
		byte[] image = null;

		for( final NGRequestBody.Multipart.Part part : multipart.incomingParts() ) {
			switch( part.name() == null ? "" : part.name() ) {
				case "name" -> name = new String( readAtMost( part, MAX_FIELD_LENGTH ), StandardCharsets.UTF_8 );
				case "text" -> text = new String( readAtMost( part, MAX_FIELD_LENGTH ), StandardCharsets.UTF_8 );
				case "image" -> {
					final byte[] bytes = readAtMost( part, MAX_UPLOAD_LENGTH );
					image = bytes.length > 0 ? bytes : null;
				}
				default -> {}
			}
		}

		return new Said( name, text, image );
	}

	/**
	 * @return The part's content
	 * @throws TooLargeException if there's more of it than the given number of bytes
	 */
	private static byte[] readAtMost( final NGRequestBody.Multipart.Part part, final int max ) throws TooLargeException {
		try( final InputStream stream = part.stream() ) {
			final byte[] bytes = stream.readNBytes( max + 1 );

			if( bytes.length > max ) {
				throw new TooLargeException();
			}

			return bytes;
		}
		catch( final IOException e ) {
			throw new UncheckedIOException( e );
		}
	}

	/**
	 * Sends the request's reaction to everyone in the room
	 */
	public static NGResponse react( final NGRequest request ) {
		if( !"POST".equals( request.method() ) ) {
			return NGResponses.of( 405, "POST only" );
		}

		final String key = request.formValueForKey( "reaction" );

		if( REACTIONS.stream().noneMatch( r -> r.key().equals( key ) ) ) {
			return NGResponses.of( 400, "No such reaction" );
		}

		if( tooSoon( _lastReacted, request, REACTION_INTERVAL ) ) {
			return NGResponses.of( 429, "Not so fast" );
		}

		broadcast( "react", null, key );
		return NGResponses.of( 204, "" );
	}

	/**
	 * @return The messages in the room, oldest first
	 */
	public static List<Message> messages() {
		synchronized( _messages ) {
			return List.copyOf( _messages );
		}
	}

	public static long lastMessageID() {
		return _lastMessageID.get();
	}

	public static int here() {
		return _listeners.size();
	}

	public static int maxHere() {
		return MAX_LISTENERS;
	}

	/**
	 * @return The server's vital signs, as a JSON object
	 */
	private static String pulse() {
		final Runtime runtime = Runtime.getRuntime();
		final long used = runtime.totalMemory() - runtime.freeMemory();

		return "{\"uptime\":%d,\"heapUsed\":%d,\"heapTotal\":%d,\"heapMax\":%d,\"threads\":%d,\"here\":%d,\"maxHere\":%d,\"events\":%d,\"streams\":%d,\"messages\":%d,\"cpus\":%d,\"load\":%.2f,\"java\":\"%s\"}".formatted(
				Duration.between( STARTED, Instant.now() ).toSeconds(),
				used,
				runtime.totalMemory(),
				runtime.maxMemory(),
				ManagementFactory.getThreadMXBean().getThreadCount(),
				_listeners.size(),
				MAX_LISTENERS,
				_eventsSent.get(),
				_streamsServed.get(),
				_lastMessageID.get(),
				runtime.availableProcessors(),
				Math.max( 0, ManagementFactory.getOperatingSystemMXBean().getSystemLoadAverage() ),
				Runtime.version().feature() );
	}

	private static void broadcast( final String name, final String id, final String data ) {
		final String event = event( name, id, data );

		for( final Listener listener : _listeners ) {
			listener.send( event );
		}
	}

	/**
	 * @return An event in the event stream format. Every line of the data gets its own "data:" field.
	 */
	private static String event( final String name, final String id, final String data ) {
		final StringBuilder b = new StringBuilder();

		if( id != null ) {
			b.append( "id: " ).append( id ).append( '\n' );
		}

		b.append( "event: " ).append( name ).append( '\n' );

		for( final String line : data.split( "\r?\n", -1 ) ) {
			b.append( "data: " ).append( line ).append( '\n' );
		}

		return b.append( '\n' ).toString();
	}

	/**
	 * @return true if the request's sender did this less than the given interval ago, and if not, notes that they did it now
	 */
	private static boolean tooSoon( final Map<String, Instant> last, final NGRequest request, final Duration interval ) {
		final Instant now = Instant.now();
		final Instant previous = last.put( sender( request ), now );
		return previous != null && previous.plus( interval ).isAfter( now );
	}

	/**
	 * @return The address the request came from. Behind a proxy that's the first address in X-Forwarded-For.
	 */
	private static String sender( final NGRequest request ) {
		final String forwarded = request.headerForKey( "X-Forwarded-For" );

		if( forwarded != null && !forwarded.isBlank() ) {
			return forwarded.split( "," )[0].strip();
		}

		return request.remoteAddress();
	}

	/**
	 * @return The string on one line, without control characters, at most the given length
	 */
	private static String clean( final String string, final int maxLength ) {
		if( string == null ) {
			return "";
		}

		final String cleaned = string.replaceAll( "[\\p{Cntrl}\\p{Cf}]+", " " ).strip();
		return cleaned.length() > maxLength ? cleaned.substring( 0, maxLength ).strip() : cleaned;
	}

	private static long parseLong( final String string ) {
		try {
			return string == null ? 0 : Long.parseLong( string );
		}
		catch( final NumberFormatException e ) {
			return 0;
		}
	}

	/**
	 * One open stream: the events waiting to be sent on it, read by the adaptor as they come. Closing it (the adaptor does once the browser's gone) leaves the room.
	 */
	private static class Listener extends InputStream {

		private static final byte[] END = new byte[0];

		private final BlockingQueue<byte[]> _queue = new LinkedBlockingQueue<>();
		private byte[] _current = new byte[0];
		private int _position;
		private volatile boolean _closed;

		void send( final String event ) {
			if( _closed ) {
				return;
			}

			// Nobody's been reading this one for a while, so nobody's there
			if( _queue.size() >= MAX_QUEUED ) {
				close();
				return;
			}

			_queue.add( event.getBytes( StandardCharsets.UTF_8 ) );

			// Comments (the heartbeat) aren't events
			if( !event.startsWith( ":" ) ) {
				_eventsSent.incrementAndGet();
			}
		}

		@Override
		public int read() throws IOException {
			final byte[] b = new byte[1];
			return read( b, 0, 1 ) == -1 ? -1 : b[0] & 0xff;
		}

		@Override
		public int read( final byte[] buffer, final int offset, final int length ) throws IOException {
			if( _current != END && _position == _current.length ) {
				try {
					_current = _queue.take();
					_position = 0;
				}
				catch( final InterruptedException e ) {
					close();
					throw new InterruptedIOException();
				}
			}

			if( _current == END ) {
				return -1;
			}

			final int count = Math.min( length, _current.length - _position );
			System.arraycopy( _current, _position, buffer, offset, count );
			_position += count;
			return count;
		}

		@Override
		public void close() {
			if( _closed ) {
				return;
			}

			_closed = true;
			_queue.add( END );

			if( _listeners.remove( this ) ) {
				broadcast( "presence", null, String.valueOf( _listeners.size() ) );
			}
		}
	}
}
