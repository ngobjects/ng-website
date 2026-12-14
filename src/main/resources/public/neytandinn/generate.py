"""
Writes index.html: marks for Neytandinn and Strimillinn, and two mascots for Neytandinn.

    python3 generate.py
"""

from pathlib import Path

TEAL = "#097367"     # sampled from the current icon
TEAL_DEEP = "#06544b"
CREAM = "#f4f0d7"    # sampled from the current icon
CREAM_BACK = "#d8cfa6"
PAPER = "#fbf8ea"
INK = "#1b2431"      # --ny-ink
UP = "#c0392b"       # --ny-up
DOWN = "#1f8a55"     # --ny-down / --ny-accent
SNOW = "#fdfcf8"
EAR = "#ecd9d3"
COAT = "#8b6b55"     # the summer coat; SNOW is the winter one


def svg( body, box="0 0 100 100", label=None ):
	aria = f' role="img" aria-label="{label}"' if label else ' aria-hidden="true"'
	return f'<svg viewBox="{box}"{aria}>{body}</svg>'


# ---------- Marks ----------

TILE = '<rect width="100" height="100" rx="22" fill="{}"/>'

# The voice: the tile as a speech bubble
BUBBLE = '<path d="M22 0H78A22 22 0 0 1 100 22V64A22 22 0 0 1 78 86H38L18 100L21 85.6A22 22 0 0 1 0 64V22A22 22 0 0 1 22 0Z" fill="{}"/>'

# The n, a strip of paper 15 wide bent over an arch. The right foot is torn off, like a receipt.
TEETH_N = "L75 87.5L72.5 84L70 87.5L67.5 84L65 87.5L62.5 84"
N_TORN = f"M22.5 84V44A27.5 27.5 0 0 1 77.5 44V84{TEETH_N}V44A12.5 12.5 0 0 0 37.5 44V84Z"

# The same strip, folded: the front on the left, the back of the paper on the right
N_FRONT = "M22.5 84V44A27.5 27.5 0 0 1 55.72 17.1L47.4 31.77A12.5 12.5 0 0 0 37.5 44V84Z"
N_BACK = f"M55.72 17.1A27.5 27.5 0 0 1 77.5 44V84{TEETH_N}V44A12.5 12.5 0 0 0 47.4 31.77Z"

# The s, the same strip, drawn on its centre line
S_TOP = "M66 24H50C40.5 24 33 29.5 33 37C33 45 41 48 50 50.25"
S_BOTTOM = "M50 50.25C59 52.5 67 55.5 67 63.5C67 71 59.5 76.5 50 76.5H34"
S_TEETH = "M34.5 69L30.5 71.5L34.5 74L30.5 76.5L34.5 79L30.5 81.5L34.5 84Z"


def n_mark( style, tile=TEAL, strip=CREAM, back=CREAM_BACK ):
	if style == "folded":
		return TILE.format( tile ) + f'<path d="{N_FRONT}" fill="{strip}"/><path d="{N_BACK}" fill="{back}"/>'
	if style == "voice":
		return BUBBLE.format( tile ) + f'<g transform="translate(6 -4) scale(.88)"><path d="{N_TORN}" fill="{strip}"/></g>'
	return TILE.format( tile ) + f'<path d="{N_TORN}" fill="{strip}"/>'


def s_mark( style, tile=CREAM, strip=TEAL, back=TEAL_DEEP ):
	def s( top, bottom ):
		return ( f'<path d="{S_TOP}" fill="none" stroke="{top}" stroke-width="15"/>'
			f'<path d="{S_BOTTOM}" fill="none" stroke="{bottom}" stroke-width="15"/>'
			f'<path d="{S_TEETH}" fill="{bottom}"/>' )
	def whole():
		return ( f'<path d="{S_TOP}{S_BOTTOM[8:]}" fill="none" stroke="{strip}" stroke-width="15"/>'
			f'<path d="{S_TEETH}" fill="{strip}"/>' )
	if style == "folded":
		return TILE.format( tile ) + s( strip, back )
	if style == "voice":
		return BUBBLE.format( tile ) + f'<g transform="translate(6 -4) scale(.88)">{whole()}</g>'
	return TILE.format( tile ) + whole()


