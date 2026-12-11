"""
The galdramaður, kynngi's sorcerer, Gottskálk: a small figure in a wanderer's hat, a Norse hood or a pointed hood, with a white beard and eyes glowing in its shadow,
a lopapeysa pattern knitted round his hem, and a staff topped with the stave's fork holding a lapis orb. Or Gottskálk the Cruel, the bishop himself, in mitre and chasuble, with a crozier.
Each mood is an SVG <symbol> on a 64 unit grid. Shared by galdramadur.py, which writes galdramadur.html.
"""

INK = "#1c1924"
CLOAK = "#433a62"
SHADE = "#2f2848"
BEARD = "#eee7d7"
STRAND = "#c9bfab"
WOOD = "#8a6640"
LAPIS = "#2f45c8"
GLOW = "#8c9cff"
AMBER = "#e8930c"
CINNABAR = "#c4362b"
RED_BOOK = "#8e1f24"
SMOKE = "#8f8999"
FADED_CLOAK = "#6f6a7c"
FADED_SHADE = "#5b5668"

HAT = "#3a3150"
CAPE = "#55497c"

VESTMENT = "#6b1d27"
VESTMENT_SHADE = "#47121b"
GOLD = "#d9a441"
MITRE = "#efe6d2"

# What he wears on his head: "hat", a broad-brimmed wanderer's hat, as Óðinn wears walking among people, over a rounded hood;
# "hood", a rounded Norse hood with a shoulder cape; "point", a pointed hood drooping to the right; or "mitre", the bishop's
HEAD = "hat"

ROUNDED = "M30.5 8.5 C36.5 8.5 40.4 13 40.6 19.5 C41.2 27 43 35 45.5 44 C47 50 48.5 55 50 58.5 Q31 61.5 12.5 58.5 C13.5 56 15 53 16 49 C18 41 19.8 33 20.8 26 C21.2 14 25 8.5 30.5 8.5 Z"
POINTED = "M31 8 C34 4 39 2.8 44.5 5.5 C41.5 6.8 40.2 10 40.2 16 C41 25 43 35 45.5 44 C47 50 48.5 55 50 58.5 Q31 61.5 12.5 58.5 C13.5 56 15 53 16 49 C18 41 20 33 22.5 25 C24.2 19 27 13 31 8 Z"


def silhouette():
	return POINTED if HEAD == "point" else ROUNDED


def bishop():
	return HEAD == "mitre"


def cloak( id, fill=None, shade=None, cape=CAPE ):
	"""The cloak, or for the bishop a chasuble with a gold orphrey down its front"""
	fill = fill or ( VESTMENT if bishop() else CLOAK )
	shade = shade or ( VESTMENT_SHADE if bishop() else SHADE )
	out = f'''<clipPath id="{id}-hood"><path d="{silhouette()}" /></clipPath>
		<g fill="{INK}"><ellipse cx="26" cy="59.6" rx="3.4" ry="1.9" /><ellipse cx="35.5" cy="59.6" rx="3.4" ry="1.9" /></g>
		<path d="{silhouette()}" fill="{fill}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round" />
		<path d="M30 30 C27 40 24 50 22.5 59.5 M38.5 34 C39.5 43 41 51 43 59" fill="none" stroke="{shade}" stroke-width="1.4" stroke-linecap="round" />'''
	if HEAD == "hood":
		out += f'<path d="M21 26.5 C19.6 31 18.4 35.5 17.6 39.5 Q30.5 44.5 43.6 39.5 C42.8 35.5 41.6 31 40.6 26.5 C37 29.5 24.5 29.5 21 26.5 Z" fill="{cape}" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round" />'
	if bishop():
		out += f'<path d="M30.5 40 V61" clip-path="url(#{id}-hood)" stroke="{GOLD}" stroke-width="2.6" />'
	return out


def yoke( id, light=None, dots=None ):
	"""A lopapeysa pattern knitted round the hem: a row of peaks over a row of dots, between two plain rows. The bishop's is embroidered in gold"""
	light = light or ( GOLD if bishop() else BEARD )
	dots = dots or ( GOLD if bishop() else GLOW )
	peaks = "".join( f"L{x + 1.5} 50.6 L{x + 3} 53 " for x in range( 12, 50, 3 ) )
	row = "".join( f'<circle cx="{x + 1.5}" cy="55.6" r=".6" fill="{dots}" />' for x in range( 12, 50, 3 ) )
	return f'''<g clip-path="url(#{id}-hood)">
			<path d="M10 49 Q31 51.5 52 49 M10 57.3 Q31 59.8 52 57.3" fill="none" stroke="{light}" stroke-width="1" />
			<path d="M10.5 53 {peaks}" fill="none" stroke="{light}" stroke-width="1" stroke-linejoin="round" />
			{row}
		</g>'''


