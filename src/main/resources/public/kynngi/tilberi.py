"""
Writes tilberi.html, the character page for kynngi, from the moods in marks.py. Run: python3 -B tilberi.py
"""

import marks

STATES = [
	( "content", "Content", "sáttur", "At rest. The mark: wound tight, glaring out from under its wool." ),
	( "fetched", "Fetched", "búinn að sækja", "Success. Back with a full pail, eyes creased with pleasure." ),
	( "wary", "Wary", "var um sig", "A warning. Eyes wide, a strand standing up: something's off, but it still works." ),
	( "unravelled", "Unravelled", "rakinn upp", "An error. Coming undone, yarn looping off it, eyes gone red." ),
	( "unwound", "Unwound", "útrakinn", "Expired. Wound down to a heap, eyes shut, its rib showing." ),
]


def use( mood, size, label=None ):
	a11y = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
	return f'<svg class="mark" width="{size}" height="{size}" {a11y}><use href="#t-{mood}" /></svg>'


def tile( mood, name, icelandic, text ):
	return f'''	<div class="tile">
		<div class="big">{use( mood, 128, f"The tilberi, {name.lower()}" )}</div>
		<div class="small">{use( mood, 32 )}{use( mood, 20 )}</div>
		<h3>{name} <i>{icelandic}</i></h3>
		<p>{text}</p>
	</div>'''


def dark_tile( mood, name ):
	return f'	<div class="tile"><div class="big">{use( mood, 88 )}</div><h3>{name}</h3></div>'


PAGE = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>kynngi's tilberi</title>
<meta name="description" content="The tilberi: a character for the kynngi brand concept.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400..800;1,6..72,400..800&family=Spline+Sans:wght@400;500;600;700&family=Spline+Sans+Mono:wght@400;600&display=swap">
<style>
:root {
	--night: #121018;
	--ink: #1c1924;
	--vellum: #f4eee1;
	--page: #fbf8f1;
	--line: #e2d8c3;
	--muted: #5a5361;
	--ash: #b9b1a1;
	--lapis: #2f45c8;
	--lapis-light: #8c9cff;
	--coral: #c4362b;
	--amber: #a35f00;
}

* { box-sizing: border-box; }

body {
	margin: 0;
	background: var(--vellum);
	color: var(--ink);
	font: 15px/1.5 "Spline Sans", system-ui, sans-serif;
}

main { max-width: 1100px; margin: 0 auto; padding: 0 1rem 4rem; }

h1, h2, h3 { font-family: "Newsreader", serif; font-weight: 600; letter-spacing: -.01em; }
h2 { font-size: 1.4rem; margin: 2.75rem 0 .25rem; }
h3 { font-size: 1.1rem; margin: 0; }
h3 i { font-weight: 400; color: var(--muted); }

.note { color: var(--muted); max-width: 70ch; margin: 0 0 1.25rem; }
.note a { color: var(--lapis); }
svg.mark { display: block; }
code { font-family: "Spline Sans Mono", ui-monospace, Menlo, monospace; }

/* The hero: the tilberi out at night, bobbing as it walks */

