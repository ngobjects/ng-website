package ng.website;

import java.awt.Color;
import java.awt.Graphics2D;
import java.awt.RenderingHints;
import java.awt.image.BufferedImage;
import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.util.Iterator;

import javax.imageio.IIOImage;
import javax.imageio.ImageIO;
import javax.imageio.ImageReadParam;
import javax.imageio.ImageReader;
import javax.imageio.ImageWriteParam;
import javax.imageio.ImageWriter;
import javax.imageio.stream.ImageInputStream;
import javax.imageio.stream.MemoryCacheImageOutputStream;

/**
 * An image shown in Baðstofan. Whatever's uploaded is decoded and drawn anew, so what we serve is always an image we made:
 * no metadata (such as a photo's location), nothing but pixels, and at most MAX_SIDE pixels on its longest side.
 */

public record LiveImage( byte[] bytes, String contentType, int width, int height ) {

	private static final int MAX_SIDE = 1280;

	/**
	 * Images with more pixels than this aren't decoded at all
	 */
	private static final long MAX_PIXELS = 100_000_000L;

	/**
	 * Thrown for an upload that isn't an image we can use
	 */
	public static class NotAnImageException extends Exception {
		public NotAnImageException( final String message ) {
			super( message );
		}
	}

	/**
	 * @return The given upload, drawn anew: a PNG if it has transparency, otherwise a JPEG
	 */
	public static LiveImage of( final byte[] upload ) throws NotAnImageException {
		final BufferedImage source = read( upload );
		final double scale = Math.min( 1, (double)MAX_SIDE / Math.max( source.getWidth(), source.getHeight() ) );
		final int width = Math.max( 1, (int)Math.round( source.getWidth() * scale ) );
		final int height = Math.max( 1, (int)Math.round( source.getHeight() * scale ) );
		final boolean transparent = source.getColorModel().hasAlpha();

		final BufferedImage image = new BufferedImage( width, height, transparent ? BufferedImage.TYPE_INT_ARGB : BufferedImage.TYPE_INT_RGB );
		final Graphics2D g = image.createGraphics();
		g.setRenderingHint( RenderingHints.KEY_INTERPOLATION, RenderingHints.VALUE_INTERPOLATION_BICUBIC );
		g.setRenderingHint( RenderingHints.KEY_RENDERING, RenderingHints.VALUE_RENDER_QUALITY );

		if( !transparent ) {
			g.setColor( Color.WHITE );
			g.fillRect( 0, 0, width, height );
		}

		g.drawImage( source, 0, 0, width, height, null );
		g.dispose();

		try {
			return transparent ? new LiveImage( png( image ), "image/png", width, height ) : new LiveImage( jpeg( image ), "image/jpeg", width, height );
		}
		catch( final IOException e ) {
			throw new NotAnImageException( "Couldn't encode the image" );
		}
	}

	/**
	 * @return The upload, decoded. Large images are decoded at a fraction of their size (every nth pixel), so a huge image never fills the heap.
	 */
	private static BufferedImage read( final byte[] upload ) throws NotAnImageException {
		try( final ImageInputStream in = ImageIO.createImageInputStream( new ByteArrayInputStream( upload ) )) {
			final Iterator<ImageReader> readers = in == null ? null : ImageIO.getImageReaders( in );

			if( readers == null || !readers.hasNext() ) {
				throw new NotAnImageException( "That's not an image we can read. Try a JPEG, PNG or GIF." );
			}

			final ImageReader reader = readers.next();

			try {
				reader.setInput( in, true, true );
				final int width = reader.getWidth( 0 );
				final int height = reader.getHeight( 0 );

				if( width < 1 || height < 1 || (long)width * height > MAX_PIXELS ) {
					throw new NotAnImageException( "That image is too large" );
				}

				final ImageReadParam param = reader.getDefaultReadParam();
				final int step = Math.max( 1, Math.max( width, height ) / (MAX_SIDE * 2) );
				param.setSourceSubsampling( step, step, 0, 0 );
				return reader.read( 0, param );
			}
			finally {
				reader.dispose();
			}
		}
		catch( final IOException | RuntimeException e ) {
			throw new NotAnImageException( "That image couldn't be read" );
		}
	}

	private static byte[] jpeg( final BufferedImage image ) throws IOException {
		final ImageWriter writer = ImageIO.getImageWritersByFormatName( "jpeg" ).next();
		final ImageWriteParam param = writer.getDefaultWriteParam();
		param.setCompressionMode( ImageWriteParam.MODE_EXPLICIT );
		param.setCompressionQuality( 0.85f );

		final ByteArrayOutputStream out = new ByteArrayOutputStream();

		try( final MemoryCacheImageOutputStream stream = new MemoryCacheImageOutputStream( out )) {
			writer.setOutput( stream );
			writer.write( null, new IIOImage( image, null, null ), param );
		}
		finally {
			writer.dispose();
		}

		return out.toByteArray();
	}

	private static byte[] png( final BufferedImage image ) throws IOException {
		final ByteArrayOutputStream out = new ByteArrayOutputStream();
		ImageIO.write( image, "png", out );
		return out.toByteArray();
	}
}
