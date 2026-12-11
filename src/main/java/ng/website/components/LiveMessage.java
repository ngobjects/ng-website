package ng.website.components;

import ng.appserver.NGApplication;
import ng.appserver.NGContext;
import ng.appserver.templating.NGComponent;
import ng.website.Live;

/**
 * One message in Baðstofan. Renders the messages on LivePage, and each new one sent down the room's event stream.
 */

public class LiveMessage extends NGComponent {

	public Live.Message message;

	public LiveMessage( NGContext context ) {
		super( context );
	}

	/**
	 * @return The given message, rendered by this component
	 */
	public static String render( final Live.Message message, final NGContext context ) {
		final LiveMessage component = NGApplication.application().pageWithName( LiveMessage.class, context );
		component.message = message;
		return component.generateResponse().contentString().strip();
	}
}