# ---------- Strimli, the receipt ----------

def zigzag( x0, x1, y, depth, step=5, reverse=False ):
	xs = list( range( x0, x1 + 1, step ) )
	points = [( x, y + ( depth if i % 2 == 0 else 0 ) ) for i, x in enumerate( xs )]
	if reverse:
		points.reverse()
	return points


def receipt( x0=30, x1=90, top=14, bottom=126, fill=PAPER, crumpled=False ):
	edge = zigzag( x0, x1, top, 4 ) + zigzag( x0, x1, bottom - 4, 4, reverse=True )
	if crumpled:
		jitter = [0, 1.5, -1, 2, -1.5, 1, -2, 1.5, 0, -1, 2, -1.5, 0]
		edge = [( x + jitter[i % len( jitter )], y + ( 2 if i % 3 == 0 else 0 ) ) for i, ( x, y ) in enumerate( edge )]
	d = "M" + "L".join( f"{x:g} {y:g}" for x, y in edge ) + "Z"
	return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'


def lines( total=INK, ys=( 80, 88, 96 ), x0=38, x1=82, opacity=".3" ):
	out = "".join( f'<path d="M{x0} {y}H{x0 + 20}M{x1 - 12} {y}H{x1}" stroke="{INK}" stroke-width="2.5" opacity="{opacity}"/>' for y in ys )
	last = ys[-1] + 12
	out += f'<path d="M{x0} {last}H{x0 + 12}" stroke="{INK}" stroke-width="3" opacity=".45"/>'
	out += f'<path d="M{x1 - 16} {last}H{x1}" stroke="{total}" stroke-width="3.5" opacity="{1 if total != INK else .45}"/>'
	return out


def stroke( d, width=2.6, colour=INK, extra="" ):
	return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'


def eye( x, y, rx=2.6, ry=3.4, shine=False ):
	out = f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{INK}"/>'
	if shine:
		out += f'<circle cx="{x + rx * .35}" cy="{y - ry * .4}" r="{rx * .38}" fill="#fff"/>'
	return out


def cheeks( y, x0, x1 ):
	return f'<circle cx="{x0}" cy="{y}" r="4" fill="#e98a7a" opacity=".35"/><circle cx="{x1}" cy="{y}" r="4" fill="#e98a7a" opacity=".35"/>'


def badge( x, y, colour, up ):
	arrow = f"M{x} {y + 6.5}V{y - 6}M{x - 5.5} {y - .5}L{x} {y - 6}L{x + 5.5} {y - .5}" if up else f"M{x} {y - 6.5}V{y + 6}M{x - 5.5} {y + .5}L{x} {y + 6}L{x + 5.5} {y + .5}"
	return f'<circle cx="{x}" cy="{y}" r="11" fill="{colour}"/>' + stroke( arrow, 2.8, "#fff" )


def magnifier( x, y, handle_from ):
	hx, hy = handle_from
	return ( stroke( f"M{hx} {hy}L{x - 4.8} {y + 6.4}", 4.5 )
		+ f'<circle cx="{x}" cy="{y}" r="8" fill="#dff0ee" fill-opacity=".7" stroke="{INK}" stroke-width="2.6"/>' )


def package( x, y ):
	# Same box, less in it
	return ( f'<rect x="{x}" y="{y}" width="15" height="18" rx="2" fill="#fff" stroke="{INK}" stroke-width="2.2"/>'
		f'<rect x="{x + 2}" y="{y + 11}" width="11" height="5" fill="{TEAL}" opacity=".8"/>'
		+ stroke( f"M{x + 3} {y + 5}H{x + 12}", 1.6, INK, ' opacity=".35" stroke-dasharray="2 2"' ) )


def sparkle( x, y, r, colour=TEAL ):
	return f'<path d="M{x} {y - r}Q{x} {y} {x + r} {y}Q{x} {y} {x} {y + r}Q{x} {y} {x - r} {y}Q{x} {y} {x} {y - r}Z" fill="{colour}"/>'


STRIMLI_LEGS = stroke( "M52 116V133H46M68 116V133H74" )


