"""Logo ideas for wonder-slim, the slimmed down Project Wonder. Writes four sheets:

wonder-slim.html  the first round: marks about the word "slim" (a slimmed W, pruned, carved, a sparkle, folded, a belt, a wordmark)
lemongrass.html   the second round: lemongrass, ginger's partner in the pot, with states for errors like the ginger's
pantry.html       the third round: spices that aren't green stalks, so they can't be mistaken for Parsley's mark, then fruit, fish and meat
hakarl.html       the fourth round: hákarl, the Greenland shark, cured to keep, with moods from the dish

Needs nothing beyond Python itself: python wonder_slim.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))

NAV = ('<nav class="sheets"><a href="index.html">1 · Directions</a> <a href="typefaces.html">2 · Typefaces</a> '
       '<a href="roots.html">3 · Roots</a> <a href="errors.html">4 · Errors</a> '
       '<a href="wonder-slim.html">5 · wonder-slim</a> <a href="lemongrass.html">6 · Lemongrass</a> <a href="pantry.html">7 · Pantry</a> <a href="hakarl.html">8 · Hákarl</a></nav>')

INK, PAPER, MUTED = "#16200f", "#f7f6ee", "#55604a"
INDIGO, AMBER = "#3a3fd1", "#e8930c"
LEMON, LEAF, CHILI = "#c9d84a", "#4f7a35", "#b3261e"


def svg(body, view="0 0 100 100"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}" aria-hidden="true">{body}</svg>'


# ---------- Round 1: marks about the word ----------

W = "M14 24 L32 78 L50 38 L68 78 L86 24"


def slimmed(thin=4, ghost=0.16):
    return svg(f'<path d="{W}" fill="none" stroke="currentColor" stroke-opacity="{ghost}" stroke-width="20" />'
               f'<path d="{W}" fill="none" stroke="currentColor" stroke-width="{thin}" stroke-linejoin="round" stroke-linecap="round" />')


def slimmed_tiny():
    return svg(f'<path d="{W}" fill="none" stroke="currentColor" stroke-width="13" stroke-linejoin="round" stroke-linecap="round" />')


PRUNED_W = "M22 24 L34 80 L50 42 L66 80 L78 24"
GINGER_LEAF = "M0 0 C5.2 -3.2 3.8 -9.7 0 -13.0 C-3.8 -9.7 -5.2 -3.2 0 0Z"


def pruned(wood="#9a7349", leaf="#4f8a4f", detail=True):
    cut = 'fill="#efdcae" stroke="#c9ad74" stroke-width="0.8"'
    extra = (f'<path d="M24 87 H76" stroke="#c9ad74" stroke-width="2" stroke-linecap="round" />'
             f'<path d="M28 52 L21 46" stroke="{wood}" stroke-width="4.5" />'
             f'<ellipse cx="21" cy="46" rx="2.3" ry="1" transform="rotate(130.6 21 46)" {cut} />') if detail else ""
    return svg(extra
               + f'<path d="M50 42 L50 31" stroke="{wood}" stroke-width="7" />'
               f'<ellipse cx="50" cy="31" rx="3.6" ry="1.5" {cut} />'
               f'<path d="{PRUNED_W}" fill="none" stroke="{wood}" stroke-width="9" stroke-linejoin="round" />'
               f'<ellipse cx="22" cy="24" rx="4.6" ry="1.8" transform="rotate(-12.1 22 24)" {cut} />'
               f'<ellipse cx="78" cy="24" rx="4.6" ry="1.8" transform="rotate(12.1 78 24)" {cut} />'
               f'<path d="{GINGER_LEAF}" transform="translate(75 53) rotate(52) scale(0.95)" fill="{leaf}" />')


def pruned_tiny(wood="#9a7349"):
    return svg(f'<path d="{PRUNED_W}" fill="none" stroke="{wood}" stroke-width="16" stroke-linejoin="round" />')


BLOCK = "M12 20 Q12 14 18 14 H68 L73 19 L70 23 L80 27 L84 25 L88 31 V82 Q88 88 82 88 H18 Q12 88 12 82 Z"


def carved(chips=True):
    w = "M24 32 H33 L40 60 L46 40 H54 L60 60 L67 32 H76 L65 74 H56 L50 54 L44 74 H35 Z"
    c = '<path d="M80 11 L86 8 L84 16 Z M90 17 L95 16 L92 22 Z M76 5 L80 4 L78 8 Z" fill="currentColor" />' if chips else ""
    return svg(f'<path d="{BLOCK} {w}" fill="currentColor" fill-rule="evenodd" />' + c)


def carved_tiny():
    return svg('<path d="M12 20 Q12 14 18 14 H82 Q88 14 88 20 V82 Q88 88 82 88 H18 Q12 88 12 82 Z '
               'M20 28 H35 L40 52 L44 36 H56 L60 52 L65 28 H80 L67 78 H54 L50 62 L46 78 H33 Z" fill="currentColor" fill-rule="evenodd" />')


def sparkle(spark=AMBER):
    return svg('<path d="M50 4 C51.5 36 54 46 64 50 C54 54 51.5 64 50 96 C48.5 64 46 54 36 50 C46 46 48.5 36 50 4 Z" fill="currentColor" />'
               f'<path d="M74 12 C74.6 21 75.5 23 79 24 C75.5 25 74.6 27 74 36 C73.4 27 72.5 25 69 24 C72.5 23 73.4 21 74 12 Z" fill="{spark}" />')


def sparkle_tiny():
    return svg('<path d="M50 2 C53 32 58 44 74 50 C58 56 53 68 50 98 C47 68 42 56 26 50 C42 44 47 32 50 2 Z" fill="currentColor" />')


def folded(shade=0.5):
    def panel(points, opacity=1):
        return f'<polygon points="{points}" fill="currentColor" fill-opacity="{opacity}" />'
    return svg(panel("26,78 38,78 56,22 44,22", shade) + panel("62,78 74,78 92,22 80,22", shade)
               + panel("8,22 20,22 38,78 26,78") + panel("44,22 56,22 74,78 62,78"))


def belt(buckle=AMBER):
    holes = "".join(f" M{x - 1.8} 50 a1.8 1.8 0 1 0 3.6 0 a1.8 1.8 0 1 0 -3.6 0 Z" for x in (48, 58, 68))
    return svg(f'<path d="M8 44 Q8 42 10 42 H84 L93 50 L84 58 H10 Q8 58 8 56 Z{holes} M75 50 a3.4 2 0 1 0 6.8 0 a3.4 2 0 1 0 -6.8 0 Z" fill="currentColor" fill-rule="evenodd" />'
               f'<rect x="13" y="35" width="18" height="30" rx="4" fill="none" stroke="{buckle}" stroke-width="4" />'
               f'<path d="M15 50 H39" stroke="{buckle}" stroke-width="3.5" stroke-linecap="round" />')


def belt_tiny(buckle=AMBER):
    return svg(f'<path d="M4 36 H82 L97 50 L82 64 H4 Z" fill="currentColor" />'
               f'<rect x="12" y="28" width="22" height="44" rx="6" fill="none" stroke="{buckle}" stroke-width="10" />')


def wordmark(slim_color=INDIGO):
    return f'<span class="wm"><b>wonder</b><i style="color:{slim_color}">slim</i></span>'


# (name, the idea, big mark, small marks at 64/32/16, mark on dark)
IDEAS = [
    ("1 · Slimmed", "The same W, minus the weight: the old Wonder as a ghost, the slim one drawn through it.",
     slimmed(), (slimmed(6), slimmed(9), slimmed_tiny()), slimmed(7, 0.2)),
    ("2 · Pruned", "Cut back, and growing better for it. A W of branches with fresh cuts, and one new leaf in engifer's green.",
     pruned(), (pruned(detail=False), pruned_tiny(), pruned_tiny()), pruned("#c49a68", "#6fae6a", False)),
    ("3 · Carved", "Made by taking away: a block with the W cut out of it, chips flying off.",
     carved(), (carved(), carved(False), carved_tiny()), carved()),
    ("4 · Slim sparkle", "Still a wonder, just narrower. Works best of all as a favicon.",
     sparkle(), (sparkle(), sparkle_tiny(), sparkle_tiny()), sparkle("#ffb320")),
    ("5 · Folded", "Everything it needs, packed small: the W as a folded strip.",
     folded(), (folded(), folded(), folded(0.55)), folded(0.45)),
    ("6 · Belt", "Three notches tighter. The silly one.",
     belt(), (belt(), belt_tiny(), belt_tiny()), belt("#ffb320")),
]


# ---------- Round 2: lemongrass ----------

# The stalk is drawn upright, its cut end at the origin, then leaned into the square like the ginger
LEAN = "translate(16 58) rotate(28) scale(0.68)"
LEAF_UP = '<path d="M-3.5 -46 C-3 -60 -1.5 -72 0.5 -84 C1.5 -72 2.5 -60 3.5 -46 Z" fill="{c}" />'
LEAF_ARCH = '<path d="M-0.5 -46 C3.5 -58 10 -66 18 -70 C11 -64 6.5 -56 3.8 -46 Z" fill="{c}" />'
LEAF_LEFT = '<path d="M-3.8 -44 C-6.5 -51 -8.5 -56 -11 -62 L-8.8 -63 C-6.6 -57.5 -4.6 -53 -1.4 -46 Z" fill="{c}" />'
BULB = '<path d="M-5 0 C-6.6 -4 -6.6 -10 -5 -16 L5 -16 C6.6 -10 6.6 -4 5 0 Z" fill="{c}" stroke="{s}" stroke-width="0.6" />'
TINGE = '<path d="M-6 -3 C-6.3 -5 -6.3 -7 -6 -9 L6 -9 C6.3 -7 6.3 -5 6 -3 Z" fill="#c98fa6" fill-opacity="0.45" />'
CUT_END = '<ellipse cx="0" cy="0" rx="5" ry="1.5" fill="{c}" />'
PEEL = ('<path d="M-5 -14 C-6 -22 -7.6 -28 -11 -33 C-12.2 -34.2 -11.8 -31.5 -10.8 -30.2 C-8.4 -26 -6.6 -21 -4.7 -18.5 Z" '
        'fill="{c}" stroke="{s}" stroke-width="0.5" />')
SHEATHS = '<path d="M-2 -16 L-1.6 -46 M2.2 -16 L1.8 -46" fill="none" stroke="{c}" stroke-width="0.6" />'
STALK = '<path d="M-5 -16 L-4 -46 L4 -46 L5 -16 Z" fill="{c}" stroke="{s}" stroke-width="0.6" stroke-linejoin="round" />'

LEAVES = LEAF_UP.format(c="#8fb05e") + LEAF_ARCH.format(c="#6f9647") + LEAF_LEFT.format(c="#9bb86a")
BASE = BULB.format(c="#efe7c8", s="#c9bb84") + TINGE + CUT_END.format(c="#e3d4a2")
FRESH_PEEL = PEEL.format(c="#e6dfae", s="#c2b574")


def lean(body):
    return svg(f'<g transform="{LEAN}">{body}</g>', "0 0 64 64")


def fresh():
    return lean(LEAVES + STALK.format(c="#cfd68f", s="#a9b866") + SHEATHS.format(c="#aebb68") + BASE
                + '<ellipse cx="0" cy="0" rx="2.8" ry="0.8" fill="none" stroke="#c4ad70" stroke-width="0.5" />' + FRESH_PEEL)


def peeled():
    """Success: the tough outer layers are off and lie beside it, the core paler and slimmer"""
    core = ('<path d="M-4.4 -16 L-3.6 -46 L3.6 -46 L4.4 -16 Z" fill="#dfe3a6" stroke="#b3c06e" stroke-width="0.6" stroke-linejoin="round" />'
            '<path d="M-1.6 -16 L-1.3 -46 M1.8 -16 L1.5 -46" fill="none" stroke="#c3cc84" stroke-width="0.5" />'
            '<path d="M-4.6 0 C-6 -4 -6 -10 -4.4 -16 L4.4 -16 C6 -10 6 -4 4.6 0 Z" fill="#f5f0d8" stroke="#cfc390" stroke-width="0.6" />'
            '<path d="M-5.6 -3 C-5.9 -5 -5.9 -7 -5.6 -9 L5.6 -9 C5.9 -7 5.9 -5 5.6 -3 Z" fill="#c98fa6" fill-opacity="0.4" />'
            '<ellipse cx="0" cy="0" rx="4.6" ry="1.4" fill="#e9dcae" />')
    strips = ('<path d="M33 59 C39 56.5 47 57.5 54 54.5 C51 58.5 42 60.5 33 60.5 Z" fill="#e6dfae" stroke="#c2b574" stroke-width="0.5" />'
              '<path d="M39 62.5 C45 61 50.5 61.5 57 59 C53.5 62.5 46 63.5 39 63.5 Z" fill="#dcd49c" stroke="#c2b574" stroke-width="0.5" />')
    return svg(f'<g transform="{LEAN}">{LEAVES}{core}</g>{strips}', "0 0 64 64")


def bruised():
    """A warning: knocked about, the aroma escaping"""
    marks = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#8a6a32" fill-opacity="{o}" />'
                    for x, y, rx, ry, o in ((-1, -25, 1.6, 3.2, 0.45), (2, -37, 1.2, 2.5, 0.4), (-2.4, -41, 0.8, 1.6, 0.35)))
    aroma = "".join(f'<path d="{d}" fill="none" stroke="{AMBER}" stroke-width="1.6" stroke-linecap="round" />'
                    for d in ("M42 47 q2.5 -2.5 0 -5 q-2.5 -2.5 0 -5 q2.5 -2.5 0 -5", "M49 51 q2.5 -2.5 0 -5 q-2.5 -2.5 0 -5"))
    body = LEAVES + STALK.format(c="#cfd68f", s="#a9b866") + SHEATHS.format(c="#aebb68") + marks + BASE + FRESH_PEEL
    return svg(f'<g transform="{LEAN}">{body}</g>{aroma}', "0 0 64 64")


# The break runs across the stalk a little above the middle, jagged; the top folds over, held by its fibres
JAG_LOW = "L-3 -29.8 L-1.5 -31.4 L0 -29.9 L1.5 -31.3 L3 -29.8 L4.5 -31"
JAG_HIGH = "L-3 -32.3 L-1.5 -30.7 L0 -32.1 L1.5 -30.8 L3 -32.3 L4.5 -31"
BREAK_FACE = 'fill="none" stroke="#f4f0cf" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round"'


def snapped():
    """An error: folded over at a jagged break"""
    top = (LEAVES
           + f'<path d="M-4.5 -31 {JAG_HIGH} L4 -46 L-4 -46 Z" fill="#cfd68f" stroke="#a9b866" stroke-width="0.6" stroke-linejoin="round" />'
           '<path d="M-1.8 -31.8 L-1.6 -46 M2 -31.8 L1.8 -46" fill="none" stroke="#aebb68" stroke-width="0.6" />'
           f'<path d="M-4.5 -31 {JAG_HIGH}" {BREAK_FACE} />')
    bottom = (f'<path d="M-5 -16 L-4.5 -31 {JAG_LOW} L5 -16 Z" fill="#cfd68f" stroke="#a9b866" stroke-width="0.6" stroke-linejoin="round" />'
              '<path d="M-2 -16 L-1.8 -30.4 M2.2 -16 L2 -30.4" fill="none" stroke="#aebb68" stroke-width="0.6" />'
              f'<path d="M-4.5 -31 {JAG_LOW}" {BREAK_FACE} />'
              '<path d="M3 -30 l0.4 -3.6 M1.5 -31.2 l-0.2 -3 M4.3 -30.8 l0.9 -2.8 M0 -30 l-0.6 -2.2" fill="none" stroke="#d6cc8e" stroke-width="0.5" stroke-linecap="round" />')
    return lean(f'<g transform="rotate(-65 -4.5 -31)">{top}</g>' + bottom + BASE + FRESH_PEEL)


def dried():
    """Expired: straw-coloured, the leaves drooping"""
    leaves = ('<path d="M-3.5 -46 C-3 -58 -2 -66 0 -70 C3 -72.5 6.5 -71.5 8.5 -68 C5.5 -69.5 3.2 -68.5 2.2 -64 C2.6 -58 3 -52 3.5 -46 Z" fill="#c9a865" />'
              '<path d="M-0.5 -46 C4 -54 9 -55.5 13 -49 C9.5 -51.5 6.2 -50.5 3.8 -44 Z" fill="#b8934f" />'
              + LEAF_LEFT.format(c="#d4b878"))
    return lean(leaves + STALK.format(c="#dcc890", s="#b9a468")
                + '<path d="M-2 -16 L-1.6 -46 M2.2 -16 L1.8 -46 M0 -20 L0.2 -42" fill="none" stroke="#c2ad72" stroke-width="0.5" />'
                + BULB.format(c="#ebdfb8", s="#c9b98a") + CUT_END.format(c="#dccb98") + PEEL.format(c="#d4be86", s="#b9a468"))


def rings():
    """The cut end, for sizes where the stalk is too thin to read"""
    layers = [(32, 32, 29, "#6f9647", 0), (32.4, 31.8, 24.5, "#a9c06c", 0.35), (32.8, 31.5, 19.5, "#cfd68f", 0.3),
              (33, 31.4, 14.5, "#e2e2a6", 0.25), (33.2, 31.3, 9.5, "#ece8bf", 0.22), (33.3, 31.2, 5, "#f5f1d9", 0.2)]
    body = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"' + (f' stroke="#5f8540" stroke-opacity="{o}" stroke-width="0.6"' if o else "") + " />"
                   for x, y, r, c, o in layers)
    return svg(body + '<circle cx="33.3" cy="31.2" r="1.8" fill="#e5d8a4" />', "0 0 64 64")


# engifer's ginger (variant 5), for the family picture
GINGER = svg(
    '<g fill="#e5bd66"><path d="M9.8 39.0 L7.1 39.5 L4.7 41.1 L3.1 43.3 L2.5 46.0 L2.8 48.7 L4.1 51.2 L6.2 53.0 L8.9 53.9 L11.6 53.8 L31.2 49.3 L32.8 48.6 L34.2 47.5 L35.1 45.9 L35.5 44.2 L35.2 42.4 L34.4 40.8 L33.2 39.5 L31.6 38.7 L29.8 38.5Z" />'
    '<path d="M20.7 28.3 L20.0 26.2 L18.6 24.5 L16.7 23.4 L14.5 23.2 L12.3 23.8 L10.6 25.1 L9.5 27.1 L9.2 29.3 L9.7 31.4 L15.8 44.4 L16.4 45.3 L17.3 46.0 L18.3 46.4 L19.4 46.4 L20.4 46.1 L21.3 45.5 L22.0 44.7 L22.4 43.6 L22.4 42.5Z" />'
    '<circle cx="24.5" cy="47.5" r="2.6" /><circle cx="12.5" cy="34" r="2.2" /><circle cx="6" cy="44" r="2.4" /></g>'
    '<g fill="none" stroke="#b98a3e" stroke-width="1.4" stroke-linecap="round"><path d="M21.4 48.9 Q19.6 45.2 20.5 41.3" /><path d="M14.3 36.0 Q16.5 34.4 19.2 34.6" /></g>'
    '<ellipse cx="10.0" cy="46.5" rx="3.1" ry="6.9" transform="rotate(172.9 10.0 46.5)" fill="#f3e6a4" stroke="#d9c56e" stroke-width="1" />'
    '<g fill="#e5bd66"><path d="M49.7 47.4 L52.1 46.7 L54.2 45.1 L55.5 43.0 L56.0 40.5 L55.5 38.0 L54.2 35.8 L52.1 34.2 L49.7 33.5 L47.2 33.7 L28.5 38.6 L26.9 39.4 L25.6 40.6 L24.7 42.2 L24.5 44.0 L24.8 45.8 L25.7 47.4 L27.0 48.6 L28.7 49.3 L30.5 49.4Z" />'
    '<path d="M46.1 27.7 L46.7 25.3 L46.4 22.9 L45.2 20.8 L43.3 19.3 L41.0 18.7 L38.6 18.9 L36.4 20.1 L34.9 22.0 L34.2 24.3 L32.5 40.6 L32.5 41.7 L32.9 42.7 L33.6 43.5 L34.5 44.1 L35.5 44.4 L36.6 44.4 L37.6 44.0 L38.5 43.4 L39.1 42.5Z" />'
    '<path d="M49.5 53.2 L50.4 54.7 L51.8 55.8 L53.6 56.2 L55.4 56.0 L56.9 55.2 L58.1 53.8 L58.7 52.2 L58.6 50.4 L57.9 48.7 L51.8 40.0 L51.1 39.2 L50.1 38.6 L49.0 38.5 L47.8 38.6 L46.8 39.2 L46.1 40.0 L45.6 41.0 L45.5 42.1 L45.7 43.2Z" />'
    '<circle cx="43.5" cy="31.5" r="2.3" /></g>'
    '<g fill="none" stroke="#b98a3e" stroke-width="1.4" stroke-linecap="round"><path d="M38.8 38.7 Q40.7 42.0 40.1 45.7" /><path d="M35.6 32.2 Q38.5 32.0 40.9 33.7" /></g>'
    '<path d="M40.5 21 C40 16.5 41.5 13 44 10.5" fill="none" stroke="#4f8a4f" stroke-width="3.4" stroke-linecap="round" />'
    f'<path d="{GINGER_LEAF}" fill="#4f8a4f" transform="translate(43.5 11) rotate(48)" />', "2 2 60 60")

STATES = [
    ("Fresh", "The mark. One outer layer already lifting off.", fresh(), ""),
    ("Peeled", "Success, all clean. The tough layers lie beside it.", peeled(), ""),
    ("Bruised", "A warning. Still works, but something got knocked.", bruised(), "warn"),
    ("Snapped", "An error. Folded over, held by its fibres.", snapped(), "err"),
    ("Dried out", "Expired: the session timed out, the page is gone.", dried(), "dry"),
]


# ---------- The pages ----------

CSS = """
@font-face { font-family: Inter; font-weight: 400 700; src: url("../../webserver-resources/fonts/inter/inter-400-normal-latin.woff2"); }
@font-face { font-family: "DM Sans"; font-weight: 100 1000; src: url("fonts/DMSans.ttf"); }
body { margin: 0; padding: 2rem 1rem 4rem; background: %(paper)s; color: %(ink)s; font: 15px/1.5 Inter, system-ui, sans-serif; }
main { max-width: 1100px; margin: 0 auto; }
h1 { font-size: 1.5rem; margin: 0 0 .25rem; } h2 { font-size: 1.1rem; margin: 2.5rem 0 .25rem; } h3 { font-size: .95rem; margin: 0; }
.intro, .note { color: %(muted)s; max-width: 70ch; margin: 0 0 1.25rem; } .intro a { color: #0b7a5c; }
.sheets { display: flex; flex-wrap: wrap; gap: .25rem 1.25rem; margin: 0 0 1.25rem; font-size: .9rem; } .sheets a { color: #0b7a5c; }
svg { display: block; width: 100%%; height: 100%%; }
code { font-family: "JetBrains Mono", ui-monospace, Menlo, monospace; }

.wm { font-family: "DM Sans", sans-serif; line-height: 1; white-space: nowrap; letter-spacing: -.01em; }
.wm b { font-weight: 900; } .wm i { font-style: normal; font-weight: 200; }

.ideas { display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 1rem; }
.idea { background: #fff; border: 1px solid #e3e1d2; border-radius: 10px; padding: 1.25rem; color: %(indigo)s; }
.idea h3, .idea p { color: %(ink)s; } .idea p { color: %(muted)s; font-size: .85rem; margin: .25rem 0 1rem; }
.idea .big { width: 180px; height: 180px; margin: 0 auto 1rem; }
.sizes { display: flex; align-items: end; gap: 1rem; margin-bottom: 1rem; }
.tile { display: flex; align-items: center; gap: .75rem; padding: .8rem 1rem; border-radius: 8px; background: %(ink)s; color: %(paper)s; }
.tile .m { width: 40px; height: 40px; flex: none; } .tile .wm { font-size: 26px; }
.wordmarks { display: grid; gap: 1.5rem; background: #fff; border: 1px solid #e3e1d2; border-radius: 10px; padding: 1.5rem 1.75rem; }
.wordmarks .wm { font-size: clamp(40px, 9vw, 88px); display: block; }
.ramp b { font-weight: 900; }

.mark { display: grid; grid-template-columns: minmax(0, 320px) 1fr; gap: 2rem; align-items: center; background: #fff; border: 1px solid #e3e1d2; border-radius: 10px; padding: 1.5rem; }
.mark .side { display: grid; gap: 1rem; }
.lockup { display: flex; align-items: center; gap: .75rem; padding: .9rem 1.1rem; border-radius: 10px; border: 1px solid #e3e1d2; }
.lockup .m { width: 60px; height: 60px; flex: none; } .lockup .wm { font-size: 34px; }
.lockup.dark { background: %(ink)s; color: %(paper)s; border-color: %(ink)s; }
.label { font-size: .75rem; text-transform: uppercase; letter-spacing: .06em; color: %(muted)s; margin: 0 0 .4rem; }
@media (max-width: 44rem) { .mark { grid-template-columns: 1fr; } }

.states { display: grid; grid-template-columns: repeat(auto-fill, minmax(190px, 1fr)); gap: 1rem; }
.state { background: #fff; border: 1px solid #e3e1d2; border-radius: 10px; padding: 1.25rem; text-align: center; }
.state.warn { background: #fff8e8; border-color: #f0d9a0; } .state.err { background: #fdecea; border-color: #efb7ae; } .state.dry { background: #f3efe2; border-color: #ddd3b5; }
.state .big { width: 150px; height: 150px; margin: 0 auto .75rem; }
.state p { color: %(muted)s; font-size: .85rem; margin: .25rem 0 0; }

.demo { background: #fff; border: 1px solid #e3e1d2; border-radius: 10px; padding: 1.5rem 1.75rem; margin-bottom: 1rem; }
.fake { font: 17px/1.5 Georgia, serif; color: #3a4232; } .fake h3 { font: 800 1.4rem/1.2 "DM Sans", sans-serif; color: %(ink)s; margin: 0 0 .4rem; }

/* The inline message, loud like ng's: it must not pass for part of the page */
.slimerr { all: initial; position: relative; display: inline-flex; align-items: stretch; max-width: 34rem; margin: 22px 18px 6px 4px; vertical-align: middle;
	box-sizing: border-box; border-radius: 6px; background: %(chili)s; border: 2px solid %(ink)s; box-shadow: 4px 4px 0 %(ink)s;
	font: 400 13px/1.45 -apple-system, "Segoe UI", Helvetica, Arial, sans-serif; color: #fff; text-align: left; }
.slimerr .stripe { flex: none; width: 10px; border-radius: 4px 0 0 4px; background: repeating-linear-gradient(-45deg, %(lemon)s 0 6px, %(ink)s 6px 12px); }
.slimerr .m { position: absolute; top: -30px; right: -18px; width: 48px; height: 48px; transform: rotate(8deg); filter: drop-shadow(2px 2px 0 %(ink)s); }
.slimerr .text { padding: 7px 36px 8px 12px; } .slimerr b { font-weight: 700; }
.slimerr code { font: 700 12px/1.45 ui-monospace, Menlo, monospace; color: #f6e27a; } .slimerr .msg { display: block; }

.chips { display: flex; flex-wrap: wrap; gap: .75rem; align-items: center; }
.chip { display: inline-flex; align-items: center; gap: .5rem; padding: .3rem .9rem .3rem .4rem; border-radius: 999px; font-size: .9rem; }
.chip .m { width: 28px; height: 28px; } .chip.warn { background: #fff3d6; border: 1px solid #e8b44a; } .chip.ok { background: #eef3dc; border: 1px solid #b7c97a; }
.bar { display: inline-flex; align-items: center; gap: .6rem; padding: .5rem .9rem; border-radius: 8px; background: %(ink)s; color: %(paper)s; font-size: .9rem; }
.bar .m { width: 26px; height: 26px; } .bar a { color: %(lemon)s; }

.expired { display: grid; grid-template-columns: 150px 1fr; gap: 2rem; align-items: center; }
.expired .big { width: 150px; height: 150px; }
.expired h3 { font: 800 1.5rem/1.2 "DM Sans", sans-serif; margin: 0 0 .4rem; } .expired p { color: %(muted)s; margin: 0 0 1rem; max-width: 46ch; }
.expired a { display: inline-block; background: %(ink)s; color: %(paper)s; font-weight: 600; text-decoration: none; padding: .55rem 1.1rem; border-radius: 6px; }
@media (max-width: 40rem) { .expired { grid-template-columns: 1fr; } }

.darkstate { background: %(ink)s; border-color: %(ink)s; } .darkstate h3 { color: #c9cfb8; }
.chip.err { background: #fdecea; border: 1px solid #efb7ae; } .chip code { font-size: .8rem; }
.welcome { display: grid; grid-template-columns: 220px 1fr; gap: 2rem; align-items: center; background: linear-gradient(180deg, #eaf5f9, #fff); }
.welcome .big { width: 220px; height: 220px; } .welcome h3 { font: 800 1.9rem/1.15 "DM Sans", sans-serif; margin: 0 0 .5rem; }
.welcome p { color: %(muted)s; margin: 0 0 1rem; max-width: 48ch; }
.welcome a { display: inline-block; background: #2f6f8a; color: #fff; font-weight: 600; text-decoration: none; padding: .6rem 1.2rem; border-radius: 6px; }
.pages { display: grid; grid-template-columns: repeat(auto-fit, minmax(440px, 1fr)); gap: 0 1rem; } .pages .expired { grid-template-columns: 120px 1fr; gap: 1.25rem; } .pages .expired .big { width: 120px; height: 120px; }
.pages .expired h3 { font-size: 1.2rem; }
@media (max-width: 40rem) { .welcome { grid-template-columns: 1fr; } .pages { grid-template-columns: 1fr; } }
.circling { transform-origin: 32px 32px; animation: circling 4s linear infinite reverse; }
@keyframes circling { to { transform: rotate(360deg); } }
@media (prefers-reduced-motion: reduce) { .circling { animation: none; } }
.family { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 1rem; }
.family > div { display: flex; justify-content: center; align-items: end; gap: 2.5rem; padding: 1.75rem 1rem; border-radius: 10px; background: #fff; border: 1px solid #e3e1d2; }
.family .dark { background: %(ink)s; border-color: %(ink)s; color: #c9cfb8; }
.family figure { margin: 0; display: grid; justify-items: center; gap: .6rem; } .family .m { width: 130px; height: 130px; }
.family .wm { font-size: 28px; } .family figcaption { font-size: .85rem; }
.family .engifer { font: 800 28px/1 "DM Sans", sans-serif; color: %(ink)s; } .family .engifer span { color: #c41e4a; }
""" % dict(paper=PAPER, ink=INK, muted=MUTED, indigo=INDIGO, chili=CHILI, lemon=LEMON)


def page(title, body):
    return (f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{title}</title><style>{CSS}</style></head><body><main>\n{body}\n</main></body></html>\n')


def sized(mark, px):
    return f'<div style="width:{px}px;height:{px}px">{mark}</div>'


def idea(name, text, big, small, dark):
    return (f'<div class="idea"><h3>{name}</h3><p>{text}</p><div class="big">{big}</div>'
            f'<div class="sizes">{"".join(sized(m, px) for m, px in zip(small, (64, 32, 16)))}</div>'
            f'<div class="tile"><div class="m">{dark}</div>{wordmark("#f7f6ee")}</div></div>')


RAMP = "".join(f'<span style="font-weight:{w}{";color:" + INDIGO if i > 5 else ""}">{c}</span>'
               for i, (c, w) in enumerate(zip("wonderslim", (900, 800, 700, 600, 500, 400, 300, 250, 200, 200))))

ROUND_1 = f"""<h1>wonder-slim, first ideas</h1>
{NAV}
<p class="intro">wonder-slim has no logo. Its README says it improves Project Wonder "not by adding stuff but by <em>removing</em> stuff", so this first round is about the word: slim, cut back, carved, folded, tightened. Each at 180, 64, 32 and 16 pixels, and on dark with the wordmark. The verdict: nice, but generic, without the character the ginger gives engifer. That led to <a href="lemongrass.html">lemongrass</a>.</p>

<h2>Marks</h2>
<div class="ideas">{"".join(idea(*i) for i in IDEAS)}</div>

<h2>7 · Wordmark</h2>
<p class="note">Let the type lose the weight: heavy "wonder", hairline "slim". Or slimming as you read. Any of the marks can sit beside either.</p>
<div class="wordmarks"><div><p class="label">Heavy and hairline</p>{wordmark()}</div>
<div><p class="label">Slimming as you read</p><span class="wm">{RAMP}</span></div></div>
"""

LOCKUP_LIGHT = f'<div class="lockup"><div class="m">{fresh()}</div>{wordmark(LEAF)}</div>'
LOCKUP_DARK = f'<div class="lockup dark"><div class="m">{fresh()}</div>{wordmark(LEMON)}</div>'

ROUND_2 = f"""<h1>wonder-slim, lemongrass</h1>
{NAV}
<p class="intro">Lemongrass is ginger's partner in the pot, in Thai and Vietnamese cooking, curry pastes and tea, the way wonder-slim and engifer go together. And preparing it is slim's story: strip the tough outer layers and cut off the dry top to get to the tender core. Like the ginger, a stalk can be in trouble in ways that fit kinds of problems. A concept only.</p>

<h2>The stalk</h2>
<p class="note">Leaning like the ginger: a pale bulb with a purple band, layered sheaths, three leaves, one outer layer peeling away. At 16 pixels the stalk is a thin line, so the cut end, its rings, takes over at favicon sizes.</p>
<div class="mark"><div>{fresh()}</div><div class="side">{LOCKUP_DARK}{LOCKUP_LIGHT}
<div><p class="label">The stalk, shrinking</p><div class="sizes">{"".join(sized(fresh(), px) for px in (64, 32, 16))}</div></div>
<div><p class="label">Cut end, for favicons</p><div class="sizes">{"".join(sized(rings(), px) for px in (64, 32, 16))}</div></div></div></div>

<h2>Everything that can happen to a stalk</h2>
<div class="states">{"".join(f'<div class="state {cls}"><div class="big">{s}</div><h3>{n}</h3><p>{a}</p></div>' for n, a, s, cls in STATES)}</div>

<h2>In use</h2>
<p class="note">Mockups: the messages are made up. The inline error is as loud as ng's, so it can't pass for part of the page, in chili red, the third thing in the pot.</p>
<div class="demo"><div class="fake"><h3>Members</h3>Signed in as
<span class="slimerr"><span class="stripe"></span><span class="m">{snapped()}</span><span class="text"><b>Unknown key</b> <code>&lt;wo:WOString&gt;</code><span class="msg">Couldn't resolve 'nmae' on Person. Did you mean 'name'?</span></span></span>
and last seen on Tuesday.</div></div>
<div class="demo"><div class="chips">
<span class="chip warn"><span class="m">{bruised()}</span><span><b>Slow page:</b> Main took 2.4 s to render</span></span>
<span class="chip ok"><span class="m">{peeled()}</span><span><b>All clean:</b> no problems on this page</span></span>
<span class="bar"><span class="m">{snapped()}</span><span>3 problems on this page, <a href="#">show them</a></span></span></div></div>
<div class="demo"><div class="expired"><div class="big">{dried()}</div><div>
<h3>This page has dried out</h3><p>You were away for a while, and the page you were on has expired.</p><a href="#">Start again</a></div></div></div>

<h2>With the ginger</h2>
<p class="note">Two things that go in the same pot.</p>
<div class="family"><div><figure><div class="m">{GINGER}</div><figcaption class="engifer">e<span>ng</span>ifer</figcaption></figure>
<figure><div class="m">{fresh()}</div><figcaption>{wordmark(LEAF)}</figcaption></figure></div>
<div class="dark"><figure><div class="m">{snapped()}</div><figcaption>wonder-slim, broken</figcaption></figure>
<figure><div class="m">{dried()}</div><figcaption>wonder-slim, expired</figcaption></figure></div></div>
"""

# ---------- Round 3: the pantry ----------

# Lemongrass is a thin green stalk, like Parsley's mark, and Wonder is no partner of ginger's: it's a WebObjects project, a distant cousin.
# So: ingredients that aren't green and aren't stalks. Each on a 64 unit grid, whole and broken


def anise(broken=False, detail=True):
    """Star anise: eight pods round a hub, each split open on a glossy seed. Broken: one pod snapped off, its seed fallen out"""
    out = ""
    for i in range(8):
        if broken and i == 3:
            continue
        seed = ('<path d="M32 25 C30 21 30 15 32 11 C34 15 34 21 32 25 Z" fill="#5c2c12" /><ellipse cx="32" cy="17.5" rx="1.7" ry="3" fill="#d9a066" />'
                if detail else "")
        out += (f'<g transform="rotate({i * 45} 32 32)"><path d="M32 30 C26.6 24 26 13 32 4.5 C38 13 37.4 24 32 30 Z" fill="#9a5428" stroke="#4a2410" '
                f'stroke-width="1.2" stroke-linejoin="round" />{seed}</g>')
    out += '<circle cx="32" cy="32" r="3.6" fill="#6b3518" stroke="#4a2410" stroke-width="1.2" />'
    if broken:
        out += ('<g transform="translate(13 15) rotate(160 32 32)"><path d="M32 30 C26.6 24 26 13 32 4.5 C38 13 37.4 24 32 30 Z" fill="#9a5428" stroke="#4a2410" stroke-width="1.2" stroke-linejoin="round" />'
                '<path d="M32 25 C30 21 30 15 32 11 C34 15 34 21 32 25 Z" fill="#5c2c12" /></g>'
                '<ellipse cx="38" cy="60" rx="3" ry="1.8" fill="#d9a066" stroke="#4a2410" stroke-width="1" />'
                f'<path d="M48 46 l3 -3 M50.5 50 l4 -1" stroke="{CHILI}" stroke-width="1.6" stroke-linecap="round" />')
    return svg(out, "0 0 64 64")


QUILL = '<rect x="-25" y="-5" width="44" height="10" rx="1.5" fill="#a8582c" stroke="#4f2511" stroke-width="1.2" />'
QUILL_LINES = '<path d="M-21 -2 H12 M-17 2 H15" stroke="#7f3d1b" stroke-width=".8" stroke-linecap="round" />'
QUILL_END = ('<ellipse cx="19" cy="0" rx="3.4" ry="5" fill="#d38c55" stroke="#4f2511" stroke-width="1.2" />'
             '<path d="M19 .2 C19 -1.3 20.4 -1.3 20.4 .2 C20.4 2.4 17.6 2.4 17.6 .2 C17.6 -3 21.7 -3.2 21.8 -.4" fill="none" stroke="#6e3418" stroke-width=".9" stroke-linecap="round" />')
SNAP = "L0 -6 L-2.4 -3 L.6 -.6 L-2 2 L.4 4.4 L-1.4 6"


def cinnamon(broken=False, detail=True):
    """Two cinnamon quills, the bark rolled into slim sticks, tied with an indigo string. Broken: one snapped in two"""
    lines = QUILL_LINES if detail else ""
    top = f'<g transform="translate(0 -5.8)">{QUILL}{lines}{QUILL_END}</g>'
    if broken:
        bottom = (f'<clipPath id="cin-l"><path d="M-30 -9 H-1 {SNAP} V9 H-30 Z" /></clipPath><clipPath id="cin-r"><path d="M30 -9 H-1 {SNAP} V9 H30 Z" /></clipPath>'
                  f'<g transform="translate(0 5.8)"><g clip-path="url(#cin-l)">{QUILL}{lines}</g><path d="M-1 -5 {SNAP[ SNAP.index( "L-2.4" ): ]}" fill="none" stroke="#4f2511" stroke-width="1.2" stroke-linejoin="round" />'
                  f'<g transform="translate(5 5) rotate(22)"><g clip-path="url(#cin-r)">{QUILL}{lines}</g>{QUILL_END}</g></g>'
                  f'<path d="M3 -1 l2 -3 M7 1 l3.5 -1.5" stroke="{CHILI}" stroke-width="1.6" stroke-linecap="round" />')
    else:
        bottom = f'<g transform="translate(0 5.8)">{QUILL}{lines}{QUILL_END}</g>'
    string = (f'<rect x="-9" y="-12.6" width="3.6" height="25.2" rx="1" fill="{INDIGO}" stroke="#1f2380" stroke-width=".8" />'
              f'<path d="M-7.2 12 C-8 15.5 -11 17 -13 16.4 M-7.2 12 C-5.5 15.5 -4.5 18 -6 20" fill="none" stroke="{INDIGO}" stroke-width="1.4" stroke-linecap="round" />')
    if broken:
        string = f'<rect x="-9" y="-12.6" width="3.6" height="13" rx="1" fill="{INDIGO}" stroke="#1f2380" stroke-width=".8" />'
    return svg(f'<g transform="translate(31 33) rotate(-32)">{top}{bottom}{string}</g>', "0 0 64 64")


PETAL_BACK = '<path d="M32 50 C27 42 27 30 32 21 C37 30 37 42 32 50 Z" fill="#6c4fa8" stroke="#3e2770" stroke-width="1.2" stroke-linejoin="round" />'
PETALS_FRONT = ('<path d="M32 51 C22 49 17.5 37 20.5 26 C26 28 30.5 37 32 51 Z" fill="#8f6dcc" stroke="#3e2770" stroke-width="1.2" stroke-linejoin="round" />'
                '<path d="M32 51 C42 49 46.5 37 43.5 26 C38 28 33.5 37 32 51 Z" fill="#8f6dcc" stroke="#3e2770" stroke-width="1.2" stroke-linejoin="round" />')
VEINS = '<path d="M23 31 C25 37 28 43 31 48 M41 31 C39 37 36 43 33 48" fill="none" stroke="#6c4fa8" stroke-width=".8" stroke-linecap="round" />'
THREADS = "".join(f'<path d="{d}" fill="none" stroke="#d1361f" stroke-width="2" stroke-linecap="round" /><circle cx="{x}" cy="{y}" r="1.9" fill="#e8601f" />'
                  for d, x, y in (("M32 42 C30 32 27 24 23.5 15", 23.5, 15), ("M32 42 C32 32 32 22 32 11", 32, 11), ("M32 42 C34 32 37 24 40.5 15", 40.5, 15)))


def saffron(broken=False, detail=True):
    """A crocus with its three red threads of saffron, slim as can be. Broken: wilted, the threads fallen"""
    stem = '<path d="M32 50 V62" stroke="#ddd3b0" stroke-width="2.6" stroke-linecap="round" />'
    head = PETAL_BACK + THREADS + PETALS_FRONT + (VEINS if detail else "")
    if broken:
        fallen = ('<path d="M38 61.5 C41 60.5 44 61 46.5 59.5 M44 62.5 C47 62 50 62.5 53 61.5" fill="none" stroke="#d1361f" stroke-width="2" stroke-linecap="round" />'
                  f'<path d="M14 12 l3 3 M20 8 l1 4" stroke="{CHILI}" stroke-width="1.6" stroke-linecap="round" />')
        head = PETAL_BACK + PETALS_FRONT + (VEINS if detail else "")
        return svg(stem.replace("V62", "V62") + f'<g transform="rotate(64 32 50)" opacity=".85">{head}</g>' + fallen, "0 0 64 64")
    return svg(stem + head, "0 0 64 64")


GARLIC_BULB = "M32 14 C30 19 27 21.5 21 24.5 C12 29.5 11 44 18 51 C23 56 41 56 46 51 C53 44 52 29.5 43 24.5 C37 21.5 34 19 32 14 Z"


def garlic(broken=False, detail=True):
    """A bulb of garlic, its cloves the separate pieces Wonder is made of. Broken: split open, a clove rolled away"""
    neck = '<path d="M30 17 L29.2 5.4 Q31.5 3.6 33.8 5.4 L33 17 Z" fill="#ece3cc" stroke="#8f8268" stroke-width="1.2" stroke-linejoin="round" />'
    roots = '<path d="M27 54 l-2.2 4.2 M30 55 l-.6 4.6 M33.4 55 l.6 4.6 M36.6 54 l2 4.2" stroke="#a8987a" stroke-width="1.1" stroke-linecap="round" />'
    bulb = f'<path d="{GARLIC_BULB}" fill="#f6f1e4" stroke="#8f8268" stroke-width="1.3" stroke-linejoin="round" />'
    lines = ('<path d="M32 20 C26 28 25 42 28 54 M32 20 C38 28 39 42 36 54 M26 24.5 C18.5 32 18.5 44 22.5 52.5 M38 24.5 C45.5 32 45.5 44 41.5 52.5" fill="none" stroke="#cdbf9f" stroke-width=".9" />'
             '<path d="M20 42 C21 47 23 50 25.5 52 M44 42 C43 47 41 50 38.5 52 M29.5 40 C29.8 45 30.5 49 31 53" fill="none" stroke="#b07aa6" stroke-width="1.4" stroke-linecap="round" stroke-opacity=".75" />'
             if detail else "")
    out = neck + roots + bulb + lines
    if broken:
        out += ('<path d="M34 16 L37 24 L34.5 30 L38.5 37 L35.5 44 L38 53" fill="none" stroke="#5c4f38" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" />'
                '<g transform="translate(53 60) rotate(-70)"><path d="M0 0 C-5 -3 -5 -13 1.5 -17 C3.5 -11 5.5 -4 0 0 Z" fill="#f6f1e4" stroke="#8f8268" stroke-width="1.2" stroke-linejoin="round" />'
                '<path d="M-1.8 -3 C-2.8 -7 -2 -11 0 -14" fill="none" stroke="#b07aa6" stroke-width="1.2" stroke-linecap="round" /></g>'
                f'<path d="M49 22 l3 -3 M52 27 l4 -1" stroke="{CHILI}" stroke-width="1.6" stroke-linecap="round" />')
    return svg(out, "0 0 64 64")


def clove(angle=0, headless=False, detail=True):
    stem = '<path d="M30.2 26 L31.3 57.5 Q32 60 32.7 57.5 L33.8 26 Z" fill="#7a4127" stroke="#3a1d0f" stroke-width="1.1" stroke-linejoin="round" />'
    crown = '<path d="M24.5 19.5 C27 23.5 29 25.5 32 26.2 C35 25.5 37 23.5 39.5 19.5 C37.5 21.5 35.4 22 34 21.5 L32 25 L30 21.5 C28.6 22 26.5 21.5 24.5 19.5 Z" fill="#8a4a2a" stroke="#3a1d0f" stroke-width="1.1" stroke-linejoin="round" />'
    bud = ('<circle cx="32" cy="18" r="4.8" fill="#9c5c35" stroke="#3a1d0f" stroke-width="1.1" />' +
           ('<path d="M29.6 16.2 Q30.8 14.6 32.6 14.6" fill="none" stroke="#c98a5c" stroke-width="1" stroke-linecap="round" />' if detail else ""))
    return f'<g transform="rotate({angle} 32 59)">{stem}{"" if headless else crown + bud}</g>'


def cloves(broken=False, detail=True):
    """Three cloves, slim as nails. Broken: the middle one's head knocked off"""
    out = clove(-26, detail=detail) + clove(26, detail=detail) + clove(0, headless=broken, detail=detail)
    if broken:
        out += ('<g transform="translate(16 32) rotate(-60 32 22)">' + clove(0, detail=detail)[ len('<g transform="rotate(0 32 59)">'): ].split( "</g>" )[ 0 ]
                .replace( '<path d="M30.2 26 L31.3 57.5 Q32 60 32.7 57.5 L33.8 26 Z" fill="#7a4127" stroke="#3a1d0f" stroke-width="1.1" stroke-linejoin="round" />', "" ) + '</g>'
                f'<path d="M37 8 l3 -3 M40 13 l4 -1" stroke="{CHILI}" stroke-width="1.6" stroke-linecap="round" />')
    return svg(out, "0 0 64 64")


MACE = ('<path d="M32 52 C26 46 24 36 26 26 C26.8 22 25.4 19 27 16 M32 52 C30 44 31 34 33 26 C33.8 21.5 32.4 18.5 33.4 15.5 M32 52 C38 46 41 37 39.5 27 C39 23 40.4 20.5 39 18 '
        'M25.6 36 C23.2 32 22.2 28 22.4 24 M39.8 34 C42 30.5 42.6 27 42 23.5 M31.2 38 C28.6 34 28 30 29.4 25.6 M33.2 30 C35.4 27 36.2 24 35.8 20.5" '
        'fill="none" stroke="#c4362b" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" />'
        '<path d="M27.5 50 C30 54.5 34 54.5 36.5 50" fill="#c4362b" stroke="#c4362b" stroke-width="2" stroke-linejoin="round" />')


def nutmeg(broken=False, detail=True):
    """A nutmeg in its red lace of mace. Broken: cut in half, the marbled inside showing"""
    seed = '<ellipse cx="32" cy="34" rx="14.5" ry="18.5" transform="rotate(-18 32 34)" fill="#8a5a32" stroke="#3f2412" stroke-width="1.3" />'
    wrinkles = ('<path d="M22 28 C24 30 23 33 25 35 M38 22 C37 25 39 27 38 30 M41 40 C39 42 40 45 38 47 M28 46 C30 47 31 50 33 50" fill="none" stroke="#6e4424" stroke-width=".9" stroke-linecap="round" />'
                if detail else "")
    if not broken:
        return svg(seed + wrinkles + MACE, "0 0 64 64")
    half = ('<g transform="translate(-6 2)"><ellipse cx="28" cy="36" rx="12.5" ry="16" transform="rotate(-18 28 36)" fill="#8a5a32" stroke="#3f2412" stroke-width="1.3" />'
            '<ellipse cx="29" cy="35.5" rx="10" ry="13.4" transform="rotate(-18 29 35.5)" fill="#dcbb8c" stroke="#3f2412" stroke-width="1" />'
            '<path d="M24 26 C28 28 26 32 30 33 C34 34 31 39 35 41 M22 38 C25 37 27 41 25 44 M31 25 C33 27 34 25 36 28" fill="none" stroke="#8a5a32" stroke-width="1.3" stroke-linecap="round" /></g>'
            '<g transform="translate(4 2) rotate(20 45 40)"><path d="M40 22 C48 24 52 33 51 42 C50 50 45 56 39 57 C42 47 42 32 40 22 Z" fill="#8a5a32" stroke="#3f2412" stroke-width="1.3" stroke-linejoin="round" />'
            '<path d="M40 22 C42 32 42 47 39 57" fill="none" stroke="#dcbb8c" stroke-width="2" /></g>'
            f'<path d="M45 12 l3 -3 M48 17 l4 -1" stroke="{CHILI}" stroke-width="1.6" stroke-linecap="round" />')
    return svg(half, "0 0 64 64")


# (name, Icelandic, the idea, how its states could go, the mark, its 16 pixel form, accent on dark)
PANTRY = [
    ("Star anise", "stjörnuanís", "A star for the wonder, eight pods for the frameworks it's made of. The silhouette nobody mistakes, down to 16 pixels.",
     "All pods glowing for success, a pod without its seed for a warning, a pod snapped off for an error.", anise, "#e3a062"),
    ("Cinnamon", "kanill", "Bark rolled into slim quills, tied in a bundle. The most literal slim.",
     "A loose string for a warning, a snapped quill for an error, the bundle undone for an expired page.", cinnamon, "#e39a62"),
    ("Saffron", "saffran", "Three red threads from a purple crocus: the most precious thing in the pantry, and it's the slimmest part of the flower.",
     "A drooping flower for a warning, wilted with its threads fallen for an error.", saffron, "#ff7a4a"),
    ("Garlic", "hvítlaukur", "A bulb of cloves, the way Wonder is a bundle of frameworks you can take apart.",
     "A loose clove for a warning, the bulb split open for an error, sprouting for an expired page.", garlic, "#d2a6d8"),
    ("Clove", "negull", "Slim as a nail, and named for one: clove comes from the Latin for nail.",
     "A bent clove for a warning, its head knocked off for an error.", cloves, "#d9925f"),
    ("Nutmeg", "múskat", "A brown seed in a red lace of mace. The most striking colours here, and a shape that's its own.",
     "The mace slipping for a warning, the nut cut in half for an error, grated away for an expired page.", nutmeg, "#ff6b5a"),
]

# More colour, from the fruit bowl, the sea and the butcher. No chili: Cayenne has it


def sparks(x, y):
    return f'<path d="M{x} {y} l3 -3 M{x + 3} {y + 5} l4 -1" stroke="{CHILI}" stroke-width="1.6" stroke-linecap="round" />'


def aril(x, y, r=2.3):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e8243f" stroke="#7a0f20" stroke-width=".7" />'
            f'<circle cx="{x - r * .35}" cy="{y - r * .35}" r="{r * .3}" fill="#ffd0d6" />')


def pomegranate(broken=False, detail=True):
    """A pomegranate with a wedge cut out, the seeds glinting. Broken: burst, seeds everywhere"""
    crown = '<path d="M25.5 18 L26.5 9.5 L29.4 13.6 L32 7.6 L34.6 13.6 L37.5 9.5 L38.5 18 Z" fill="#a51a33" stroke="#5e0c1b" stroke-width="1.2" stroke-linejoin="round" />'
    body = '<circle cx="32" cy="37" r="20" fill="#d1243f" stroke="#5e0c1b" stroke-width="1.3" />'
    shine = '<path d="M19 30 C20 25 23 22 27 20.5" fill="none" stroke="#ff9cab" stroke-width="2" stroke-linecap="round" />' if detail else ""
    seeds = [(41, 41.5), (46, 40.5), (44, 45.5), (39.5, 46.5), (48.5, 44.5), (43.5, 50)]
    if broken:
        crack = '<path d="M32 17 L34 24 L30.5 29 L35 34 L31 40 L34 46 L31.5 57" fill="none" stroke="#5e0c1b" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" />'
        spill = "".join(aril(x, y, 2.1) for x, y in ((10, 58), (15.5, 60.5), (52, 59), (57, 55.5), (47.5, 61.5), (7, 52.5)))
        return svg(crown + body + shine + crack + spill + sparks(48, 14), "0 0 64 64")
    wedge = ('<path d="M32 37 L52 37 A20 20 0 0 1 42 54.3 Z" fill="#f7dcc0" stroke="#5e0c1b" stroke-width="1.2" stroke-linejoin="round" />'
             + "".join(aril(x, y) for x, y in seeds[:6 if detail else 3]))
    return svg(crown + body + shine + wedge, "0 0 64 64")


# Pointed at the snout, slender, narrowing to a thin tail stalk and a deeply forked tail
HERRING = "M3 32.4 C8.5 27.6 16.5 24.6 27 24.4 C36 24.3 44 27.4 49.6 30.8 L60.5 20.5 L55.6 33 L60.5 45.6 L49.6 35.2 C44 38.4 36 40.9 27 41 C16.5 41 8.5 37.4 3 32.4 Z"


def herring(broken=False, detail=True, cheerful=False):
    """Síld the herring, drawn like an engraving: a calm round eye, no expression, the back hatched. Broken: picked to the bones"""
    if broken:
        ribs = "".join(f'<path d="M{x} 32.8 L{x - 2} {26.4 + abs(x - 30) * .16} M{x} 32.8 L{x - 2} {39.2 - abs(x - 30) * .16}" />' for x in range(22, 48, 4))
        return svg('<g fill="none" stroke="#5b6774" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
                   '<path d="M3 32.4 C7 27.8 12 25.8 18 25.3 L18.4 39.6 C12 39.2 7 37 3 32.4 Z" fill="#dfe7ee" stroke="#16365e" stroke-width="1.3" />'
                   f'<path d="M18.4 32.8 H49.6" stroke-width="2" />{ribs}'
                   '<path d="M49.6 32.8 L59.5 22 M49.6 32.8 L59.5 44" /></g>'
                   '<path d="M9.6 28.4 l3.4 3.4 M13 28.4 l-3.4 3.4" stroke="#16365e" stroke-width="1.2" stroke-linecap="round" />'
                   '<path d="M3.6 32.8 C6.5 33.6 9.5 34.4 12 35.6" fill="none" stroke="#16365e" stroke-width="1" stroke-linecap="round" />' + sparks(30, 14), "0 0 64 64")
    clip = f'<clipPath id="herring-body"><path d="{HERRING}" /></clipPath>'
    back = ('<g clip-path="url(#herring-body)"><rect x="0" y="0" width="64" height="31.6" fill="#2667b5" />'
            '<path d="M15 31.6 C26 30.2 38 30.4 52 32.8" fill="none" stroke="#7fd3ee" stroke-width="2.2" /></g>')
    fins = ('<path d="M27.5 24.5 L32.5 18.2 L36 25" fill="#2667b5" stroke="#16365e" stroke-width="1.1" stroke-linejoin="round" />'
            '<path d="M19.5 36.4 L28 39.6 L21.4 40 Z" fill="#b6cbd8" stroke="#16365e" stroke-width="1" stroke-linejoin="round" />')
    # Respectable, like an engraving: a calm round eye with no lid and no mouth, the back hatched, the side scaled
    face = ('<circle cx="11.4" cy="30.2" r="2.6" fill="#d9e3ea" stroke="#16365e" stroke-width="1" /><circle cx="11.4" cy="30.2" r="1.45" fill="#16365e" />'
            '<circle cx="10.9" cy="29.7" r=".4" fill="#fff" />')
    if detail:
        hatch = "".join(f'<path d="M{x} 31 L{x + 4} 22" />' for x in range(10, 52, 2))
        scales = "".join(f'<path d="M{x} {y} a1.5 1.5 0 0 0 0 3" />' for y, x0 in ((33.2, 21.5), (36.4, 23)) for x in [x0 + 3 * k for k in range(9)] if not (y > 35 and x > 42))
        face += (f'<g clip-path="url(#herring-body)" fill="none" stroke="#16365e" stroke-width=".45" stroke-opacity=".55">{hatch}</g>'
                 f'<g clip-path="url(#herring-body)" fill="none" stroke="#8aa3b8" stroke-width=".6">{scales}</g>'
                 '<path d="M17 26 C19 29.4 19 34.6 17 38.2" fill="none" stroke="#16365e" stroke-width="1" stroke-linecap="round" />')
    if cheerful:
        # A mood, for success: the cartoon herring, eye wide, smiling, fin waving
        fins = ('<path d="M27.5 24.5 C28.5 19.5 32 16.4 36 17 C34.5 19.8 34.5 22.4 35.5 25" fill="#2667b5" stroke="#16365e" stroke-width="1.2" stroke-linejoin="round" />'
                '<path d="M22 35.6 C26 36 29 39 28.5 43 C25 42.5 22.5 39.5 22 35.6 Z" fill="#7fd3ee" stroke="#16365e" stroke-width="1.1" stroke-linejoin="round" />')
        face = ('<ellipse cx="16.5" cy="36" rx="2.4" ry="1.4" fill="#ff9cab" fill-opacity=".8" />'
                '<circle cx="12" cy="29.8" r="4" fill="#fff" stroke="#16365e" stroke-width="1.2" /><circle cx="12.6" cy="30.2" r="2.2" fill="#16365e" />'
                '<circle cx="13.3" cy="29.3" r=".8" fill="#fff" />'
                '<path d="M5 34.2 C7 36.6 10 37.2 12.6 35.8" fill="none" stroke="#16365e" stroke-width="1.2" stroke-linecap="round" />')
    return svg(f'{clip}{fins}<path d="{HERRING}" fill="#e6edf3" />{back}<path d="{HERRING}" fill="none" stroke="#16365e" stroke-width="1.3" stroke-linejoin="round" />{face}', "0 0 64 64")


STEAK = "M32 11 C46 11 54.5 23 52.5 37 C50.5 49.5 41 56 34.5 50 L32 41 L29.5 50 C23 56 13.5 49.5 11.5 37 C9.5 23 18 11 32 11 Z"


def salmon(broken=False, detail=True):
    """A salmon steak, coral with its white lines and a silver skin. Broken: burnt to a crisp"""
    if broken:
        return svg(f'<path d="{STEAK}" fill="#4a2a22" stroke="#1f100c" stroke-width="2.4" stroke-linejoin="round" />'
                   '<path d="M19 22 L29 32 M27 17 L41 31 M37 19 L46 28 M18 33 L28 43" stroke="#1f100c" stroke-width="2" stroke-linecap="round" />'
                   f'<g fill="{SMOKE_GREY}" fill-opacity=".6"><circle cx="44" cy="6" r="3" /><circle cx="50" cy="4.5" r="2.3" /><circle cx="54" cy="8" r="1.9" /></g>'
                   + sparks(8, 12), "0 0 64 64")
    lines = ('<path d="M32 18 C22 18 17 26 17.5 36 M32 18 C42 18 47 26 46.5 36 M32 25 C25.5 25 23 31 23.5 39 M32 25 C38.5 25 41 31 40.5 39" fill="none" stroke="#fde3d6" stroke-width="1.4" stroke-linecap="round" />'
             if detail else "")
    return svg(f'<path d="{STEAK}" fill="#ff8a63" stroke="#8b9aa6" stroke-width="3.4" stroke-linejoin="round" />{lines}'
               f'<path d="{STEAK}" fill="none" stroke="#3a4650" stroke-width="1.2" stroke-linejoin="round" />'
               '<circle cx="32" cy="31.5" r="2.6" fill="#f4ece2" stroke="#3a4650" stroke-width="1" />', "0 0 64 64")


def prawn(broken=False, detail=True, cheerful=False):
    """Rækja the prawn, curled up and pensive, one eye on its stalk, half lidded, feelers swept back. Broken: head off"""
    import math
    cx, cy, r = 30, 37, 12

    def at(deg, rr=r):
        return cx + rr * math.cos(math.radians(deg)), cy + rr * math.sin(math.radians(deg))
    start = -80 if broken else -60
    (x0, y0), (x1, y1) = at(start), at(60)
    arc = f"M{x0:.1f} {y0:.1f} A{r} {r} 0 1 0 {x1:.1f} {y1:.1f}"
    segments = "".join(f'<path d="M{at(a, r - 5)[0]:.1f} {at(a, r - 5)[1]:.1f} L{at(a, r + 5)[0]:.1f} {at(a, r + 5)[1]:.1f}" />' for a in range(86, 290, 26)) if detail else ""
    tx, ty = at(60)
    tail = (f'<g transform="translate({tx:.1f} {ty:.1f}) rotate(-120)"><path d="M0 0 L-3 10 L0 8 L3 10 Z" fill="#ff7a52" stroke="#7a2412" stroke-width="1.1" stroke-linejoin="round" />'
            f'<path d="M0 0 L-7.5 7.5 L-4 7.2 Z M0 0 L7.5 7.5 L4 7.2 Z" fill="#ff7a52" stroke="#7a2412" stroke-width="1.1" stroke-linejoin="round" /></g>')
    body = (f'<path d="{arc}" fill="none" stroke="#7a2412" stroke-width="12.4" stroke-linecap="round" />'
            f'<path d="{arc}" fill="none" stroke="#ff8f6b" stroke-width="10" stroke-linecap="round" />'
            f'<g stroke="#e0603e" stroke-width="1.1">{segments}</g>')
    if broken:
        eyes = '<path d="M5.4 -6.8 l3 3 M8.4 -6.8 l-3 3" stroke="#1c1210" stroke-width="1.2" stroke-linecap="round" />'
    else:
        # A bead of an eye on a short stalk, the lid half down
        eyes = ('<path d="M4.5 -3.5 L6.4 -5.4" stroke="#7a2412" stroke-width="2.4" stroke-linecap="round" />'
                '<clipPath id="prawn-eye"><circle cx="7" cy="-5.8" r="2.8" /></clipPath>'
                '<circle cx="7" cy="-5.8" r="2.8" fill="#1c1210" /><circle cx="7.9" cy="-5.2" r=".7" fill="#f4e6dc" />'
                '<path d="M3 -6.4 L11 -7.6 V-10 H3 Z" fill="#ff8f6b" clip-path="url(#prawn-eye)" />'
                '<path d="M4.4 -6.6 L9.8 -7.4" stroke="#7a2412" stroke-width="1" stroke-linecap="round" />'
                '<circle cx="7" cy="-5.8" r="2.8" fill="none" stroke="#7a2412" stroke-width="1" />')
    if cheerful:
        # A mood, for success: the cartoon prawn, big eyes, a smile, curly feelers
        hx, hy = at(-62, r + 1)
        head = (f'<g transform="translate({hx:.1f} {hy:.1f})">'
                '<path d="M4 -9 C3 -15 6 -19 9 -21 C12 -22.5 15 -20 13.5 -17.5 M8 -9.5 C9 -14 13 -16 17 -15 C20 -14 20 -11 17.5 -10.4" fill="none" stroke="#d64f30" stroke-width="1.1" stroke-linecap="round" />'
                '<path d="M-6 3 C-6.5 -5 -1 -10.5 6 -10 C12 -9.5 15 -4 13.5 1.5 C12 6.5 4 8 -2 7 C-4.5 6.5 -5.8 5 -6 3 Z" fill="#ff8f6b" stroke="#7a2412" stroke-width="1.2" stroke-linejoin="round" />'
                '<circle cx="1" cy="-5.2" r="3.2" fill="#fff" stroke="#7a2412" stroke-width="1" /><circle cx="7" cy="-6" r="3.2" fill="#fff" stroke="#7a2412" stroke-width="1" />'
                '<circle cx="1.8" cy="-5" r="1.6" fill="#1c1210" /><circle cx="7.8" cy="-5.8" r="1.6" fill="#1c1210" />'
                '<path d="M.5 2 C2.5 4.6 6 4.8 8.4 2.4" fill="none" stroke="#7a2412" stroke-width="1.1" stroke-linecap="round" />'
                '<ellipse cx="-2.2" cy="1.4" rx="1.6" ry="1" fill="#ff5f7a" fill-opacity=".6" /></g>')
        return svg(tail + body + head, "0 0 64 64")
    hx, hy = at(-62, r + 1)
    head = (f'<g transform="translate({hx:.1f} {hy:.1f}){" translate(9 -4) rotate(26)" if broken else ""}">'
            '<path d="M12 -1 C18 -6 22 -12 24 -21 M11 1 C18 -2 24 -7 28 -15" fill="none" stroke="#c9553a" stroke-width=".9" stroke-linecap="round" />'
            '<path d="M-5.5 3 C-6 -4 -1 -9 5.5 -8.6 C10 -8.3 13 -5.5 17.5 -6.5 C15 -3 14 1 12 3.5 C9.5 6.5 3.5 7.6 -1.5 7 C-4 6.6 -5.3 5 -5.5 3 Z" fill="#ff8f6b" stroke="#7a2412" stroke-width="1.2" stroke-linejoin="round" />'
            '<path d="M1 3.6 C4 4.6 7.5 4.2 10 2.6" fill="none" stroke="#e0603e" stroke-width="1" stroke-linecap="round" />'
            f'{eyes}</g>')
    out = tail + body + head
    if broken:
        out += f'<g fill="none" stroke="{AMBER}" stroke-width="1" stroke-linecap="round"><path d="M44 9 l1 -2.4 l1 2.4 l-2.4 -1 h2.8" /><path d="M54 14 l.8 -2 l.8 2 l-2 -.8 h2.4" /></g>' + sparks(8, 14)
    return svg(out, "0 0 64 64")


def salami_slice(x, y, r, detail=True):
    fat = [(-.4, -.35, .14), (.35, -.45, .11), (.5, .2, .13), (-.1, .45, .12), (-.55, .25, .1), (.05, -.02, .1), (.2, .62, .08)]
    pepper = [(-.2, -.6, .05), (.6, -.1, .05), (-.4, .05, .05), (.25, .3, .05)]
    out = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#c4283f" stroke="#4d0f1a" stroke-width="1.3" /><circle cx="{x}" cy="{y}" r="{r - 1.6}" fill="none" stroke="#f1e3cb" stroke-width="1.6" />'
    if detail:
        out += "".join(f'<circle cx="{x + dx * r:.1f}" cy="{y + dy * r:.1f}" r="{s * r:.1f}" fill="#fbeee4" />' for dx, dy, s in fat)
        out += "".join(f'<circle cx="{x + dx * r:.1f}" cy="{y + dy * r:.1f}" r="{s * r:.1f}" fill="#2a1418" />' for dx, dy, s in pepper)
    return out


def salami(broken=False, detail=True):
    """Two slices of salami, red marbled with white. Broken: someone took a bite"""
    front = salami_slice(27, 37, 19, detail)
    if broken:
        bite = "".join(f'<circle cx="{x}" cy="{y}" r="5.4" />' for x, y in ((43.5, 28), (45.6, 36), (44.4, 44.4)))
        front = f'<mask id="salami-bite"><rect width="64" height="64" fill="#fff" /><g fill="#000">{bite}</g></mask><g mask="url(#salami-bite)">{front}</g>'
    out = salami_slice(42, 24, 15, detail) + front
    if broken:
        out += '<circle cx="54" cy="56" r="1.4" fill="#c4283f" /><circle cx="57" cy="52" r="1" fill="#c4283f" />' + sparks(48, 47)
    return svg(out, "0 0 64 64")


RIBBON = "M7 22 C17 12 27 30 39 22 C47 16.5 53 15.5 58 20 L58 35 C53 30.5 47 31.5 39 37 C27 45 17 27 7 37 Z"


def bacon(broken=False, detail=True):
    """A rasher of bacon, sliced thin, rose pink with its fat edge. Broken: torn in two"""
    edge = "M7 22 C17 12 27 30 39 22 C47 16.5 53 15.5 58 20"
    marbling = ('<path d="M13 30 C19 28 24 33 30 33 M36 30.5 C42 27 47 25.5 53 26.5" fill="none" stroke="#f4b0b8" stroke-width="1.1" stroke-linecap="round" />' if detail else "")
    piece = (f'<path d="{RIBBON}" fill="#e8687e" stroke="#6e1f2d" stroke-width="1.2" stroke-linejoin="round" />{marbling}'
             f'<path d="{edge}" fill="none" stroke="#fdf1ea" stroke-width="5" stroke-linecap="round" /><path d="{edge}" fill="none" stroke="#6e1f2d" stroke-width="1" transform="translate(0 -2.5)" />'
             f'<path d="M7 37 C17 27 27 45 39 37 C47 31.5 53 30.5 58 35" fill="none" stroke="#6e1f2d" stroke-width="1.2" />')
    out = f'<g transform="translate(0 6)">{piece}</g>'
    if broken:
        tear = "M33 0 L31 24 L34.5 30 L31.5 36 L34 41 L32 64"
        out = (f'<clipPath id="pro-l"><path d="M0 0 H33 {tear[ tear.index( "L31 24" ): ]} H0 Z" /></clipPath><clipPath id="pro-r"><path d="M64 0 H33 {tear[ tear.index( "L31 24" ): ]} H64 Z" /></clipPath>'
               f'<g clip-path="url(#pro-l)" transform="translate(-3 2) rotate(-6 32 32)">{out}</g><g clip-path="url(#pro-r)" transform="translate(4 -1) rotate(8 32 32)">{out}</g>' + sparks(31, 8))
    return svg(out, "0 0 64 64")


SMOKE_GREY = "#8f8999"

# (heading, intro, ingredients) in the same form as PANTRY
MORE = [
    ("From the fruit bowl", "",
     [("Pomegranate", "granatepli", "Deep red with a crown, cut open on seeds like jewels. Colourful, and a silhouette of its own.",
       "A seed missing from the wedge for a warning, burst open for an error, shrivelled for an expired page.", pomegranate, "#ff5a74")]),
    ("From the sea", "Iceland's own pantry.",
     [("Herring", "síld", "Síld: the slimmest fish in the sea, blue and silver, and the one Iceland was built on. Drawn like an old engraving: a calm eye, and nothing to say.",
       "The moods can be cartoony: wide-eyed for success, off the hook for a warning, picked to the bones for an error.", herring, "#7fd3ee"),
      ("Salmon", "lax", "A steak cut across, coral with white lines and a silver skin.",
       "Overdone for a warning, burnt black for an error.", salmon, "#ff9a76"),
      ("Prawn", "rækja", "Rækja: pink, curled up and pensive, feelers swept back. Unmistakable at any size.",
       "The moods can be cartoony: all smiles for success, uncurling for a warning, head off for an error, peeled for an expired page.", prawn, "#ff9878")]),
    ("From the butcher", "",
     [("Salami", "salami", "Two slices, red marbled with white. Bold at 16 pixels.",
       "A slice missing for a warning, a bite taken for an error, dried out for an expired page.", salami, "#ff6b80"),
      ("Bacon", "beikon", "A rasher, sliced thin: slim, the way it's meant to be. And it's everybody's favourite.",
       "Curling up for a warning, torn in two for an error, burnt for an expired page.", bacon, "#ff9aa8")]),
]
MORE_ALL = [i for _, _, items in MORE for i in items]


def pantry_card(name, icelandic, idea, states, draw, accent):
    """The mark is serious; the moods, for success and errors, may be cartoony"""
    cheer = f'<div class="m">{draw(cheerful=True)}</div>' if "cheerful" in draw.__code__.co_varnames else ""
    sizes = "".join(sized(draw(detail=px > 16), px) for px in (64, 32, 16))
    return (f'<div class="idea"><h3>{name} <i class="is">{icelandic}</i></h3><p>{idea}</p><div class="big">{draw()}</div>'
            f'<div class="sizes">{sizes}</div>'
            f'<div class="tile"><div class="m">{draw()}</div>{wordmark(accent)}</div>'
            f'<div class="broken">{cheer}<div class="m">{draw(broken=True)}</div><p>{states}</p></div></div>')


LINEUP = "".join(f'<figure><div class="row">{sized(draw(detail=False), 32)}{sized(draw(detail=False), 16)}</div><figcaption>{name}</figcaption></figure>'
                 for name, _, _, _, draw, _ in PANTRY + MORE_ALL)

ROUND_3 = f"""<h1>wonder-slim, the pantry</h1>
{NAV}
<p class="intro">Lemongrass had character, but it's a thin green stalk, and at 16 pixels it's easy to mistake for Parsley's mark. And it was picked as ginger's partner, but Wonder isn't ng's partner: it's a WebObjects project, a distant cousin. So this round goes back to the kitchen for ingredients that aren't green and aren't stalks, each with its own silhouette and colour: spices, then something more colourful from the fruit bowl, the sea and the butcher. No chili: Cayenne has it. Each at 180, 64, 32 and 16 pixels, on dark with the wordmark, and broken, for errors. A concept only.</p>

<h2>Spices</h2>
<div class="ideas">{"".join(pantry_card(*p) for p in PANTRY)}</div>
{"".join(f'<h2>{heading}</h2>' + (f'<p class="note">{note}</p>' if note else "") + f'<div class="ideas">{"".join(pantry_card(*p) for p in items)}</div>' for heading, note, items in MORE)}

<h2>Side by side, small</h2>
<p class="note">What they come down to in a browser tab, at 32 and 16 pixels.</p>
<div class="lineup">{LINEUP}</div>
<div class="lineup dark">{LINEUP}</div>
"""

CSS += """
.idea .is { font-weight: 400; color: #55604a; }
.idea .broken { display: flex; align-items: center; gap: .9rem; margin-top: 1rem; padding-top: 1rem; border-top: 1px solid #e3e1d2; }
.idea .broken .m { width: 64px; height: 64px; flex: none; } .idea .broken p { margin: 0; }
.lineup { display: flex; flex-wrap: wrap; gap: 1.25rem 2rem; padding: 1.25rem 1.5rem; margin-bottom: 1rem; background: #fff; border: 1px solid #e3e1d2; border-radius: 10px; }
.lineup.dark { background: #16200f; border-color: #16200f; color: #c9cfb8; }
.lineup figure { margin: 0; display: grid; justify-items: center; gap: .5rem; } .lineup .row { display: flex; align-items: end; gap: .75rem; }
.lineup figcaption { font-size: .8rem; }
"""


# ---------- Round 4: hákarl ----------

# The Greenland shark, which hákarl is made from: a round, friendly head with a shark's pointed snout, a swept dorsal fin, a crescent tail.
# The longest-lived animal with a backbone, perhaps 400 years. Drawn like the herring, as an engraving: a calm eye, no mouth
SHARK = ("M3 31.6 C4 28.4 8 26 14 25 C25 23.4 38 25 50 30 C54 26 57 21 61 15.5 C60.5 22 58.6 28 55.6 32.6 "
         "C57.6 35 58.8 38 59.6 41.4 C56 39.4 53 37.4 50 35.6 C40 39.8 28 42 18 41.6 C10 41.2 5 37.6 3.6 34 C3.1 33.2 2.9 32.4 3 31.6 Z")
SLATE, SLATE_BACK, SLATE_BELLY, SLATE_INK = "#58606a", "#3c434c", "#a29d92", "#1b2127"
ICE = "#9fd2e3"


def shark(detail=True, faded=False, asleep=False, eye=None, on_dark=False, mono=False):
    """On dark, the outline goes pale, or the slate back disappears into the background. Mono is ink on paper, like a print"""
    back, side, belly, ink = (("#8a8d91", "#9da0a4", "#c9c5bc", "#5d6166") if faded else (SLATE_BACK, SLATE, SLATE_BELLY, SLATE_INK))
    if on_dark:
        back, side, ink = "#55606b", "#717c87", "#c3ccd2"
    if mono:
        back, side, belly, ink = "#fdfcf8", "#fdfcf8", "#fdfcf8", SLATE_INK
    clip = f'<clipPath id="shark-body"><path d="{SHARK}" /></clipPath>'
    fins = (f'<path d="M25.5 24.4 C28 20 31 16.4 35.4 13.6 C34.8 17.6 35.2 21.4 37.2 25.4" fill="{back}" stroke="{ink}" stroke-width="1.1" stroke-linejoin="round" />'
            f'<path d="M43 27.6 C44.2 26 45.4 24.6 47.2 23.8 C46.8 25.6 47 27.4 47.8 29.2" fill="{back}" stroke="{ink}" stroke-width="1" stroke-linejoin="round" />'
            f'<path d="M16.5 40 C17.6 44 19.8 47.6 23.6 49.6 C23.8 46 24.4 43 26 40.6 Z" fill="{side}" stroke="{ink}" stroke-width="1.1" stroke-linejoin="round" />'
            f'<path d="M38.5 39.2 C39.4 41 40.6 42.4 42.4 43.2 C42.2 41.6 42.6 40 43.6 38.4 Z" fill="{side}" stroke="{ink}" stroke-width="1" stroke-linejoin="round" />')
    body = (f'<path d="{SHARK}" fill="{belly}" />'
            f'<g clip-path="url(#shark-body)"><path d="M0 0 H64 V30 C48 32 30 37 14 36 C8 35.6 4 35 0 34.5 Z" fill="{side}" />'
            f'<path d="M0 0 H64 V25 C46 26.5 26 29.5 0 28 Z" fill="{back}" /></g>')
    marks = ""
    if detail:
        hatch = "".join(f'<path d="M{x} 30 L{x + 4} 21" />' for x in range(8, 56, 2))
        spots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" />' for x, y, r in ((22, 29.5, .7), (27, 31.5, .6), (33, 29, .8), (38, 32, .6), (43, 30.6, .7), (29, 34.6, .5), (47, 32.4, .5)))
        marks = (f'<g clip-path="url(#shark-body)" fill="none" stroke="{ink}" stroke-width="{.6 if mono else .45}" stroke-opacity="{.9 if mono else .5}">{hatch}</g>'
                 + ("" if mono else f'<g fill="#c7c9c6" fill-opacity=".55">{spots}</g>')
                 + f'<path d="M15.6 30.5 V35.5 M17.4 30.3 V35.7 M19.2 30.2 V35.8" stroke="{ink}" stroke-width=".8" stroke-linecap="round" stroke-opacity=".8" />')
    if eye is not None:
        face = eye
    elif asleep:
        face = f'<path d="M8.8 30.2 C9.8 31.2 11.4 31.2 12.4 30.2" fill="none" stroke="{ink}" stroke-width="1" stroke-linecap="round" />'
    else:
        face = (f'<circle cx="10.6" cy="29.6" r="1.9" fill="#d6dde0" stroke="{ink}" stroke-width=".9" /><circle cx="10.6" cy="29.6" r="1" fill="{ink}" />'
                '<circle cx="10.2" cy="29.2" r=".3" fill="#fff" />')
    outline = f'<path d="{SHARK}" fill="none" stroke="{ink}" stroke-width="1.3" stroke-linejoin="round" />'
    return clip + fins + body + marks + outline + face


def shark_mark(detail=True, on_dark=False):
    return svg(shark(detail, on_dark=on_dark), "0 0 64 64")


# The moods, which may be cartoony: the dish, more than the animal

CUBE = ('<path d="M{x} {y} l7 -3 l7 3 l0 7.5 l-7 3 l-7 -3 Z" fill="#e9ddb4" stroke="#5c4a2a" stroke-width="1.1" stroke-linejoin="round" />'
        '<path d="M{x} {y} l7 3 l7 -3 M{x7} {y3} v7.5" fill="none" stroke="#5c4a2a" stroke-width="1" stroke-linejoin="round" />'
        '<path d="M{x} {y} l7 -3 l7 3 l-7 3 Z" fill="#c9a86a" stroke="#5c4a2a" stroke-width="1.1" stroke-linejoin="round" />')


def cube(x, y):
    return CUBE.format(x=x, y=y, x7=x + 7, y3=y + 3)


def skal():
    """Success, skál: a cube of hákarl on a toothpick, and a shot of brennivín"""
    pick = '<path d="M21 19 V44" stroke="#c49a5a" stroke-width="1.6" stroke-linecap="round" />'
    glass = ('<path d="M36 30 L50 30 L48 54 L38 54 Z" fill="#eef5f7" fill-opacity=".6" stroke="#4a5560" stroke-width="1.2" stroke-linejoin="round" />'
             '<path d="M36.9 37 L49.1 37 L48 54 L38 54 Z" fill="#dfeef2" />'
             '<rect x="38.6" y="42" width="8.8" height="6.4" rx=".6" fill="#1c1d1f" /><path d="M40.4 45.2 h5.2" stroke="#e9e3d0" stroke-width="1" />'
             '<path d="M36 30 L50 30 L48 54 L38 54 Z" fill="none" stroke="#4a5560" stroke-width="1.2" stroke-linejoin="round" />')
    shine = '<path d="M38 33 L37.4 40" stroke="#fff" stroke-width="1" stroke-linecap="round" />'
    sparkle = f'<path d="M56 18 l1 -3 l1 3 l3 1 l-3 1 l-1 3 l-1 -3 l-3 -1 Z" fill="{ICE}" /><path d="M8 14 l.7 -2 l.7 2 l2 .7 l-2 .7 l-.7 2 l-.7 -2 l-2 -.7 Z" fill="{ICE}" />'
    return svg(pick + cube(14, 27) + glass + shine + sparkle, "0 0 64 64")


def curing():
    """A warning, still curing: strips hanging in the drying shed, the hjallur, not ready yet"""
    shed = ('<path d="M6 14 L32 4 L58 14" fill="none" stroke="#5c4a2a" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" />'
            '<path d="M10 14 V60 M54 14 V60" stroke="#7a6240" stroke-width="2.6" stroke-linecap="round" />'
            '<path d="M8 20 H56" stroke="#5c4a2a" stroke-width="2" stroke-linecap="round" />'
            '<path d="M10 30 h44 M10 40 h44 M10 50 h44" stroke="#7a6240" stroke-width=".8" stroke-dasharray="1.6 2.4" />')
    strips = "".join(f'<path d="M{x} 20 v2 C{x - 2.6} 30 {x - 2.6} {38 + d} {x - .4} {46 + d} C{x + 2.6} {40 + d} {x + 2.4} 30 {x + 1.4} 22 V20" fill="#b48b4e" stroke="#4d3a1e" stroke-width="1" stroke-linejoin="round" />'
                     f'<path d="M{x} 20 a1.2 1.2 0 1 1 1.4 0" fill="none" stroke="#3a3a3a" stroke-width=".8" />' for x, d in ((20, 0), (31, 4), (42, -2)))
    clock = f'<circle cx="50" cy="52" r="6" fill="#fff8e8" stroke="{AMBER}" stroke-width="1.6" /><path d="M50 48.4 V52 L52.6 53.4" fill="none" stroke="{AMBER}" stroke-width="1.4" stroke-linecap="round" />'
    return svg(shed + strips + clock, "0 0 64 64")


def reek():
    """An error, the reek: the cube gives off its famous smell, and the shark can't look"""
    eyes = (f'<path d="M8.4 28.2 L11 29.6 L8.4 31 M13 28.2 L10.4 29.6" fill="none" stroke="{SLATE_INK}" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" />')
    figure = f'<g transform="translate(16 0) scale(.78)">{shark(detail=False, eye=eyes)}</g>'
    fumes = "".join(f'<path d="M{x} 46 c-2.4 -2.6 2.4 -4.6 0 -7.4 c-2.4 -2.6 2.4 -4.6 0 -7.2" fill="none" stroke="#9aa04a" stroke-width="1.5" stroke-linecap="round" stroke-opacity=".85" />' for x in (9, 15, 21))
    return svg(figure + cube(8, 50) + fumes + sparks(50, 46), "0 0 64 64")


def deep():
    """Expired: gone deep, asleep in the cold dark, the colour faded"""
    bubbles = '<g fill="none" stroke="#8a8d91" stroke-width="1"><circle cx="8" cy="20" r="1.4" /><circle cx="5" cy="13" r="2" /><circle cx="9" cy="6" r="1.2" /></g>'
    return svg(f'<g transform="translate(0 6)">{shark(detail=False, faded=True, asleep=True)}</g>' + bubbles, "0 0 64 64")


# More moods. The eye is where most of the feeling goes; it sits at (10.6, 29.6)

def eye_x(ink=SLATE_INK):
    return f'<path d="M9.2 28.2 l2.8 2.8 M12 28.2 l-2.8 2.8" stroke="{ink}" stroke-width="1.1" stroke-linecap="round" />'


def eye_looking(dx, dy, r=1.9, pupil=1, ink=SLATE_INK):
    return (f'<circle cx="10.6" cy="29.6" r="{r}" fill="#eef2f3" stroke="{ink}" stroke-width=".9" />'
            f'<circle cx="{10.6 + dx}" cy="{29.6 + dy}" r="{pupil}" fill="{ink}" />')


def eye_lidded(lid_y, back=SLATE_BACK, ink=SLATE_INK, dx=0, dy=0):
    """A lid down to lid_y, its edge a straight line: stern when it slants, sleepy when it's flat"""
    return (f'<clipPath id="shark-eye"><circle cx="10.6" cy="29.6" r="1.9" /></clipPath>'
            f'<circle cx="10.6" cy="29.6" r="1.9" fill="#d6dde0" /><circle cx="{10.6 + dx}" cy="{29.6 + dy}" r="1" fill="{ink}" />'
            f'<path d="M8 {lid_y[0]} L13.2 {lid_y[1]} V26 H8 Z" fill="{back}" clip-path="url(#shark-eye)" />'
            f'<path d="M8.6 {lid_y[0] + .1} L12.8 {lid_y[1] - .05}" stroke="{ink}" stroke-width="1" stroke-linecap="round" />'
            f'<circle cx="10.6" cy="29.6" r="1.9" fill="none" stroke="{ink}" stroke-width=".9" />')


EYE_HAPPY = f'<path d="M8.8 30.4 C9.4 28.6 11.8 28.6 12.4 30.4" fill="none" stroke="{SLATE_INK}" stroke-width="1.2" stroke-linecap="round" />'
BLUSH = '<ellipse cx="13.4" cy="33.4" rx="1.8" ry="1" fill="#ff9cab" fill-opacity=".75" />'


def splash(x, y, colour=ICE):
    return "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="{r}" fill="{colour}" />' for dx, dy, r in ((0, 0, 1.4), (-4, -3, 1), (4, -4, 1.2), (-1, -6, .8)))


def sparkle_at(x, y, s, colour):
    return f'<path d="M{x} {y - s} L{x + s * .3} {y - s * .3} L{x + s} {y} L{x + s * .3} {y + s * .3} L{x} {y + s} L{x - s * .3} {y + s * .3} L{x - s} {y} L{x - s * .3} {y - s * .3} Z" fill="{colour}" />'


WAVES = '<path d="M2 {y} q4 -2.4 8 0 t8 0 t8 0 t8 0 t8 0 t8 0 t8 0 t8 0" fill="none" stroke="#6fa9c0" stroke-width="1.4" stroke-linecap="round" />'


def welcome():
    """Welcome, for a new application's front page: leaping out of the water, beaming, everything sparkling"""
    leap = f'<g transform="translate(2 -4) rotate(-16 32 32)">{shark(detail=False, eye=EYE_HAPPY + BLUSH)}</g>'
    return svg(WAVES.format(y=56) + leap + splash(50, 52) + splash(12, 54)
               + sparkle_at(54, 10, 3, AMBER) + sparkle_at(8, 12, 2.2, ICE) + sparkle_at(58, 30, 1.8, ICE) + sparkle_at(20, 4, 1.6, AMBER), "0 0 64 64")


def startled():
    """A surprise, something unexpected: eye wide, jumping, an exclamation mark"""
    jump = f'<g transform="translate(2 4) rotate(-8 32 32)">{shark(detail=False, eye=eye_looking(-.4, -.4, 2.7, .8))}</g>'
    mark = f'<path d="M14 6 V15" stroke="{AMBER}" stroke-width="3" stroke-linecap="round" /><circle cx="14" cy="20" r="1.7" fill="{AMBER}" />'
    lines = f'<path d="M3 22 l4 2 M2 28 l4 .4 M4 34 l3.4 -1.2" stroke="{SLATE}" stroke-width="1.1" stroke-linecap="round" />'
    return svg(jump + mark + lines, "0 0 64 64")


def hooked():
    """A validation error, caught on something small: a hook in the snout, the eye on it"""
    hook = ('<path d="M3.4 0 V26.5 C3.4 30.8 -.6 31 -.4 27.6" fill="none" stroke="#7a7f86" stroke-width="1.3" stroke-linecap="round" />'
            '<path d="M-.4 27.6 l1.6 1" stroke="#7a7f86" stroke-width="1.3" stroke-linecap="round" />')
    figure = f'<g transform="translate(4 4)">{shark(detail=False, eye=eye_looking(-.7, -.7))}{hook}</g>'
    drop = f'<path d="M20 22 c0 0 -2 2.8 -2 4 a2 2 0 0 0 4 0 c0 -1.2 -2 -4 -2 -4 Z" fill="{ICE}" stroke="#4a8aa6" stroke-width=".8" />'
    return svg(figure + drop, "0 0 64 64")


def belly_up():
    """A fatal error, the server's down: floating belly up, eye crossed out"""
    water = WAVES.format(y=16)
    floater = f'<g transform="translate(0 56) scale(1 -1)">{shark(detail=False, faded=True, eye=eye_x("#5d6166"))}</g>'
    return svg(water + floater + sparks(50, 4), "0 0 64 64")


def lost():
    """Not found: the plate's empty, only the toothpick left, and the shark looks down at it"""
    figure = f'<g transform="translate(12 6) rotate(-14 32 32) scale(.78)">{shark(detail=False, eye=eye_looking(.2, .9))}</g>'
    plate = ('<ellipse cx="18" cy="54" rx="14" ry="4" fill="#f4f1e8" stroke="#8a8476" stroke-width="1.2" /><ellipse cx="18" cy="53.4" rx="9" ry="2.2" fill="none" stroke="#d8d2c2" stroke-width=".8" />'
             '<path d="M11 53.6 L24 51.8" stroke="#c49a5a" stroke-width="1.4" stroke-linecap="round" />')
    question = f'<path d="M50 44 c0 -3.4 5.6 -3.4 5.6 0 c0 2.4 -2.8 2.4 -2.8 5" fill="none" stroke="{AMBER}" stroke-width="2.2" stroke-linecap="round" /><circle cx="52.8" cy="53" r="1.4" fill="{AMBER}" />'
    return svg(figure + plate + question, "0 0 64 64")


def guarding():
    """Forbidden: not yours. The shark keeps one stern eye on its cube, which is padlocked"""
    figure = f'<g transform="translate(14 2) scale(.8)">{shark(detail=False, eye=eye_lidded((30.4, 28.2)))}</g>'
    lock = (f'<rect x="21" y="50" width="7" height="6" rx="1" fill="{AMBER}" stroke="#7a4d08" stroke-width="1" />'
            '<path d="M22.6 50 v-2 a1.9 1.9 0 0 1 3.8 0 v2" fill="none" stroke="#7a4d08" stroke-width="1.1" />')
    return svg(figure + cube(10, 47) + lock, "0 0 64 64")


def frozen():
    """Down for maintenance: frozen in a block of Greenland ice till it thaws"""
    figure = f'<g transform="translate(5 6) scale(.84)">{shark(detail=False, asleep=True)}</g>'
    ice = ('<rect x="4" y="12" width="56" height="44" rx="5" fill="#d7eef6" fill-opacity=".62" stroke="#6fa9c0" stroke-width="1.4" />'
           '<path d="M9 17 L16 17 M9 20.5 L12.5 20.5 M52 50 L56 50" stroke="#fff" stroke-width="1.4" stroke-linecap="round" />')
    flake = ('<g stroke="#6fa9c0" stroke-width="1.1" stroke-linecap="round"><path d="M54 3 V11 M50.5 5 L57.5 9 M57.5 5 L50.5 9" /></g>')
    return svg(figure + ice + flake, "0 0 64 64")


def barnacled():
    """Deprecated: still works, but it's been around a while. Barnacles on its back, eye half shut"""
    barnacles = "".join(f'<path d="M{x - 1.6} {y} L{x - .9} {y - 2.4} L{x + .9} {y - 2.4} L{x + 1.6} {y} Z" fill="#e4ddcc" stroke="#6b6354" stroke-width=".7" stroke-linejoin="round" />'
                        f'<ellipse cx="{x}" cy="{y - 2.4}" rx=".9" ry=".4" fill="#6b6354" />' for x, y in ((19, 25.4), (22.4, 24.9), (40.4, 27.4), (44.6, 29.2)))
    return svg(f'<g transform="translate(0 4)">{shark(detail=False, eye=eye_lidded((29.4, 29.4)))}{barnacles}</g>', "0 0 64 64")


def circling():
    """Working on it, loading: a small shark circling. Spins on the page"""
    small = f'<g transform="translate(18 -4.2) scale(.44)">{shark(detail=False)}</g>'
    return svg('<circle cx="32" cy="32" r="21" fill="none" stroke="#9fb7c2" stroke-width="1.4" stroke-dasharray="2 3.4" />'
               f'<g class="circling">{small}</g>', "0 0 64 64")


SHARK_STATES = [
    ("Welcome", "A new application's front page: leaping out of the water, beaming.", welcome(), ""),
    ("Skál", "Success: a cube of hákarl on a toothpick and a shot of brennivín.", skal(), ""),
    ("Circling", "Working on it: a loading indicator that goes round.", circling(), ""),
    ("Still curing", "A warning: hanging in the hjallur, not ready yet. Works, but give it time.", curing(), "warn"),
    ("Barnacled", "Deprecated: still works, but it's been around a while.", barnacled(), "warn"),
    ("Startled", "A surprise: something unexpected happened, and nothing's broken yet.", startled(), "warn"),
    ("Hooked", "A validation error: caught on something small. Fix the field and swim on.", hooked(), "err"),
    ("The reek", "An error: the smell hits, and the shark can't look.", reek(), "err"),
    ("Belly up", "A fatal error: the application's down.", belly_up(), "err"),
    ("Lost", "Not found: the plate's empty, nothing but the toothpick.", lost(), "dry"),
    ("Guarding", "Forbidden: not yours. One stern eye on a padlocked cube.", guarding(), "dry"),
    ("Frozen", "Down for maintenance: frozen in the ice till it thaws.", frozen(), "dry"),
    ("Gone deep", "Expired: back down in the cold dark, asleep. The page is gone.", deep(), "dry"),
]


def shark_mono():
    """One colour, like a printed engraving: ink lines on paper"""
    return svg(shark(mono=True), "0 0 64 64")


def shark_badge():
    """In a round badge, for stickers and avatars"""
    return svg('<circle cx="32" cy="32" r="30.5" fill="#16303d" stroke="#2f6f8a" stroke-width="1.6" />'
               '<path d="M6 41 q5 -2.4 10 0 t10 0 t10 0 t10 0 t10 0" fill="none" stroke="#2f6f8a" stroke-width="1.2" stroke-linecap="round" />'
               f'<g transform="translate(6 5) scale(.82)">{shark(on_dark=True)}</g>', "0 0 64 64")


def shark_head():
    """The head and the dorsal fin in a circle: where a whole shark won't fit"""
    return svg('<clipPath id="head-crop"><circle cx="23" cy="31" r="22" /></clipPath><circle cx="23" cy="31" r="22" fill="#e3eef2" />'
               f'<g clip-path="url(#head-crop)">{shark(detail=False)}</g><circle cx="23" cy="31" r="22" fill="none" stroke="#2f6f8a" stroke-width="1.3" />', "0 8 46 46")


VARIANTS = [
    ("Colour", shark_mark(), ""),
    ("One colour", shark_mono(), ""),
    ("On dark", shark_mark(on_dark=True), "dark"),
    ("Badge", shark_badge(), ""),
    ("Head", shark_head(), ""),
]

SHARK_LIGHT = f'<div class="lockup"><div class="m">{shark_mark()}</div>{wordmark("#2f6f8a")}</div>'
SHARK_DARK = f'<div class="lockup dark"><div class="m">{shark_mark(on_dark=True)}</div>{wordmark(ICE)}</div>'
herring_mark = herring

ROUND_4 = f"""<h1>wonder-slim, hákarl</h1>
{NAV}
<p class="intro">Hákarl, fermented shark, was a joke name for ng once, and it fits wonder-slim better. Fresh Greenland shark is poisonous: it takes months of curing and drying to make it edible, the way wonder-slim cuts Project Wonder down to what's good. It's an acquired taste, and the people who have acquired it swear by it. And the shark itself is the longest-lived animal with a backbone, perhaps 400 years: slow, deliberate, still here. Drawn like the <a href="pantry.html">herring</a>, as an engraving with a calm eye and no mouth. A whole shark, never a lone fin, which is Wireshark's. A concept only.</p>

<h2>The shark</h2>
<p class="note">A round head that comes to a shark's snout, a swept dorsal fin, long pectorals and a crescent tail. Slate on the back, pale below, hatched and mottled. At 16 pixels it's a dark torpedo with a tail.</p>
<div class="mark"><div>{shark_mark()}</div><div class="side">{SHARK_DARK}{SHARK_LIGHT}
<div><p class="label">Shrinking</p><div class="sizes">{"".join(sized(shark_mark(px > 16), px) for px in (64, 32, 16))}</div></div></div></div>

<h2>Variants</h2>
<p class="note">For print, stickers and places where a whole shark won't fit.</p>
<div class="states">{"".join(f'<div class="state{" darkstate" if cls else ""}"><div class="big">{m}</div><h3>{n}</h3></div>' for n, m, cls in VARIANTS)}</div>

<h2>Moods</h2>
<p class="note">The mark is serious; the moods can be cartoony. Thirteen, from the welcome page to the expired one: white for good news, amber for warnings, red for errors, grey for the page that isn't there.</p>
<div class="states">{"".join(f'<div class="state {cls}"><div class="big">{s}</div><h3>{n}</h3><p>{a}</p></div>' for n, a, s, cls in SHARK_STATES)}</div>

<h2>In use</h2>
<p class="note">Mockups: the messages are made up.</p>
<div class="demo"><div class="fake"><h3>Members</h3>Signed in as
<span class="slimerr"><span class="stripe"></span><span class="m">{reek()}</span><span class="text"><b>Unknown key</b> <code>&lt;wo:WOString&gt;</code><span class="msg">Couldn't resolve 'nmae' on Person. Did you mean 'name'?</span></span></span>
and last seen on Tuesday.</div></div>
<div class="demo"><div class="chips">
<span class="chip warn"><span class="m">{curing()}</span><span><b>Slow page:</b> Main took 2.4 s to render</span></span>
<span class="chip ok"><span class="m">{skal()}</span><span><b>All clean:</b> no problems on this page</span></span>
<span class="bar"><span class="m">{shark_mark(False, on_dark=True)}</span><span>3 problems on this page, <a href="#">show them</a></span></span></div></div>
<div class="demo welcome"><div class="big">{welcome()}</div><div>
<h3>Velkomin! Your application is up</h3><p>This is the default front page of a new wonder-slim application. Replace Main.wo with your own, and start building.</p><a href="#">Read the guide</a></div></div>
<div class="demo"><div class="chips">
<span class="chip"><span class="m">{circling()}</span><span>Loading members…</span></span>
<span class="chip warn"><span class="m">{barnacled()}</span><span><b>Deprecated:</b> WOHyperlink's <code>pageName</code> binding with a literal</span></span>
<span class="chip warn"><span class="m">{startled()}</span><span><b>Unexpected:</b> the form was submitted twice</span></span>
<span class="chip err"><span class="m">{hooked()}</span><span><b>Email:</b> that doesn't look like an address</span></span></div></div>
<div class="pages">
<div class="demo expired"><div class="big">{lost()}</div><div><h3>Nothing here</h3><p>There's no page at this address. It may have moved, or never existed.</p><a href="#">Front page</a></div></div>
<div class="demo expired"><div class="big">{guarding()}</div><div><h3>Not yours</h3><p>You don't have access to this page. Sign in as someone who does.</p><a href="#">Sign in</a></div></div>
<div class="demo expired"><div class="big">{frozen()}</div><div><h3>Frozen for maintenance</h3><p>We're working on the application. It'll thaw in a few minutes.</p><a href="#">Try again</a></div></div>
<div class="demo expired"><div class="big">{belly_up()}</div><div><h3>Something went badly wrong</h3><p>The application hit an error it couldn't recover from. It's been logged.</p><a href="#">Front page</a></div></div>
<div class="demo expired"><div class="big">{deep()}</div><div><h3>This page has gone deep</h3><p>You were away for a while, and the page you were on has expired.</p><a href="#">Start again</a></div></div>
</div>

<h2>With the herring</h2>
<p class="note">Both from the North Atlantic, both cured to keep. Side by side at every size.</p>
<div class="family"><div><figure><div class="m">{shark_mark()}</div><figcaption>{wordmark("#2f6f8a")}</figcaption></figure>
<figure><div class="m">{herring_mark()}</div><figcaption>{wordmark("#2667b5")}</figcaption></figure></div>
<div class="dark"><figure><div class="m">{shark_mark(on_dark=True)}</div><figcaption>{wordmark(ICE)}</figcaption></figure>
<figure><div class="m">{herring_mark()}</div><figcaption>{wordmark("#7fd3ee")}</figcaption></figure></div></div>
<div class="lineup" style="margin-top: 1rem">{"".join(f'<figure><div class="row">{sized(d(detail=False), 32)}{sized(d(detail=False), 16)}</div><figcaption>{n}</figcaption></figure>' for n, d in (("Hákarl", shark_mark), ("Síld", herring)))}</div>
<div class="lineup dark">{"".join(f'<figure><div class="row">{sized(m(32), 32)}{sized(m(16), 16)}</div><figcaption>{n}</figcaption></figure>' for n, m in (("Hákarl", lambda px: shark_mark(False, on_dark=True)), ("Síld", lambda px: herring(detail=False))))}</div>
"""


for name, title, body in (("wonder-slim.html", "wonder-slim, first ideas", ROUND_1), ("lemongrass.html", "wonder-slim, lemongrass", ROUND_2),
                          ("pantry.html", "wonder-slim, the pantry", ROUND_3), ("hakarl.html", "wonder-slim, hákarl", ROUND_4)):
    open(os.path.join(HERE, name), "w").write(page(title, body))
    print(name)