def face( id, eyes, fill=CLOAK, shade=SHADE, brim=True, hat=( 0, 0, 0 ), hat_colour=None ):
	"""
	The shadow inside the hood and the eyes in it. Under a hood, its brim is pulled down over them in a V: a glare.
	Under the hat, the hat's brim does that, and under the mitre, his brows. hat is ( rotation, dx, dy ), for knocking it askew or tipping it over his eyes
	"""
	out = ""
	if HEAD == "hood":
		out += f'<ellipse cx="30.5" cy="23.6" rx="8.4" ry="8" fill="{shade}" />'
	out += f'<ellipse cx="30.5" cy="23.8" rx="6.6" ry="6.2" fill="{INK}" />{eyes}'
	if brim and bishop():
		out += f'<path d="M24.8 20.2 L29.6 22.6 M36.2 20 L31.6 22.4" fill="none" stroke="{BEARD}" stroke-width="2" stroke-linecap="round" />'
	if brim and HEAD in ( "hood", "point" ):
		out += f'''<g clip-path="url(#{id}-hood)">
			<path d="M20 15 L20 19.2 C26.5 21 29.5 22.6 30.7 22.6 C32 22.6 35 21 41 19.2 L41 15 Z" fill="{fill}" />
			<path d="M20 19.4 C26.5 21.2 29.5 22.8 30.7 22.8 C32 22.8 35 21.2 41 19.4" fill="none" stroke="{shade}" stroke-width="1" stroke-linecap="round" />
		</g>'''
	rotation, dx, dy = hat
	if bishop():
		out += f'''<g transform="translate({dx} {dy}) rotate({rotation} 30.5 18)">
			<path d="M23.2 19.4 L22.6 11 C22.6 7 26 4.2 30.5 1.4 C35 4.2 38.4 7 38.4 11 L37.8 19.4 C33 20.6 28 20.6 23.2 19.4 Z" fill="{hat_colour or MITRE}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round" />
			<path d="M30.5 2.6 V19.6 M23 16.4 C28 17.6 33 17.6 38 16.4" fill="none" stroke="{GOLD}" stroke-width="2" />
		</g>'''
	if HEAD == "hat":
		out += f'''<g transform="translate({dx} {dy}) rotate({rotation} 30.5 18)">
			<path d="M12.6 20.4 C16 15.4 45 14.6 48.6 19.2 C46.5 23.4 16.5 24.4 12.6 20.4 Z" fill="{hat_colour or HAT}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round" />
			<path d="M23.4 18.6 C23.2 12.5 26.8 5.6 31 5.6 C35.2 5.6 38.2 12.5 37.8 18.4 C33 19.8 28 19.9 23.4 18.6 Z" fill="{hat_colour or HAT}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round" />
			<path d="M23.5 16.2 C28 17.4 33 17.3 37.8 16" fill="none" stroke="{GLOW}" stroke-width="1.3" />
		</g>'''
	return out


def glowing_eyes( colour=GLOW, r=1.7, dy=0 ):
	return f'<circle cx="28" cy="{24.3 + dy}" r="{r}" fill="{colour}" /><circle cx="33.6" cy="{24 + dy}" r="{r}" fill="{colour}" />'


def beard( frazzled=False ):
	if frazzled:
		outline = "M25 27.5 L23.6 31 L25.4 32.5 L24.6 36 L26.8 37 L27 40.5 L29.3 40.8 L30.5 45 L31.7 40.8 L34 40.5 L34.2 37 L36.4 36 L35.6 32.5 L37.4 31 L36 27.5 C33 29.6 28 29.6 25 27.5 Z"
	else:
		outline = "M25 27.5 C23.5 32.5 25.5 38.5 30.5 45.5 C35.5 38.5 37.5 32.5 36 27.5 C33 29.6 28 29.6 25 27.5 Z"
	return f'''<path d="{outline}" fill="{BEARD}" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round" />
		<path d="M28.3 31 C28.8 35 29.8 38.5 30.4 41.5 M33 31 C32.6 35 31.6 38.5 30.8 41.5" fill="none" stroke="{STRAND}" stroke-width="1" stroke-linecap="round" />'''


