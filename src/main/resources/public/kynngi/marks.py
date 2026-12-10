"""
The tilberi, kynngi's character: a witch's familiar made from a rib wound in grey wool, sent out to fetch.
Each mood is an SVG <symbol> on a 64 unit grid. Shared by tilberi.py, which writes tilberi.html.
"""

import math

INK = "#1c1924"
WOOL = "#ddd6c7"
WRAP = "#b3aa98"
ASH = "#b9b1a1"
LAPIS = "#2f45c8"
GLOW = "#8c9cff"
AMBER = "#e8930c"
CINNABAR = "#c4362b"
MILK = "#fbf8f1"


def fluff( cx, cy, rx, ry, n=22, bump=1.09, rot=0 ):
	"""A woolly outline: an ellipse with a scalloped edge"""
	r = math.radians( rot )

	def point( a, k=1 ):
		x = rx * k * math.cos( a )
		y = ry * k * math.sin( a )
		return ( cx + x * math.cos( r ) - y * math.sin( r ), cy + x * math.sin( r ) + y * math.cos( r ) )

	d = ""
	for i in range( n ):
		a0 = 2 * math.pi * i / n
		a1 = 2 * math.pi * ( i + 1 ) / n
		p0, c, p1 = point( a0 ), point( ( a0 + a1 ) / 2, bump ), point( a1 )
		if i == 0:
			d += f"M{p0[0]:.2f} {p0[1]:.2f} "
		d += f"Q{c[0]:.2f} {c[1]:.2f} {p1[0]:.2f} {p1[1]:.2f} "
	return d + "Z"


BODY = fluff( 32, 34, 16.5, 22, rot=-8 )


def body( id, path=BODY, wool=WOOL, wrap=WRAP, rim=INK, slope=-6, step=4 ):
	"""The wool, wound in diagonal turns, clipped to the outline"""
	turns = "".join( f'<path d="M4 {y} C20 {y + 3} 40 {y + slope} 60 {y + slope * 2}" />' for y in range( 6, 84, step ) )
	return f'''<clipPath id="{id}-clip"><path d="{path}" /></clipPath>
		<path d="{path}" fill="{wool}" />
		<g clip-path="url(#{id}-clip)" fill="none" stroke="{wrap}" stroke-width="1" stroke-linecap="round">{turns}</g>
		<path d="{path}" fill="none" stroke="{rim}" stroke-width="1.8" stroke-linejoin="round" />'''


def feet( wool=WRAP ):
	return f'<g fill="{wool}" stroke="{INK}" stroke-width="1.4"><ellipse cx="25" cy="56.8" rx="3.8" ry="2.2" /><ellipse cx="38.5" cy="56.2" rx="3.8" ry="2.2" /></g>'


def tail( colour=WRAP ):
	return f'<path d="M45 47 C51 49.5 55 55 51.5 58.5 C48.5 61 45.5 57.5 48.8 56.6" fill="none" stroke="{colour}" stroke-width="1.8" stroke-linecap="round" />'


def stave( colour=LAPIS ):
	"""Its maker's mark, drawn small on the wool"""
	return f'<g fill="none" stroke="{colour}" stroke-width="1.1" stroke-linecap="round" transform="rotate(-14 23 47)"><path d="M23 42.5 V50 M23 44.5 L21 42.5 M23 44.5 L25 42.5 M23 46.5 L25.6 45.2" /></g>'


# The eyes sit in hollows in the wool, under heavy woollen lids

HOLLOWS = ( ( 25.5, 29 ), ( 38.5, 27.8 ) )


def hollows():
	return "".join( f'<ellipse cx="{x}" cy="{y}" rx="4.6" ry="5.4" fill="{INK}" />' for x, y in HOLLOWS )


def lids( drop=2.6 ):
	"""Wool over the top of each hollow, sloping down towards the middle: a glare. The more it drops, the darker the look"""
	out = ""
	for ( x, y ), inward in zip( HOLLOWS, ( 1, -1 ) ):
		top = y - 5.4
		outer, inner = x - inward * 5.8, x + inward * 5.8
		out += f'<path d="M{outer} {top - 1.5} L{outer} {top + .6} L{inner} {top + drop + .6} L{inner} {top - 1.5} Z" fill="{WOOL}" />'
		out += f'<path d="M{outer} {top + .6} L{inner} {top + drop + .6}" stroke="{WRAP}" stroke-width="1.1" stroke-linecap="round" />'
	return out


def glowing_eyes( colour=GLOW, r=2.5, dx=.5, dy=.8 ):
	out = ""
	for x, y in HOLLOWS:
		out += f'<circle cx="{x + dx}" cy="{y + dy}" r="{r}" fill="{colour}" />'
		out += f'<circle cx="{x + dx + .8}" cy="{y + dy - .8}" r="{r * .3:.2f}" fill="#fff" />'
	return out


def content():
	"""At rest. The mark"""
	return feet() + tail() + body( "content" ) + hollows() + glowing_eyes() + lids() + stave()


