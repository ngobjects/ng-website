"""
Writes galdramadur.html, the sorcerer's page for kynngi, from the moods in sorcerer.py, galdramadur-pointed.html,
the same Gottskálk in a pointed hood, and galdramadur-biskup.html, Gottskálk the Cruel as the bishop. Run: python3 -B galdramadur.py
The styles are the tilberi page's.
"""

import marks
import sorcerer
import tilberi

STYLE = tilberi.PAGE[ tilberi.PAGE.index( "<style>" ) : tilberi.PAGE.index( "</style>" ) ]

STATES = [
	( "content", "At rest", "rólegur", "The mark: hat low, eyes glowing, staff in hand." ),
	( "cast", "Cast", "galdurinn tókst", "Success. Staff raised, the orb blazing, sparks in the air." ),
	( "puzzled", "Puzzled", "hugsi", "A warning. Nose in Rauðskinna, eyes amber, the orb guttering: something's off, but it still works." ),
	( "backfired", "Backfired", "fór úrskeiðis", "An error. The spell went off in his face: knocked askew, beard singed, orb cracked." ),
	( "asleep", "Asleep", "sofnaður", "Expired. Nodded off where he stood, the orb gone out." ),
]


def use( mood, size, label=None, prefix="s" ):
	a11y = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
	return f'<svg class="mark" width="{size}" height="{size}" {a11y}><use href="#{prefix}-{mood}" /></svg>'


def tile( mood, name, icelandic, text ):
	return f'''	<div class="tile">
		<div class="big">{use( mood, 128, f"Gottskálk: {name.lower()}" )}</div>
		<div class="small">{use( mood, 32 )}{use( mood, 20 )}</div>
		<h3>{name} <i>{icelandic}</i></h3>
		<p>{text}</p>
	</div>'''


PAGE = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>kynngi's Gottskálk</title>
<meta name="description" content="The galdramaður: a sorcerer character for the kynngi brand concept.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400..800;1,6..72,400..800&family=Spline+Sans:wght@400;500;600;700&family=Spline+Sans+Mono:wght@400;600&display=swap">
STYLE

/* He doesn't bob like the tilberi: he breathes */
.hero-mark { animation: breathe 5s ease-in-out infinite; transform-origin: 50% 100%; }

@keyframes breathe {
	0%, 100% { transform: scale(1, 1); }
	50% { transform: scale(1.012, .988); }
}

.pair { display: flex; align-items: end; gap: 0; }
</style>
</head>
<body>

<svg width="0" height="0" style="position: absolute" aria-hidden="true">
	<defs>
SYMBOLS
	</defs>
</svg>

<header class="hero">
	<div class="hero-inner">
		<svg class="hero-mark" viewBox="0 0 64 64" role="img" aria-label="Gottskálk the sorcerer: a small figure in a broad-brimmed hat, with a white beard and glowing eyes, holding a staff with a glowing orb"><use href="#s-content" /></svg>
		<div class="hero-text">
			<h1 class="wordmark">kyn<span class="ng">ng</span>i</h1>
			<p class="tagline">A component-based Java web framework.</p>
			<nav class="sheets"><a href="galdramadur-pointed.html">In a pointed hood</a> <a href="galdramadur-biskup.html">As the bishop</a> <a href="tilberi.html">The tilberi</a> <a href="index.html">The stave</a> <a href="usages.html">Stave usages</a></nav>
		</div>
	</div>
</header>

<main>
<div class="story">
	<p>In Icelandic folklore, a galdramaður works his magic with staves cut in wood or drawn on calfskin, out of grimoires like Rauðskinna.</p>
	<p>Rauðskinna, the red book, was said to be buried with Bishop Gottskálk the Cruel, and Galdra-Loftur raised the dead trying to get it. This Gottskálk is smaller and friendlier: the staves do the work, and he knows which to draw. He wears a wanderer's broad-brimmed hat, as Óðinn does walking among people. His staff is the stave's fork holding a lapis orb, and his cloak has a lopapeysa hem.</p>
</div>

<h2>Moods</h2>
<p class="note">Five moods, matched to the states the <a href="usages.html">stave sheet</a> and the <a href="tilberi.html">tilberi</a> use. At 128, 32 and 20 pixels.</p>
<div class="tiles">
TILES
</div>
<div class="tiles dark" style="margin-top: 1rem">
DARK_TILES
</div>

<h2>Hat or hood</h2>
<p class="note">The same Gottskálk in a rounded Norse hood with a shoulder cape, like those found in Norse-era burials. The hood's edge comes down over his eyes in the glare that the hat's brim gives him.</p>
<div class="tiles">
HOOD_TILES
</div>

<h2>Small</h2>
<p class="note">At favicon size he's a hat, a beard and an orb. The hem drops out.</p>
<div class="sizes">
	<figure>USE_64<figcaption>64</figcaption></figure>
	<figure>USE_32<figcaption>32</figcaption></figure>
	<figure>USE_16<figcaption>16</figcaption></figure>
	<figure><span class="on-dark">USE_32</span><figcaption>32, dark</figcaption></figure>
	<figure><span class="on-dark">USE_16</span><figcaption>16, dark</figcaption></figure>
</div>

<h2>Lockups</h2>
<p class="note">On his own, and with the tilberi as his familiar.</p>
<div class="two">
	<div class="lockup on-dark">LOCKUP_MARK<span class="word">kyn<span class="ng">ng</span>i</span></div>
	<div class="lockup"><span class="pair">LOCKUP_MARK<svg class="mark" width="40" height="40" aria-hidden="true"><use href="#t-content" /></svg></span><span class="word">kyn<span class="ng">ng</span>i</span></div>