def staff( orb=GLOW, top=14, halo=True, tilt=0, crack=False ):
	"""The staff, its head the stave's fork, holding the orb; the bishop's a crozier, its crook curled round the orb. Tilted about its foot"""
	x = 47
	if bishop():
		shape = f"M{x} {top + 1} V59.5 M{x} {top + 1} C{x + 5.5} {top - 1} {x + 5.5} {top - 9} {x} {top - 9.2} C{x - 4.6} {top - 9.2} {x - 6} {top - 5} {x - 4.2} {top - 2.6}"
	else:
		shape = f"M{x} {top} V59.5 M{x} {top + 2} L{x - 3.5} {top - 4} M{x} {top + 2} L{x + 3.5} {top - 4}"
	out = f'<g transform="rotate({tilt} {x} 59.5)">'
	if halo:
		out += f'<circle cx="{x}" cy="{top - 3.5}" r="7" fill="{orb}" fill-opacity=".18" />'
	out += f'''<path d="{shape}" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" />
		<path d="{shape}" fill="none" stroke="{GOLD if bishop() else WOOD}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
		<circle cx="{x}" cy="{top - 3.5}" r="{2.4 if bishop() else 3.2}" fill="{orb}" stroke="{INK}" stroke-width="1.3" />'''
	if crack:
		out += f'<path d="M{x - 1.4} {top - 6} L{x + .4} {top - 4} L{x - .8} {top - 2.6} L{x + 1} {top - 1}" fill="none" stroke="#fff" stroke-width=".9" stroke-linecap="round" stroke-linejoin="round" />'
	return out + "</g>"


def arm( hand=( 45.6, 36 ), fill=None ):
	"""A sleeve from the shoulder to the hand on the staff"""
	fill = fill or ( VESTMENT_SHADE if bishop() else SHADE )
	hx, hy = hand
	return f'''<path d="M37.5 28 C40.5 29.5 {hx - 2.5} {hy - 4} {hx - .5} {hy - 1.6} L{hx - 2.6} {hy + 2} C{hx - 5} {hy - .5} 39 35 37 34 Z" fill="{fill}" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round" />
		<circle cx="{hx}" cy="{hy}" r="2.5" fill="{BEARD}" stroke="{INK}" stroke-width="1.3" />'''


def sparkle( x, y, size, colour ):
	s = size
	return f'<path d="M{x} {y - s} L{x + s * .28} {y - s * .28} L{x + s} {y} L{x + s * .28} {y + s * .28} L{x} {y + s} L{x - s * .28} {y + s * .28} L{x - s} {y} L{x - s * .28} {y - s * .28} Z" fill="{colour}" />'


def content():
	"""At rest. The mark"""
	return cloak( "content" ) + yoke( "content" ) + staff() + arm() + face( "content", glowing_eyes() ) + beard()


def cast():
	"""Success: the staff raised, the orb blazing, sparks in the air"""
	top = 13
	rays = "".join( f'<path d="M{47 + 5.5 * dx} {top - 3.5 + 5.5 * dy} L{47 + 7.8 * dx} {top - 3.5 + 7.8 * dy}" />' for dx, dy in ( ( 0, -1 ), ( .71, -.71 ), ( 1, 0 ), ( -.71, -.71 ), ( -1, 0 ) ) )
	return ( f'<circle cx="47" cy="{top - 3.5}" r="9" fill="{GLOW}" fill-opacity=".14" />'
		+ cloak( "cast" ) + yoke( "cast" )
		+ f'<g transform="translate(0 -4)">{staff( top=top + 4, halo=False )}</g>'
		+ f'<g fill="none" stroke="{GLOW}" stroke-width="1.6" stroke-linecap="round">{rays}</g>'
		+ arm( ( 45.6, 31 ) ) + face( "cast", glowing_eyes( r=2 ) ) + beard()
		+ sparkle( 56.5, 20, 2.6, GLOW ) + sparkle( 36, 4, 2, GLOW ) + sparkle( 58.5, 6, 1.6, GLOW ) )


