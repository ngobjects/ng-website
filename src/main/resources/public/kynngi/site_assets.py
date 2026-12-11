"""
Writes the kynngi site look's images to webserver-resources: gottskalk.svg, Gottskálk the bishop at rest, for the
start page hero, and gottskalk-small.svg, his bust drawn plainly for small sizes: the favicon, the sidebar and the
powered-by badge. Run: python3 -B site_assets.py
"""

import os

import sorcerer

HERE = os.path.dirname( os.path.abspath( __file__ ) )
OUT = os.path.join( HERE, "..", "..", "webserver-resources" )

# The bust on a 32 unit grid: mitre, the glare under it, the beard, the chasuble's shoulders. No crozier, no hem, no hatching
SMALL = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">
	<path d="M3.6 32 C4.6 24.4 9.6 21.4 16 21.4 C22.4 21.4 27.4 24.4 28.4 32 Z" fill="{sorcerer.VESTMENT}" stroke="{sorcerer.INK}" stroke-width="1.2" stroke-linejoin="round" />
	<path d="M16 25 V32" stroke="{sorcerer.GOLD}" stroke-width="2.2" />
	<ellipse cx="16" cy="18" rx="7.6" ry="7" fill="{sorcerer.VESTMENT}" stroke="{sorcerer.INK}" stroke-width="1.2" />
	<ellipse cx="16" cy="17.8" rx="5.6" ry="4.6" fill="{sorcerer.INK}" />
	<circle cx="13.7" cy="18.2" r="1.35" fill="{sorcerer.GLOW}" />
	<circle cx="18.3" cy="18" r="1.35" fill="{sorcerer.GLOW}" />
	<path d="M11.6 15.8 L15 17.2 M20.4 15.6 L17 17" stroke="{sorcerer.BEARD}" stroke-width="1.3" stroke-linecap="round" />
	<path d="M11.8 20.8 C12.2 24.2 14.4 27.2 16 29.4 C17.6 27.2 19.8 24.2 20.2 20.8 C18 21.8 14 21.8 11.8 20.8 Z" fill="{sorcerer.BEARD}" stroke="{sorcerer.INK}" stroke-width="1" stroke-linejoin="round" />
	<path d="M9.4 13.6 L9 6.8 C9 4.2 12 2.2 16 .8 C20 2.2 23 4.2 23 6.8 L22.6 13.6 C18 14.6 14 14.6 9.4 13.6 Z" fill="{sorcerer.MITRE}" stroke="{sorcerer.INK}" stroke-width="1.2" stroke-linejoin="round" />
	<path d="M16 1.6 V14.2 M9.3 11.4 C14 12.4 18 12.4 22.7 11.4" fill="none" stroke="{sorcerer.GOLD}" stroke-width="2" />
</svg>
'''

if __name__ == "__main__":
	sorcerer.HEAD = "mitre"
	with open( os.path.join( OUT, "gottskalk.svg" ), "w" ) as f:
		f.write( f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">{sorcerer.content()}</svg>\n' )
	with open( os.path.join( OUT, "gottskalk-small.svg" ), "w" ) as f:
		f.write( SMALL )