def fetched():
	"""Success: back with a full pail, eyes creased with pleasure"""
	pail = f'''<path d="M47.5 40.5 C49 35.5 55 35.5 56.5 40.5" fill="none" stroke="{INK}" stroke-width="1.3" />
		<path d="M46 41 L58 41 L56.6 52 L47.4 52 Z" fill="{LAPIS}" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round" />
		<ellipse cx="52" cy="41.3" rx="5.6" ry="1.3" fill="{MILK}" stroke="{INK}" stroke-width="1" />'''
	eyes = "".join( f'<path d="M{x - 3} {y + 1.6} Q{x} {y - 2.6} {x + 3} {y + 1.6}" fill="none" stroke="{GLOW}" stroke-width="2" stroke-linecap="round" />' for x, y in HOLLOWS )
	glow = f'<circle cx="32" cy="34" r="29" fill="{GLOW}" fill-opacity=".14" />'
	return glow + feet() + body( "fetched" ) + hollows() + eyes + stave() + pail


def wary():
	"""A warning: eyes wide and amber, a strand pulled loose and standing up"""
	strand = f'<path d="M33 12.6 C33.5 8 30 7 31.5 3.5 C32.5 1.5 35 2 34.6 4" fill="none" stroke="{WRAP}" stroke-width="1.6" stroke-linecap="round" />'
	spark = f'<path d="M52 13 L53.2 16.6 L56.8 17.8 L53.2 19 L52 22.6 L50.8 19 L47.2 17.8 L50.8 16.6 Z" fill="{AMBER}" />'
	return feet() + tail() + strand + body( "wary" ) + hollows() + glowing_eyes( AMBER, r=1.7, dx=0, dy=0 ) + stave() + spark


UNRAVELLED = fluff( 31, 38, 14, 17.5, n=18, bump=1.1, rot=14 )


def unravelled():
	"""An error: coming undone, yarn looping off it in a tangle, eyes gone red"""
	loose = f'''<g fill="none" stroke="{WRAP}" stroke-width="1.8" stroke-linecap="round">
		<path d="M40 25 C48 18 58 22 54 30 C50 37 42 30 48 26 C54 22 60 30 57 38 C54 46 60 52 56 58" />
		<path d="M20 30 C12 26 8 34 13 37 C17 40 18 33 14 33" />
	</g>'''
	eyes = ""
	for x, y in ( ( 25, 34.5 ), ( 36, 32.5 ) ):
		eyes += f'<ellipse cx="{x}" cy="{y}" rx="4.2" ry="4.8" fill="{INK}" />'
		eyes += f'<path d="M{x - 1.8} {y - 1.8} L{x + 1.8} {y + 1.8} M{x + 1.8} {y - 1.8} L{x - 1.8} {y + 1.8}" stroke="{CINNABAR}" stroke-width="1.6" stroke-linecap="round" />'
	feet_tilted = f'<g fill="{WRAP}" stroke="{INK}" stroke-width="1.4"><ellipse cx="23" cy="55.5" rx="3.6" ry="2.1" transform="rotate(14 23 55.5)" /><ellipse cx="35" cy="57.5" rx="3.6" ry="2.1" /></g>'
	return feet_tilted + loose + body( "unravelled", UNRAVELLED, slope=-3 ) + eyes + f'<g transform="rotate(14 32 47)">{stave( CINNABAR )}</g>'


HEAP = fluff( 32, 50, 22, 9, n=20, bump=1.12 )


def unwound():
	"""Expired: wound all the way down to a heap of wool, eyes shut, the rib it was made from showing"""
	eyes = "".join( f'<path d="M{x - 3} {y} Q{x} {y + 2.2} {x + 3} {y}" fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round" />' for x, y in ( ( 26, 47.5 ), ( 38, 47.5 ) ) )
	thread = f'<path d="M53 52 C58 52 60 56 56 58.5" fill="none" stroke="{ASH}" stroke-width="1.6" stroke-linecap="round" />'
	bone = "M37 44 C38.5 39 42 35.5 47 34"
	rib = f'<path d="{bone}" fill="none" stroke="#8f877a" stroke-width="4.4" stroke-linecap="round" /><circle cx="47.6" cy="33.8" r="2.6" fill="#f3efe6" stroke="#8f877a" stroke-width="1" /><path d="{bone}" fill="none" stroke="#f3efe6" stroke-width="2.4" stroke-linecap="round" />'
	return thread + rib + body( "unwound", HEAP, wool="#e6e0d3", wrap="#cdc5b5", rim="#8f877a", slope=-1, step=3 ) + eyes


MOODS = {
	"content": content,
	"fetched": fetched,
	"wary": wary,
	"unravelled": unravelled,
	"unwound": unwound,
}


def symbols():
	"""Every mood as a <symbol id="t-{mood}">"""
	return "\n".join( f'<symbol id="t-{name}" viewBox="0 0 64 64">{draw()}</symbol>' for name, draw in MOODS.items() )


def standalone( name ):
	"""A mood as a standalone SVG file"""
	return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">{MOODS[ name ]()}</svg>\n'