def strimli( mood ):
	parts = [STRIMLI_LEGS]
	arms = { "left": "M31 84L21 98", "right": "M89 84L99 98" }
	extra = ""

	if mood == "lower":
		arms = { "left": "M31 84L18 66", "right": "M89 84L102 66" }
		body = receipt() + lines( DOWN )
		face = stroke( "M45 46Q50 40 55 46" ) + stroke( "M65 46Q70 40 75 46" ) + cheeks( 54, 44, 76 ) + f'<path d="M49 55Q60 67 71 55Q60 59 49 55Z" fill="{INK}"/>'
		extra = badge( 106, 30, DOWN, False )
	elif mood == "higher":
		arms = { "left": "M31 84L22 92L31 100", "right": "M89 84L98 92L89 100" }
		body = receipt() + lines( UP )
		face = stroke( "M43 37L55 42", 3 ) + stroke( "M77 37L65 42", 3 ) + eye( 50, 47, 2.4, 2.8 ) + eye( 70, 47, 2.4, 2.8 ) + stroke( "M51 62Q60 55 69 62", 2.8 )
		extra = badge( 106, 30, UP, True )
	elif mood == "less":
		arms = { "left": "M31 84L21 98", "right": "M89 84L99 78" }
		body = receipt() + lines()
		face = stroke( "M45 46H55", 2.8 ) + eye( 70, 46, 3, 3.8 ) + stroke( "M64 37Q70 33 76 37" ) + stroke( "M54 61Q60 58.5 66 61.5" )
		extra = package( 99, 92 ) + magnifier( 107, 82, ( 99, 78 ) )
	elif mood == "new":
		arms = { "left": "M31 84L21 98", "right": "M89 84L101 66" }
		body = receipt() + lines()
		face = eye( 50, 45, 3.2, 4.2, True ) + eye( 70, 45, 3.2, 4.2, True ) + f'<ellipse cx="60" cy="59" rx="3.6" ry="4.2" fill="{INK}"/>' + cheeks( 54, 43, 77 )
		extra = stroke( "M104 58Q109 62 107 68", 2, TEAL ) + stroke( "M108 54Q115 60 112 69", 2, TEAL ) + sparkle( 20, 26, 6 ) + sparkle( 101, 18, 4.5 )
	elif mood == "empty":
		arms = { "left": "M31 84L21 80L17 71", "right": "M89 84L99 80L103 71" }
		body = receipt()
		face = stroke( "M44 40L54 37" ) + stroke( "M66 37L76 40" ) + eye( 50, 49, 2.4, 3 ) + eye( 70, 49, 2.4, 3 ) + stroke( "M55 61Q57.5 59 60 61Q62.5 63 65 61" )
		extra = f'<text x="102" y="56" font-family="Inter, system-ui, sans-serif" font-weight="600" font-size="16" fill="{TEAL}">?</text>'
	else:  # error
		arms = { "left": "M31 86L25 104", "right": "M89 86L95 104" }
		body = receipt( crumpled=True ) + stroke( "M34 70L52 62M66 104L86 92M40 112L50 108", 1.6, INK, ' opacity=".25"' )
		face = stroke( "M46 42L54 50M54 42L46 50", 2.6 ) + stroke( "M66 42L74 50M74 42L66 50", 2.6 ) + stroke( "M48 62Q51.5 58 55 62Q58.5 66 62 62Q65.5 58 69 62Q70.5 64 72 63" )
		extra = sparkle( 26, 22, 5, "#e5a823" ) + sparkle( 94, 16, 4, "#e5a823" ) + sparkle( 104, 32, 3, "#e5a823" )

	parts += [stroke( arms["left"] ), stroke( arms["right"] ), body, face, extra]
	return "".join( parts )


# ---------- Tófa, the arctic fox ----------

