"""
Writes the kynngi site look's images to webserver-resources: gottskalk.svg, Gottskálk the bishop at rest,
used as the favicon, in the sidebar, on the powered-by badge and in the start page hero. Run: python3 -B site_assets.py
"""

import os

import sorcerer

HERE = os.path.dirname( os.path.abspath( __file__ ) )
OUT = os.path.join( HERE, "..", "..", "webserver-resources" )

if __name__ == "__main__":
	sorcerer.HEAD = "mitre"
	with open( os.path.join( OUT, "gottskalk.svg" ), "w" ) as f:
		f.write( f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">{sorcerer.content()}</svg>\n' )