</div>

<h2>In use</h2>
<div class="demo"><p class="label">Inline, where the error happened</p>
<div class="fake"><h2>Hello <span class="ngerr"><svg class="mark" width="32" height="32" aria-hidden="true"><use href="#s-backfired" /></svg><span><span class="ngerr-kind">Unknown key</span> <code class="ngerr-el">&lt;wo:str&gt;</code><span class="ngerr-msg">While resolving keypath 'user.nmae': Unable to resolve key 'nmae' against class 'app.User'. Did you mean '<b>name</b>'?</span></span></span></h2></div></div>
<div class="demo expired"><svg class="mark" width="170" height="170" aria-hidden="true"><use href="#s-asleep" /></svg><div>
<h3>The spell wore off</h3><p>Gottskálk nodded off while you were away, and the page you were on is gone. Start again from the front page.</p><a class="button" href="#">Start again</a></div></div>
</main>

</body>
</html>
'''


def symbols( head ):
	"""Gottskálk in the given head as s-{mood}, in the hood as h-{mood}, and the tilberi as t-{mood}"""
	sorcerer.HEAD = head
	main = sorcerer.symbols( "s" )
	sorcerer.HEAD = "hood"
	hood = sorcerer.symbols( "h" )
	return "\n".join( [ main, hood, marks.symbols() ] )


# The other pages: their title, their own link in the nav (which becomes a link back to the main page), and what changes in the text
VARIANTS = {
	"point": ( "pointed", '<a href="galdramadur-pointed.html">In a pointed hood</a>', [
		( "a small figure in a broad-brimmed hat,", "a small figure in a pointed hood," ),
		( "He wears a wanderer's broad-brimmed hat, as Óðinn does walking among people.", "He wears a pointed hood that droops at the tip, pulled down over his eyes." ),
		( "The mark: hat low,", "The mark: hood low," ),
		( "he's a hat, a beard and an orb", "he's a hood, a beard and an orb" ),
	] ),
	"mitre": ( "the bishop", '<a href="galdramadur-biskup.html">As the bishop</a>', [
		( "a small figure in a broad-brimmed hat,", "a small bishop in a mitre and a red chasuble, scowling," ),
		( "holding a staff with a glowing orb", "holding a crozier curled round a glowing orb" ),
		( "This Gottskálk is smaller and friendlier: the staves do the work, and he knows which to draw. He wears a wanderer's broad-brimmed hat, as Óðinn does walking among people. His staff is the stave's fork holding a lapis orb, and his cloak has a lopapeysa hem.",
			"This is the bishop himself, Gottskálk Nikulásson of Hólar, <i>grimmi</i>, said to have written the book and taken it to the grave so nobody else could use it. Smaller, but just as stern: mitre on, brows down, a gold crozier curled round the lapis orb, and the hem embroidered in gold on his chasuble." ),
		( "The mark: hat low, eyes glowing, staff in hand.", "The mark: mitre on, brows down, crozier in hand." ),
		( "Staff raised,", "Crozier raised," ),
		( "Nose in Rauðskinna,", "Nose in Rauðskinna, his own book," ),
		( "knocked askew, beard singed,", "mitre knocked off, beard singed," ),
		( "he's a hat, a beard and an orb", "he's a mitre, a beard and a crozier" ),
	] ),
}


def page( head="hat" ):
	html = ( PAGE
		.replace( "STYLE", STYLE )
		.replace( "SYMBOLS", symbols( head ) )
		.replace( "HOOD_TILES", "\n".join( f'	<div class="tile"><div class="big">{use( mood, 128, f"Gottskálk in a hood: {name.lower()}", prefix="h" )}</div><h3>{name}</h3></div>' for mood, name, *_ in STATES ) )
		.replace( "DARK_TILES", "\n".join( f'	<div class="tile"><div class="big">{use( mood, 88 )}</div><h3>{name}</h3></div>' for mood, name, *_ in STATES ) )
		.replace( "TILES", "\n".join( tile( *state ) for state in STATES ) )
		.replace( "USE_64", use( "content", 64 ) )
		.replace( "USE_32", use( "content", 32 ) )
		.replace( "USE_16", use( "content", 16 ) )
		.replace( "LOCKUP_MARK", use( "content", 72 ) ) )

	if head in VARIANTS:
		title, link, replacements = VARIANTS[ head ]
		html = ( html
			.replace( "<title>kynngi's Gottskálk</title>", f"<title>kynngi's Gottskálk, {title}</title>" )
			.replace( link, '<a href="galdramadur.html">In a hat</a>' ) )
		for old, new in replacements:
			assert old in html, old
			html = html.replace( old, new )
		start, end = html.index( "<h2>Hat or hood</h2>" ), html.index( "<h2>Small</h2>" )
		html = html[ :start ] + '<p class="note" style="margin-top: 1rem">The <a href="galdramadur.html">main page</a> has him in a wanderer\'s hat and in a rounded Norse hood.</p>\n\n' + html[ end: ]

	return html


if __name__ == "__main__":
	for head, filename in ( ( "hat", "galdramadur.html" ), ( "point", "galdramadur-pointed.html" ), ( "mitre", "galdramadur-biskup.html" ) ):
		with open( filename, "w" ) as f:
			f.write( page( head ) )