def ears( pose, coat ):
	if pose == "back":
		left = "M38 48C30 40 20 36 14 37C16 45 26 51 36 53Z"
		right = "M82 48C90 40 100 36 106 37C104 45 94 51 84 53Z"
		inner = ""
	elif pose == "droop":
		left = "M36 46C28 42 22 44 18 50C26 54 32 54 38 52Z"
		right = "M84 46C92 42 98 44 102 50C94 54 88 54 82 52Z"
		inner = ""
	elif pose == "askew":
		left = "M36 44C34 32 36 22 40 18C46 22 52 28 54 33Z"
		right = "M84 46C92 42 98 44 102 50C94 54 88 54 82 52Z"
		inner = f'<path d="M39 37C38 30 39 25 41 23C45 26 48 29 49 32Z" fill="{EAR}"/>'
	else:
		left = "M36 44C34 32 36 22 40 18C46 22 52 28 54 33Z"
		right = "M84 44C86 32 84 22 80 18C74 22 68 28 66 33Z"
		inner = f'<path d="M39 37C38 30 39 25 41 23C45 26 48 29 49 32Z" fill="{EAR}"/><path d="M81 37C82 30 81 25 79 23C75 26 72 29 71 32Z" fill="{EAR}"/>'
	return f'<path d="{left}" fill="{coat}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/><path d="{right}" fill="{coat}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>' + inner


def coat_parts( coat ):
	line = f'stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"'
	tail = ( f'<path d="M70 123C98 131 119 113 115 87C113 74 103 68 96 73C92 80 99 95 89 106C83 112 76 114 69 114Z" fill="{coat}" {line}/>'
		f'<path d="M115 87C113 74 103 68 96 73C95 79 97 85 99 89C105 87 110 86 115 87Z" fill="{SNOW}" {line}/>' )
	body = ( f'<path d="M40 126C34 108 40 86 60 82C80 86 86 108 80 126Z" fill="{coat}" {line}/>'
		f'<path d="M49 85C53 96 56 106 60 113C64 106 67 96 71 85C67 83.5 63 83 60 83C57 83 53 83.5 49 85Z" fill="{SNOW}"/>' )
	paws = f'<ellipse cx="51" cy="126" rx="6.5" ry="3.8" fill="{SNOW}" {line}/><ellipse cx="69" cy="126" rx="6.5" ry="3.8" fill="{SNOW}" {line}/>'
	head = ( f'<path d="M30 54C30 40 44 30 60 30C76 30 90 40 90 54C90 60 87 64 83 66L89 71L76 72C72 76 66 78 60 78C54 78 48 76 44 72L31 71L37 66C33 64 30 60 30 54Z" fill="{coat}" {line}/>'
		f'<path d="M38 66.5C45 63.5 52 60 60 59C68 60 75 63.5 82 66.5L76.5 71C72 75.5 66 77.2 60 77.2C54 77.2 48 75.5 43.5 71Z" fill="{SNOW}"/>' )
	return tail, body, paws, head


NOSE = f'<ellipse cx="60" cy="63" rx="3.6" ry="2.7" fill="{INK}"/>'


def held_receipt( x, y, total=INK, angle=0 ):
	# A small receipt held in the paws: 20 wide, 26 tall
	edge = zigzag( x, x + 20, y, 2.5, step=4 ) + zigzag( x, x + 20, y + 23.5, 2.5, step=4, reverse=True )
	d = "M" + "L".join( f"{px:g} {py:g}" for px, py in edge ) + "Z"
	rows = "".join( f'<path d="M{x + 4} {y + r}H{x + 11}M{x + 13} {y + r}H{x + 16}" stroke="{INK}" stroke-width="1.6" opacity=".35"/>' for r in ( 7, 11.5, 16 ) )
	rows += f'<path d="M{x + 11} {y + 20.5}H{x + 16}" stroke="{total}" stroke-width="2.2" opacity="{1 if total != INK else .45}"/>'
	return f'<g transform="rotate({angle} {x + 10} {y + 13})"><path d="{d}" fill="{PAPER}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>{rows}</g>'


