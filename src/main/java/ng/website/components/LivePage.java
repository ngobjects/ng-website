package ng.website.components;

import java.util.List;

import ng.appserver.NGContext;
import ng.appserver.templating.NGComponent;
import ng.website.Live;

/**
 * Baðstofan, the site's live room, fed by the event stream in Live
 */

public class LivePage extends NGComponent {

	public Live.Message currentMessage;

	public Live.Reaction currentReaction;

	public LivePage( NGContext context ) {
		super( context );
	}

	public List<Live.Message> messages() {
		return Live.messages();
	}

	/**
	 * @return The id of the last message on the page, so the stream starts after it
	 */
	public long lastMessageID() {
		return Live.lastMessageID();
	}

	public List<Live.Reaction> reactions() {
		return Live.REACTIONS;
	}

	public int here() {
		return Live.here();
	}

	public int maxHere() {
		return Live.maxHere();
	}
}