.hero { background: radial-gradient(ellipse at 35% 50%, #1d1a2a 0%, var(--night) 65%); color: var(--vellum); padding: 3.5rem 1.5rem; }
.hero-inner { max-width: 1100px; margin: 0 auto; display: flex; align-items: center; justify-content: center; gap: clamp(1.5rem, 5vw, 4rem); }
.hero-mark { flex: none; width: clamp(180px, 26vw, 300px); height: auto; animation: bob 1.6s ease-in-out infinite; }
.hero-text { display: flex; flex-direction: column; gap: 1rem; }
.wordmark { margin: 0; font-family: "Newsreader", serif; font-size: clamp(72px, 12vw, 150px); font-weight: 560; line-height: .85; letter-spacing: -.035em; }
.wordmark .ng { color: var(--lapis-light); }
.hero .tagline { margin: 0; font-size: clamp(18px, 2vw, 24px); color: var(--ash); max-width: 30ch; }
.sheets { display: flex; flex-wrap: wrap; gap: .5rem 1.25rem; margin: 0; font-size: .9rem; }
.sheets a { color: var(--lapis-light); }

@keyframes bob {
	0%, 100% { transform: translateY(0) rotate(-1.5deg); }
	50% { transform: translateY(-6px) rotate(1.5deg); }
}

@media (prefers-reduced-motion: reduce) { .hero-mark { animation: none; } }
@media (max-width: 760px) { .hero-inner { flex-direction: column; text-align: center; } .hero-text { align-items: center; } }

/* The story */

.story { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem 2.5rem; margin-top: 2.5rem; }
.story p { margin: 0; max-width: 52ch; }
.story p:first-child { font-family: "Newsreader", serif; font-size: 1.35rem; line-height: 1.4; }
@media (max-width: 760px) { .story { grid-template-columns: 1fr; } }

/* Grids of tiles, as on the usages sheet */

.tiles { display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); background: var(--page); border: 1px solid var(--line); border-radius: 12px; overflow: hidden; }
.tile { padding: 1.25rem; box-shadow: 1px 0 0 var(--line), 0 1px 0 var(--line); }
.tile .big { display: flex; justify-content: center; margin-bottom: .75rem; }
.tile .small { display: flex; gap: .75rem; align-items: end; justify-content: center; margin-bottom: .9rem; }
.tile p { color: var(--muted); font-size: .85rem; margin: .25rem 0 0; }
.tiles.dark { background: var(--night); border-color: var(--night); }
.dark .tile { color: var(--vellum); box-shadow: 1px 0 0 #2a2633, 0 1px 0 #2a2633; }

.sizes { display: flex; flex-wrap: wrap; align-items: end; gap: 1.5rem; background: var(--page); border: 1px solid var(--line); border-radius: 12px; padding: 1.5rem 1.75rem; }
.sizes figure { margin: 0; display: grid; justify-items: center; gap: .4rem; font-size: .8rem; color: var(--muted); }
.sizes .on-dark { background: var(--night); border-radius: 8px; padding: .5rem; }

/* Lockups */

.two { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 1rem; }
.lockup { display: flex; align-items: center; gap: .6rem; padding: 1.25rem 1.5rem; border-radius: 12px; border: 1px solid var(--line); background: var(--page); }
.lockup .word { font-family: "Newsreader", serif; font-size: 56px; font-weight: 560; letter-spacing: -.035em; line-height: 1; }
.lockup .word .ng { color: var(--lapis); }
.lockup.on-dark { background: var(--night); border-color: var(--night); color: var(--vellum); }
.lockup.on-dark .word .ng { color: var(--lapis-light); }

/* In use */

.demo { background: var(--page); border: 1px solid var(--line); border-radius: 12px; padding: 1.5rem 1.75rem; margin-bottom: 1rem; }
.demo .label { font-size: .75rem; text-transform: uppercase; letter-spacing: .06em; color: var(--muted); margin: 0 0 .75rem; }
.fake h2 { margin: 0; font-size: 1.5rem; }
.ngerr { display: inline-flex; align-items: flex-start; gap: .65rem; max-width: 36rem; vertical-align: middle;
	padding: .55rem .8rem .6rem .6rem; border-radius: 8px; background: #fbe9e6; border: 1px solid color-mix(in srgb, var(--coral) 35%, transparent);
	box-shadow: inset 3px 0 0 var(--coral); font: 400 13px/1.45 "Spline Sans", system-ui, sans-serif; color: var(--ink); text-align: left; letter-spacing: 0; }
.ngerr-kind { font-weight: 700; color: var(--coral); }
.ngerr-el { font-size: 12px; font-weight: 600; }
.ngerr-msg { display: block; color: #3a3440; }
.ngerr-msg b { font-family: "Spline Sans Mono", ui-monospace, monospace; font-size: 12px; }

.expired { display: grid; grid-template-columns: 170px 1fr; gap: 2rem; align-items: center; background: #ece6d8; border-color: #d8cdb5; }
.expired h3 { font-size: 1.6rem; margin: 0 0 .4rem; }
.expired p { color: #4e473f; margin: 0 0 1rem; max-width: 46ch; }
.expired .button { display: inline-block; background: var(--ink); color: var(--vellum); font-weight: 600; text-decoration: none; padding: .55rem 1.1rem; border-radius: 8px; }
@media (max-width: 40rem) { .expired { grid-template-columns: 1fr; } }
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
		<svg class="hero-mark" viewBox="0 0 64 64" role="img" aria-label="The tilberi: a ball of grey wool with glowing eyes, on little feet"><use href="#t-content" /></svg>
		<div class="hero-text">
			<h1 class="wordmark">kyn<span class="ng">ng</span>i</h1>
			<p class="tagline">A component-based Java web framework.</p>
			<nav class="sheets"><a href="galdramadur.html">The sorcerer</a> <a href="index.html">The stave</a> <a href="usages.html">Stave usages</a></nav>
		</div>
	</div>
</header>

<main>
<div class="story">
	<p>The tilberi is a witch's familiar from Icelandic folklore. She makes it herself, from a rib wound in grey wool, and brings it to life with a spell.</p>
	<p>Then it works for her: it runs about the country fetching milk from other people's sheep and brings it home. A thing you make, that goes and fetches for you. A good animal for a framework, and a little grim, in the way old folklore is. Its maker's mark, the stave, is drawn on its wool.</p>
</div>

<h2>Moods</h2>
<p class="note">Five moods, matched to the states the <a href="usages.html">stave sheet</a> uses. At 128, 32 and 20 pixels.</p>
<div class="tiles">
TILES
</div>
<div class="tiles dark" style="margin-top: 1rem">
DARK_TILES
</div>

<h2>Small</h2>
<p class="note">Glowing eyes in a ball of wool still read at favicon size. The stave on its side drops out, as it should.</p>
<div class="sizes">
	<figure>USE_64<figcaption>64</figcaption></figure>
	<figure>USE_32<figcaption>32</figcaption></figure>
	<figure>USE_16<figcaption>16</figcaption></figure>
	<figure><span class="on-dark">USE_32</span><figcaption>32, dark</figcaption></figure>
	<figure><span class="on-dark">USE_16</span><figcaption>16, dark</figcaption></figure>
</div>

<h2>Lockups</h2>
<p class="note">The tilberi stands beside the wordmark the way the stave did.</p>
<div class="two">
	<div class="lockup on-dark">LOCKUP_MARK<span class="word">kyn<span class="ng">ng</span>i</span></div>
	<div class="lockup">LOCKUP_MARK<span class="word">kyn<span class="ng">ng</span>i</span></div>
</div>

<h2>In use</h2>
<div class="demo"><p class="label">Inline, where the error happened</p>
<div class="fake"><h2>Hello <span class="ngerr"><svg class="mark" width="32" height="32" aria-hidden="true"><use href="#t-unravelled" /></svg><span><span class="ngerr-kind">Unknown key</span> <code class="ngerr-el">&lt;wo:str&gt;</code><span class="ngerr-msg">While resolving keypath 'user.nmae': Unable to resolve key 'nmae' against class 'app.User'. Did you mean '<b>name</b>'?</span></span></span></h2></div></div>
<div class="demo expired"><svg class="mark" width="170" height="170" aria-hidden="true"><use href="#t-unwound" /></svg><div>
<h3>This page has come undone</h3><p>It unwound itself while you were away, and the page you were on is gone. Start again from the front page.</p><a class="button" href="#">Start again</a></div></div>
</main>

</body>
</html>
'''


def page():
	return ( PAGE
		.replace( "SYMBOLS", marks.symbols() )
		.replace( "DARK_TILES", "\n".join( dark_tile( mood, name ) for mood, name, *_ in STATES ) )
		.replace( "TILES", "\n".join( tile( *state ) for state in STATES ) )
		.replace( "USE_64", use( "content", 64 ) )
		.replace( "USE_32", use( "content", 32 ) )
		.replace( "USE_16", use( "content", 16 ) )
		.replace( "LOCKUP_MARK", use( "content", 72 ) ) )


if __name__ == "__main__":
	with open( "tilberi.html", "w" ) as f:
		f.write( page() )