def tofa( mood, coat=COAT ):
	pose = "up"
	held = ""
	extra = ""
	mouth = stroke( "M60 66V68.5M60 68.5Q56 72 52.5 69.5M60 68.5Q64 72 67.5 69.5", 2.2 )

	if mood == "lower":
		face = stroke( "M44.5 55Q49 49 53.5 55" ) + stroke( "M66.5 55Q71 49 75.5 55" ) + cheeks( 62, 43, 77 )
		mouth = f'<path d="M52.5 68.5Q60 78 67.5 68.5Q60 71.5 52.5 68.5Z" fill="{INK}"/>' + stroke( "M60 65.5V68.5", 2.2 )
		held = held_receipt( 50, 92, DOWN, -6 )
		extra = badge( 104, 26, DOWN, False )
	elif mood == "higher":
		pose = "back"
		face = stroke( "M43 45L55 50", 3 ) + stroke( "M77 45L65 50", 3 ) + eye( 50, 55, 2.4, 2.8 ) + eye( 70, 55, 2.4, 2.8 )
		mouth = stroke( "M60 65.5V68M53.5 72Q60 67.5 66.5 72", 2.4 )
		held = held_receipt( 50, 92, UP )
		extra = badge( 104, 26, UP, True )
	elif mood == "less":
		pose = "askew"
		face = stroke( "M45 54H54", 2.8 ) + eye( 70, 54, 3, 3.8 ) + stroke( "M64 45Q70 41 76 45" )
		mouth = stroke( "M60 66V68.5M55 70.5Q60 68.5 66 71", 2.2 )
		extra = package( 97, 104 ) + magnifier( 105, 92, ( 84, 104 ) )
	elif mood == "new":
		face = eye( 49, 53, 3.2, 4.2, True ) + eye( 71, 53, 3.2, 4.2, True ) + cheeks( 62, 42, 78 )
		# Fetched, like a newspaper: a fresh receipt in the mouth
		held = held_receipt( 52, 64, INK, 14 )
		mouth = ""
		extra = sparkle( 18, 24, 6 ) + sparkle( 102, 18, 4.5 ) + sparkle( 108, 44, 3 )
	elif mood == "empty":
		pose = "droop"
		face = stroke( "M43 47L53 44" ) + stroke( "M67 44L77 47" ) + eye( 50, 57, 2.4, 3 ) + eye( 70, 57, 2.4, 3 )
		mouth = stroke( "M60 66V68.5M55 71Q57.5 69.5 60 71Q62.5 72.5 65 71", 2.2 )
		extra = f'<text x="100" y="40" font-family="Inter, system-ui, sans-serif" font-weight="600" font-size="16" fill="{TEAL}">?</text>'
	else:  # error
		pose = "askew"
		face = stroke( "M45 50L53 58M53 50L45 58", 2.6 ) + stroke( "M67 50L75 58M75 50L67 58", 2.6 )
		mouth = stroke( "M60 66V68M52 71Q55 68 58 71Q61 74 64 71Q67 68 69 70.5", 2.2 )
		extra = sparkle( 24, 20, 5, "#e5a823" ) + sparkle( 96, 14, 4, "#e5a823" ) + sparkle( 106, 30, 3, "#e5a823" )

	tail, body, paws, head = coat_parts( coat )
	return tail + body + paws + ears( pose, coat ) + head + face + NOSE + mouth + held + extra


def tofa_head( bg=TEAL, coat=COAT ):
	# The head alone, for an avatar
	return f'<circle cx="60" cy="60" r="60" fill="{bg}"/><g transform="translate(0 6)">{ears( "up", coat )}{coat_parts( coat )[3]}{eye( 49, 53, 3, 3.8, True )}{eye( 71, 53, 3, 3.8, True )}{NOSE}{stroke( "M60 66V68.5M60 68.5Q56 72 52.5 69.5M60 68.5Q64 72 67.5 69.5", 2.2 )}</g>'


# ---------- The page ----------

MOODS = [
	( "lower", "Lækkun", "Price down" ),
	( "higher", "Hækkun", "Price up" ),
	( "less", "Minna í pakkanum", "Same price, less in the pack" ),
	( "new", "Nýr strimill", "A new receipt" ),
	( "empty", "Ekkert hér", "Nothing here yet" ),
	( "error", "Villa", "Something broke" ),
]

DIRECTIONS = [
	( "torn", "Rifinn", "Torn off", "The current n, drawn cleanly: one strip, one width, the right foot torn off the printer. Strimillinn is the same strip as an s, in reverse colours." ),
	( "folded", "Brotinn", "Folded", "The strip folded over the arch, showing the back of the paper on the way down. Closest to the depth the current icon hints at." ),
	( "voice", "Rödd", "A voice", "The tile as a speech bubble: Neytandinn has something to say about the data. Gives the mascot a place to come from." ),
]


