"""Small pixel-art SVG kit shared by art.py and stats.py. Standard library only.

Every image is self-contained: the font is embedded, there are no scripts and no
outside requests, which is what GitHub allows inside a README.
"""
import base64
import pathlib
import random

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
FONT = base64.b64encode((ROOT / "tools/font/PressStart2P.woff2").read_bytes()).decode()

INK, NIGHT, CITY, CREAM = "#120F2B", "#1C2158", "#2A2F74", "#FFF3E0"
RED, CYAN, YELLOW, GREEN = "#E81F4F", "#4CC9FF", "#FFD23F", "#38D96B"
SOFT, GROUND, EDGE, GROUND2 = "#D9D4F5", "#4A2C6B", "#FF5C8A", "#38204F"

PAL = {"h": "#2B1B12", "s": "#F2B98A", "k": INK, "b": "#28A0F0", "p": "#34408F", "r": RED,
       "d": "#9C0F38", "w": CREAM, "g": GREEN, "y": YELLOW, "o": "#FF8A3D", "c": CYAN, "n": "#8A5A34"}

SPRITES = {
    "hero": """...hhhhhh...
..hhhhhhhh..
..hhsssssh..
..hssksskh..
..ssssssss..
...ssssss...
..bbbbbbbb..
.bbbbbbbbbb.
.sbbbbbbbbs.
.sbbbbbbbbs.
..pppppppp..
..ppp..ppp..
..ppp..ppp..
..kkk..kkk..""",
    "hero2": """...hhhhhh...
..hhhhhhhh..
..hhsssssh..
..hssksskh..
..ssssssss..
...ssssss...
..bbbbbbbb..
.bbbbbbbbbb.
sbbbbbbbbbs.
.bbbbbbbbs..
..pppppppp..
.pppp..ppp..
.ppp....ppp.
kkk......kkk""",
    "boss": """....rrrrrrrr....
...rrrrrrrrrr...
..rrrrrrrrrrrr..
..rrkkkkkkkkrr..
.rrkkkkkkkkkkrr.
.rrkwwkkkkwwkrr.
.rrkwwkkkkwwkrr.
.rrkkkkkkkkkkrr.
.rrrkwkwkwkwrrr.
..rrkkkkkkkkrr..
.rrrrrrrrrrrrrr.
rrrrrrrrrrrrrrrr
rrdrrrrrrrrrrdrr
rrdrrrrrrrrrrdrr
rr.rrr.rr.rrr.rr
r...r..rr..r...r""",
    "slime": """...rrrrr...
..rrrrrrr..
.rrwkrwkrr.
.rrwkrwkrr.
rrrrrrrrrrr
rrrrrrrrrrr
rdrdrdrdrdr""",
    "sword": """........ww
.......www
......www.
.....www..
n...www...
nn.www....
.nnww.....
..nn......
.hnnn.....
hh..n.....""",
    "shield": """cccccccccc
cwwwwccccc
cwwwwccccc
cwwwwccccc
cccccwwwwc
cccccwwwwc
.ccccwwwc.
.cccccccc.
..cccccc..
....cc....""",
    "scroll": """.wwwwwwww.
wwwwwwwwww
wwkkkkkkww
wwwwwwwwww
wwkkkkkkww
wwwwwwwwww
wwkkkkwwww
wwwwwwwwww
nwwwwwwwwn
.nnnnnnnn.""",
    "chest": """.nnnnnnnn.
noooooooon
noooooooon
nnnnyynnnn
noooyyooon
noooooooon
noooooooon
nnnnnnnnnn""",
    "trophy": """.yyyyyyyy.
yyywwyyyyy
y.ywwyyy.y
y.yyyyyy.y
.yyyyyyyy.
..yyyyyy..
....yy....
....yy....
..nnnnnn..
..nnnnnn..""",
    "heart": """.rr...rr.
rwrr.rrrr
rrrrrrrrr
rrrrrrrrr
.rrrrrrr.
..rrrrr..
...rrr...
....r....""",
    "flame": """...o....
..oo..o.
..ooo.oo
.ooyooo.
ooyyyoo.
ooyywyoo
oyywwyoo
.oywwyo.""",
    "coin": """..yyyy..
.yywwyy.
yywyyyyy
yywyyyyy
yywyyyyy
yywyyyyy
.yyyyyy.
..yyyy..""",
    "star": """....yy....
....yy....
...yyyy...
yyyyyyyyyy
.yyyyyyyy.
..yyyyyy..
..yyyyyy..
.yyy..yyy.
.yy....yy.""",
    "flag": """nrrrrrr.
nrrrrrrr
nrrwwrrr
nrrrrrrr
nrrrrrr.
n.......
n.......
n.......
n.......
n.......""",
    "clock": """..wwww..
.wkkkkw.
wkkykkkw
wkkykkkw
wkkyyykw
wkkkkkkw
.wkkkkw.
..wwww..""",
}


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def R(x, y, w, h, fill, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {extra}/>'


def T(x, y, s, size, fill=CREAM, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" {extra}>{esc(s)}</text>'


def C(x, y, s, size, fill=CREAM, extra=""):
    return T(x, y, s, size, fill, 'text-anchor="middle" ' + extra)


def PT(x, y, s, size, fill=CREAM, shadow=INK, o=3, extra=""):
    """Text with a hard pixel shadow."""
    return T(x + o, y + o, s, size, shadow, extra) + T(x, y, s, size, fill, extra)


def G(cls, inner, extra=""):
    return f'<g class="{cls}" {extra}>{inner}</g>'


def at(x, y, inner):
    return f'<g transform="translate({x} {y})">{inner}</g>'


def sprite(name, px, swap=None):
    pal, out = {**PAL, **(swap or {})}, ""
    for y, row in enumerate(SPRITES[name].split("\n")):
        x = 0
        while x < len(row):
            n = x
            while n < len(row) and row[n] == row[x]:
                n += 1
            if row[x] != ".":
                out += R(x * px, y * px, (n - x) * px, px, pal[row[x]])
            x = n
    return out


def walker(px):
    """The hero with a two-frame walk."""
    return G("w1", sprite("hero", px)) + G("w2 x", sprite("hero2", px))


def show(name, a, b, dur, fade=0.1):
    """CSS: visible only between a% and b% of a loop of dur seconds."""
    return (f"@keyframes {name}{{0%,{a}%{{opacity:0}}{a + fade}%,{b}%{{opacity:1}}{b + fade}%,100%{{opacity:0}}}}"
            f".{name}{{animation:{name} {dur}s linear infinite}}")


def sky(w, h, stars, seed=11, keep_clear=()):
    """Night background with blinking stars that avoid the text boxes in keep_clear."""
    rnd, out = random.Random(seed), R(0, 0, w, h, NIGHT)
    for _ in range(stars):
        x, y = rnd.randrange(0, w, 4), rnd.randrange(0, h, 4)
        delay, dur = rnd.random() * -3, 2 + rnd.random() * 3
        if not any(x0 <= x <= x1 and y0 <= y <= y1 for x0, y0, x1, y1 in keep_clear):
            out += R(x, y, 4, 4, "#fff", f'class="bl" style="animation-delay:{delay:.1f}s;animation-duration:{dur:.1f}s"')
    return out


def city(w, base, seed=5, col=CITY, low=28, high=100):
    rnd, x, out = random.Random(seed), 0, ""
    while x < w:
        bw, bh = rnd.randrange(40, 100, 4), rnd.randrange(low, high, 4)
        out += R(x, base - bh, min(bw, w - x), bh, col)
        x += bw
    return out


def floor(w, y, h):
    bricks = "".join(R(x, y + 22 + (x // 40 % 2) * 18, 28, 7, GROUND2) for x in range(0, w, 40) if y + 47 < y + h + 8)
    return R(0, y, w, h, GROUND) + bricks + R(0, y, w, 8, EDGE)


BASE_CSS = (
    "text{font-family:PS,monospace}"
    "@keyframes bob{50%{transform:translateY(-6px)}}.bob{animation:bob .9s steps(2,jump-none) infinite}"
    "@keyframes bl{50%{opacity:0}}.bl{animation:bl 1.2s step-end infinite}"
    "@keyframes w1{50%{opacity:0}}@keyframes w2{0%{opacity:0}50%,100%{opacity:1}}"
    ".w1{animation:w1 .4s step-end infinite}.w2{animation:w2 .4s step-end infinite}"
)


def save(name, w, h, css, body, label):
    """Write assets/<name>.svg. Class x marks parts hidden when motion is turned off."""
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(label)}">'
        f"<title>{esc(label)}</title><style>@font-face{{font-family:PS;src:url(data:font/woff2;base64,{FONT})}}{BASE_CSS}{css}"
        "@media(prefers-reduced-motion:reduce){*{animation:none!important}.x{display:none}}</style>"
        f'<g shape-rendering="crispEdges">{body}</g></svg>\n')