def puzzled():
	"""A warning: nose in Rauðskinna, the old red grimoire, eyes amber, the orb guttering"""
	book = f'''<path d="M22 41 L30.5 43 L39 41 L39 47.5 L30.5 49.5 L22 47.5 Z" fill="{RED_BOOK}" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round" />
		<path d="M23 40 L30.5 41.8 L38 40 L38 46.4 L30.5 48.2 L23 46.4 Z" fill="{BEARD}" stroke="{INK}" stroke-width="1.1" stroke-linejoin="round" />
		<path d="M30.5 41.8 V48.2" stroke="{INK}" stroke-width="1" />
		<path d="M24.8 42.6 L28.6 43.5 M24.8 44.4 L28.6 45.3 M32.4 43.5 L36.2 42.6 M32.4 45.3 L36.2 44.4" stroke="{STRAND}" stroke-width=".8" stroke-linecap="round" />
		<circle cx="21.6" cy="45" r="2.3" fill="{BEARD}" stroke="{INK}" stroke-width="1.2" />
		<circle cx="39.4" cy="45" r="2.3" fill="{BEARD}" stroke="{INK}" stroke-width="1.2" />'''
	return ( cloak( "puzzled" ) + yoke( "puzzled" ) + staff( orb=AMBER, halo=False, tilt=6 )
		+ face( "puzzled", glowing_eyes( AMBER, r=1.4, dy=1.2 ) ) + beard() + book
		+ sparkle( 55.5, 12, 2.4, AMBER ) )


def backfired():
	"""An error: the spell went off in his face. Knocked askew, beard singed, orb cracked, eyes crossed out, smoke rising"""
	eyes = "".join( f'<path d="M{x - 1.5} {y - 1.5} L{x + 1.5} {y + 1.5} M{x + 1.5} {y - 1.5} L{x - 1.5} {y + 1.5}" stroke="{CINNABAR}" stroke-width="1.4" stroke-linecap="round" />' for x, y in ( ( 28, 24.6 ), ( 33.6, 24.3 ) ) )
	smoke = f'''<g fill="{SMOKE}" fill-opacity=".55">
		<circle cx="44" cy="6" r="3.2" /><circle cx="49.5" cy="4.2" r="2.5" /><circle cx="53.5" cy="7.6" r="2.1" /><circle cx="39.5" cy="3.6" r="1.9" />
	</g>'''
	figure = cloak( "backfired" ) + yoke( "backfired" ) + arm( ( 44, 38 ) ) + face( "backfired", eyes, brim=False, hat=( -24, -5, -5 ) ) + beard( frazzled=True )
	return ( staff( orb=CINNABAR, halo=False, tilt=16, crack=True )
		+ f'<g transform="rotate(-7 31 59)">{figure}</g>' + smoke )


def asleep():
	"""Expired: nodded off where he stood, hood over his eyes, the orb gone out, the colour faded"""
	eyes = f'<path d="M26.3 25 Q28 26.4 29.7 25 M31.9 24.7 Q33.6 26.1 35.3 24.7" fill="none" stroke="{SMOKE}" stroke-width="1" stroke-linecap="round" />'
	zs = f'<g fill="none" stroke="{SMOKE}" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 10 H19.5 L16 13.5 H19.5" /><path d="M10.5 4.5 H13 L10.5 7 H13" /></g>'
	global GOLD
	gold, GOLD = GOLD, "#a8a08e" # The bishop's gold fades too
	try:
		return ( cloak( "asleep", FADED_CLOAK, FADED_SHADE, "#7d7890" ) + yoke( "asleep", "#d9d3c6", "#b0aabb" ) + staff( orb="#7d7888", halo=False, tilt=-4 )
			+ arm( ( 44.4, 36.4 ), FADED_SHADE ) + face( "asleep", eyes, FADED_CLOAK, FADED_SHADE, hat=( 4, 0, 2.6 ), hat_colour="#c9c3b6" if bishop() else "#5b5668" ) + beard() + zs )
	finally:
		GOLD = gold


MOODS = {
	"content": content,
	"cast": cast,
	"puzzled": puzzled,
	"backfired": backfired,
	"asleep": asleep,
}


def symbols( prefix="s" ):
	"""Every mood as a <symbol id="{prefix}-{mood}">, in the current HEAD. The clip ids get the prefix too, so several sets can share a page"""
	out = []
	for name, draw in MOODS.items():
		svg = draw().replace( '-hood"', f'-{prefix}-hood"' ).replace( "-hood)", f"-{prefix}-hood)" )
		out.append( f'<symbol id="{prefix}-{name}" viewBox="0 0 64 64">{svg}</symbol>' )
	return "\n".join( out )