def sizes( markup, box="0 0 100 100" ):
	return '<div class="sizes">' + "".join( f'<div style="width:{s}px;height:{s}px">{svg( markup, box )}</div>' for s in ( 64, 32, 16 ) ) + "</div>"


def lockup( markup, name, cls="" ):
	return f'<div class="lockup {cls}"><div class="m">{svg( markup )}</div><span class="wm">{name}</span></div>'


def direction( key, name, gloss, note ):
	n = n_mark( key )
	s = s_mark( key )
	return f'''<section class="idea">
	<h3>{name} <small>{gloss}</small></h3>
	<p>{note}</p>
	<div class="pair"><div>{svg( n, label="Neytandinn" )}</div><div>{svg( s, label="Strimillinn" )}</div></div>
	{sizes( n )}
	{sizes( s )}
	{lockup( n, "Neytandinn" )}
	{lockup( s, "Strimillinn" )}
</section>'''


def moods( draw, alt ):
	return '<div class="moods">' + "".join(
		f'<figure><div class="art">{svg( draw( key ), "0 0 120 140", f"{alt}, {gloss.lower()}" )}</div><figcaption><b>{name}</b>{gloss}</figcaption></figure>'
		for key, name, gloss in MOODS ) + "</div>"


def page():
	torn = n_mark( "torn" )
	head = svg( tofa_head(), "0 0 120 120" )
	return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Neytandinn</title>
<meta name="description" content="Marks for Neytandinn and Strimillinn, and a mascot for Neytandinn. Ideas, not decisions.">
<style>
@font-face {{ font-family: Inter; font-weight: 400; src: url("../../webserver-resources/fonts/inter/inter-400-normal-latin.woff2"); }}
@font-face {{ font-family: Inter; font-weight: 600 700; src: url("../../webserver-resources/fonts/inter/inter-600-normal-latin.woff2"); }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; padding: 2rem 1rem 4rem; background: #f5f6f3; color: {INK}; font: 15px/1.5 Inter, system-ui, sans-serif; }}
main {{ max-width: 1100px; margin: 0 auto; }}
h1 {{ font-size: 1.6rem; letter-spacing: -.01em; margin: 0 0 .25rem; }}
h2 {{ font-size: 1.15rem; margin: 2.75rem 0 .25rem; }}
h3 {{ font-size: 1rem; margin: 0; }} h3 small {{ font-weight: 400; color: #6a7585; margin-left: .3rem; }}
.intro, .note {{ color: #4d5868; max-width: 72ch; margin: 0 0 1.25rem; }}
.intro a {{ color: {TEAL}; }}
svg {{ display: block; width: 100%; height: 100%; overflow: visible; }}

.now {{ display: flex; flex-wrap: wrap; gap: 1.5rem; align-items: center; background: #fff; border: 1px solid #e3e7ee; border-radius: 10px; padding: 1.25rem; }}
.now img {{ display: block; }}
.swatches {{ display: flex; flex-wrap: wrap; gap: .5rem; font-size: .8rem; color: #4d5868; }}
.swatches span {{ display: flex; align-items: center; gap: .4rem; }}
.swatches i {{ width: 1.4rem; height: 1.4rem; border-radius: 4px; border: 1px solid rgba(0,0,0,.1); }}

.ideas {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 1rem; }}
.idea {{ background: #fff; border: 1px solid #e3e7ee; border-radius: 10px; padding: 1.25rem; display: flex; flex-direction: column; gap: .9rem; }}
.idea p {{ color: #4d5868; font-size: .85rem; margin: -.5rem 0 0; }}
.pair {{ display: flex; gap: 1rem; justify-content: center; }}
.pair div {{ width: 120px; height: 120px; }}
.sizes {{ display: flex; align-items: end; gap: 1rem; }}
.lockup {{ display: flex; align-items: center; gap: .55rem; padding: .7rem .9rem; border: 1px solid #e3e7ee; border-radius: 8px; }}
.lockup .m {{ width: 32px; height: 32px; flex: none; }}
.wm {{ font-weight: 700; font-size: 20px; letter-spacing: -.015em; line-height: 1; }}

.moods {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(160px, 1fr)); gap: 1rem; }}
.moods figure {{ margin: 0; background: #fff; border: 1px solid #e3e7ee; border-radius: 10px; padding: 1rem .75rem .75rem; text-align: center; }}
.moods .art {{ width: 120px; height: 140px; margin: 0 auto .5rem; }}
.moods figcaption {{ font-size: .8rem; color: #6a7585; }}
.moods figcaption b {{ display: block; color: {INK}; font-size: .9rem; }}
.moods.on-teal figure {{ background: {TEAL}; border-color: {TEAL}; }}
.moods.on-teal figcaption, .moods.on-teal figcaption b {{ color: {CREAM}; }}

/* In use: built on Neytandinn's own tokens */
.use {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 1rem; }}
.card {{ background: #fff; border: 1px solid #e3e7ee; border-radius: 8px; padding: 14px 16px; }}
.card h3 {{ font-size: .75rem; text-transform: uppercase; letter-spacing: .04em; color: #6a7585; font-weight: 500; margin-bottom: .6rem; }}
.navbar {{ display: flex; align-items: center; gap: 10px; padding: 10px 14px; border-bottom: 1px solid #e3e7ee; margin: -14px -16px 12px; }}
.navbar .m {{ width: 32px; height: 32px; }}
.navbar .wm {{ font-size: 18px; }}
.navbar nav {{ margin-left: auto; display: flex; gap: 14px; color: #6a7585; font-size: 13px; }}
.say {{ display: flex; gap: 12px; align-items: center; }}
.say .art {{ width: 64px; height: 75px; flex: none; }}
.say p {{ margin: 0; font-size: 14px; }}
.say small {{ display: block; color: #6a7585; font-size: 12px; margin-top: 2px; }}
.pill {{ display: inline-block; border-radius: 4px; padding: 1px 7px; font-size: 12px; font-weight: 600; font-variant-numeric: tabular-nums; }}
.pill.up {{ background: #fbe9e6; color: {UP}; }}
.pill.down {{ background: #e4f3ea; color: {DOWN}; }}
.blank {{ text-align: center; padding: 1rem 0 .5rem; }}
.blank .art {{ width: 96px; height: 112px; margin: 0 auto .5rem; }}
.blank p {{ margin: 0; font-weight: 600; }}
.blank small {{ color: #6a7585; }}
.avatars {{ display: flex; align-items: center; gap: 12px; }}
.avatars div {{ flex: none; }}
.avatars p {{ margin: 0; font-size: 13px; color: #6a7585; }}

.printing .art {{ width: 72px; height: 84px; margin: 0 auto .5rem; }}
.printing .row {{ animation: print 2.4s steps(1) infinite; }}
.printing .row:nth-of-type(2) {{ animation-delay: .4s; }}
.printing .row:nth-of-type(3) {{ animation-delay: .8s; }}
.printing .row:nth-of-type(4) {{ animation-delay: 1.2s; }}
@keyframes print {{ 0% {{ opacity: 0; }} 25% {{ opacity: 1; }} 90% {{ opacity: 1; }} }}
@media (prefers-reduced-motion: reduce) {{ .printing .row {{ animation: none; }} }}
</style>
</head>
<body>
<main>

<h1>Neytandinn</h1>
<p class="intro">Marks for Neytandinn and, beside each, its owner Strimillinn, and a mascot for Neytandinn. Ideas, not decisions. Back to <a href="../ideas.html">ideas</a>.</p>

<h2>The mark now</h2>
<p class="note">A strip of paper bent into an n: a strimill. Every direction below keeps that. The icon's teal isn't the site's green (<code>--ny-accent</code>), and the green also means "price down". Pick the teal for the brand and keep green for the data.</p>
<div class="now">
	<img src="current.png" width="128" height="128" alt="The current Neytandinn icon">
	<img src="current.png" width="64" height="64" alt="">
	<img src="current.png" width="32" height="32" alt="">
	<img src="current.png" width="16" height="16" alt="">
	<div class="swatches">
		<span><i style="background:{TEAL}"></i>{TEAL} icon</span>
		<span><i style="background:{CREAM}"></i>{CREAM} icon</span>
		<span><i style="background:{DOWN}"></i>{DOWN} site accent, price down</span>
		<span><i style="background:{UP}"></i>{UP} price up</span>
		<span><i style="background:{INK}"></i>{INK} ink</span>
	</div>
</div>

<h2>The strip, refined</h2>
<p class="note">Neytandinn cream on teal, Strimillinn teal on cream: the consumer holds the receipt, the business prints it. At 64, 32 and 16 pixels, and in the navbar.</p>
<div class="ideas">
{"".join( direction( *d ) for d in DIRECTIONS )}
</div>

<h2>Strimli <small style="font-weight:400;color:#6a7585">the receipt</small></h2>
<p class="note">The strimill itself, with a face. It belongs to both brands: Neytandinn's mascot, and Strimillinn's when it has a public face. Its moods follow what the site says about the data, never about a shop.</p>
{moods( strimli, "Strimli" )}

<h2>Tófa <small style="font-weight:400;color:#6a7585">the arctic fox</small></h2>
<p class="note">Iceland's only native land mammal: canny, careful with its stores, and white in winter, brown in summer, like prices that move with the seasons. It fetches the receipts and reads them. With Tófa as Neytandinn's mascot, Strimli stays Strimillinn's.</p>
{moods( tofa, "Tófa" )}
<div class="moods on-teal" style="margin-top:1rem">{"".join( f'<figure><div class="art">{svg( tofa( k, SNOW ), "0 0 120 140" )}</div><figcaption><b>{n}</b>in the winter coat</figcaption></figure>' for k, n, _ in MOODS[:3] )}</div>

<h2>In use</h2>
<p class="note">On Neytandinn's own tokens. The mascot speaks where the site has an opinion: a price change, an empty list, a broken page.</p>
<div class="use">
	<div class="card">
		<div class="navbar"><div class="m">{svg( torn )}</div><span class="wm">Neytandinn</span><nav><span>Vörur</span><span>Verslanir</span><span>Verðvísitala</span></nav></div>
		<div class="say"><div class="art">{svg( tofa( "higher" ), "0 0 120 140" )}</div><p>Mjólkurvörur hafa hækkað um <span class="pill up">+3,1%</span> á tólf mánuðum.<small>Meira en verðlag almennt, <span class="pill up">+2,4%</span></small></p></div>
	</div>
	<div class="card">
		<h3>Lækkun</h3>
		<div class="say"><div class="art">{svg( strimli( "lower" ), "0 0 120 140" )}</div><p>Kaffi hefur lækkað um <span class="pill down">−4,8%</span> síðan í september.<small>Meðalverð á kíló, allar verslanir</small></p></div>
	</div>
	<div class="card">
		<h3>Minna í pakkanum</h3>
		<div class="say"><div class="art">{svg( tofa( "less" ), "0 0 120 140" )}</div><p>Sama verð, 450 g í stað 500 g.<small>Kílóverðið hefur því hækkað um <span class="pill up">+11,1%</span></small></p></div>
	</div>
	<div class="card">
		<div class="blank"><div class="art">{svg( strimli( "empty" ), "0 0 120 140" )}</div><p>Engir strimlar enn</p><small>Settu inn fyrsta strimilinn og hann birtist hér.</small></div>
	</div>
	<div class="card">
		<div class="blank"><div class="art">{svg( tofa( "error" ), "0 0 120 140" )}</div><p>Þessi síða fannst ekki</p><small>Kannski var hún aldrei til, eða við rifum hana af.</small></div>
	</div>
	<div class="card">
		<div class="blank printing"><div class="art">{svg( receipt( 30, 90, 14, 126 ) + "".join( f'<path class="row" d="M38 {y}H58M70 {y}H82" stroke="{INK}" stroke-width="3" opacity=".4"/>' for y in ( 40, 56, 72, 88 ) ), "0 0 120 140" )}</div><p>Les strimilinn…</p><small>Þetta tekur yfirleitt nokkrar sekúndur.</small></div>
	</div>
	<div class="card">
		<h3>Avatars</h3>
		<div class="avatars">
			<div style="width:56px;height:56px">{head}</div>
			<div style="width:32px;height:32px">{head}</div>
			<div style="width:16px;height:16px">{head}</div>
			<p>Tófa's head, for replies, notifications and the share image.</p>
		</div>
	</div>
</div>

</main>
</body>
</html>
'''


if __name__ == "__main__":
	Path( __file__ ).with_name( "index.html" ).write_text( page() )
