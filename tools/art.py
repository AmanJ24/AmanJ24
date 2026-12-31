"""Draws the hand-made scenes: banner, menu, player card, levels, inventory, trophies, ending.
Run after changing any text here:  python3 tools/art.py
Each scene is saved twice: name.svg for desktop and name-m.svg for phones.
"""
from pixel import *

# ---------------------------------------------------------------- banner
BOSSES = [("BAD ASSUMPTION", {}),
          ("MISSING CHECK", {"r": "#A24BFF", "d": "#6A1FC0"}),
          ("TRUSTED INPUT", {"r": "#16B8A6", "d": "#0B7A70"})]


def banner():
    hits = [10, 22, 34, 46, 58]
    css = "@keyframes hp{0%{transform:scaleX(1)}" + "".join(f"{t}%{{transform:scaleX({1 - (i + 1) * .2:.1f})}}" for i, t in enumerate(hits))
    css += "97%{transform:scaleX(0)}100%{transform:scaleX(1)}}.hp{transform-origin:250px 0;animation:hp 8s step-end infinite}"
    css += "@keyframes hurt{0%{opacity:1}" + "".join(f"{t}%{{opacity:.25}}{t + 1}%{{opacity:1}}{t + 2}%{{opacity:.25}}{t + 3}%{{opacity:1}}" for t in hits[:-1])
    css += "58%{opacity:.25}60%{opacity:1}62%{opacity:.25}64%,98%{opacity:0}100%{opacity:1}}.hurt{animation:hurt 8s step-end infinite}"
    css += "@keyframes shot{0%{transform:translateX(0);opacity:1}90%{transform:translateX(180px);opacity:1}91%,100%{opacity:0}}.shot{animation:shot .96s steps(12) infinite}"
    css += show("shots", 0, 58, 8) + show("win", 66, 97, 8)
    # three bosses share one 24 second loop
    css += "@keyframes b0{0%{opacity:1}33.33%,100%{opacity:0}}@keyframes b1{0%{opacity:0}33.33%{opacity:1}66.66%,100%{opacity:0}}@keyframes b2{0%{opacity:0}66.66%,100%{opacity:1}}"
    css += "".join(f".b{i}{{animation:b{i} 24s step-end infinite}}" for i in range(3))
    fight = at(64, 188, G("bob", sprite("hero", 8))) + G("shots x", R(172, 240, 24, 12, YELLOW, 'class="shot"'))
    for i, (name, swap) in enumerate(BOSSES):
        cls = f"b{i}" + (" x" if i else "")
        fight += G(cls, at(330, 140, G("hurt", sprite("boss", 10, swap))) + PT(250, 26, name, 20))
    fight += R(246, 42, 288, 28, CREAM) + R(250, 46, 280, 20, INK) + R(250, 46, 280, 20, RED, 'class="hp"')
    fight += G("win x", PT(306, 214, "PATCHED!", 28, YELLOW, RED, 4))

    def words(x, y):
        return (PT(x, y, "AMAN JANGIR", 50, CREAM, RED, 5) + PT(x + 2, y + 52, "APPLICATION SECURITY", 24, CYAN)
                + PT(x + 2, y + 108, "I BUILD THINGS. THEN I GO", 18) + PT(x + 2, y + 138, "LOOKING FOR WHAT FAILS.", 18))
    label = "Aman Jangir, application security. A pixel hero defeats three bosses: bad assumption, missing check and trusted input."
    save("banner", 1200, 420, css, sky(1200, 300, 110, 11, [(40, 60, 620, 300), (840, 20, 1160, 120)]) + R(0, 300, 1200, 40, NIGHT) + city(1200, 340)
         + floor(1200, 340, 80) + words(52, 122) + G("bl", PT(54, 396, "PRESS START: SCROLL DOWN", 18, YELLOW)) + at(608, 40, fight), label)
    save("banner-m", 600, 680, css, sky(600, 560, 90, 3, [(10, 40, 600, 330)]) + R(0, 560, 600, 40, NIGHT) + city(600, 600, 8) + floor(600, 600, 80)
         + words(22, 92) + G("bl", PT(24, 654, "PRESS START: SCROLL DOWN", 18, YELLOW)) + at(20, 300, fight), label)


# ---------------------------------------------------------------- menu buttons
def buttons():
    for name, text, col in (("portfolio", "PORTFOLIO", GREEN), ("linkedin", "LINKEDIN", CYAN), ("tryhackme", "TRYHACKME", RED), ("email", "EMAIL ME", YELLOW)):
        w = len(text) * 20 + 76
        css = "@keyframes ar{50%{transform:translateX(4px)}}.ar{animation:ar .8s steps(2,jump-none) infinite}"
        body = R(4, 0, w - 8, 64, INK) + R(0, 4, w, 56, INK) + R(4, 4, w - 8, 52, col) + R(4, 48, w - 8, 8, INK, 'fill-opacity=".28"')
        arrow = G("ar", R(18, 20, 6, 20, INK) + R(24, 24, 6, 12, INK) + R(30, 27, 6, 6, INK))
        save(f"btn-{name}", w, 64, css, body + arrow + T(50, 40, text, 20, INK), text.title())


# ---------------------------------------------------------------- player card
SHEET = [("CLASS", "APPSEC ENGINEER"), ("LEVEL", "1 (FRESHER)"), ("BASE", "JAIPUR, WILL RELOCATE"),
         ("TRAINING", "BCA, CGPA 9.6"), ("RANK", "TRYHACKME TOP 1%"), ("QUEST", "FIRST APPSEC ROLE")]


def player():
    css = "@keyframes glow{50%{fill-opacity:.55}}.glow{animation:glow 2.4s steps(4) infinite}"
    face = R(0, 0, 260, 300, INK) + R(8, 8, 244, 284, "#2A3C9C") + R(8, 220, 244, 72, GROUND) + R(8, 220, 244, 6, EDGE)
    face += R(60, 60, 140, 162, CYAN, 'fill-opacity=".2" class="glow"') + at(58, 58, G("bob", sprite("hero", 12))) + C(130, 268, "PLAYER 1", 20, YELLOW)

    def rows(x, y, step, stacked):
        out = ""
        for i, (k, v) in enumerate(SHEET):
            yy = y + i * step
            out += PT(x, yy, k, 16, YELLOW, INK, 2) + (PT(x, yy + 28, v, 20, CREAM, INK, 2) if stacked else PT(x + 190, yy, v, 20, CREAM, INK, 2))
            if i < len(SHEET) - 1:
                out += R(x, yy + (42 if stacked else 20), 540 if stacked else 740, 3, CITY)
        return out
    label = "Player card. " + ". ".join(f"{k.title()}: {v.lower()}" for k, v in SHEET)
    save("player", 1200, 360, css, sky(1200, 360, 40, 21, [(330, 20, 1170, 350)]) + at(40, 30, face) + rows(350, 66, 52, False), label)
    save("player-m", 600, 800, css, sky(600, 800, 40, 22, [(10, 330, 600, 800)]) + at(170, 24, face) + rows(30, 378, 72, True), label)


# ---------------------------------------------------------------- levels
def level(name, num, title, desc, stack, wall, base, css, art, label):
    def text(h):
        t = R(0, 0, 610, h, INK) + PT(44, 52, f"LEVEL {num}", 16, CYAN) + PT(44, 104, title, 38, CREAM, RED, 4)
        t += "".join(T(46, 146 + i * 28, d, 16, SOFT) for i, d in enumerate(desc))
        return t + T(46, 252, stack, 16, YELLOW)

    def room(x, w, y):
        return R(x, y, w, 300, wall) + R(x, y + 238, w, 62, base) + "".join(
            R(k, y + 252 + (k // 44 % 2) * 20, 26, 6, "#000", 'fill-opacity=".22"') for k in range(x + 10, x + w - 20, 44))
    save(name, 1200, 300, css, room(610, 590, 0) + text(300) + R(610, 0, 6, 300, CREAM) + at(0, 10, art), label)
    save(name + "-m", 600, 580, css, room(0, 600, 280) + at(-14, 0, text(280)) + R(596, 0, 4, 280, INK) + R(0, 278, 600, 6, CREAM) + at(-605, 290, art), label)


def door(x, col, t):
    return R(x, 92, 104, 136, INK) + R(x + 8, 100, 88, 128, col) + R(x + 76, 160, 10, 14, YELLOW) + C(x + 52, 146, t, 28, INK)


def levels():
    css = ("@keyframes wk{0%{transform:translateX(0)}16%,30%{transform:translateX(-78px)}56%{transform:translateX(100px)}58%,90%{transform:translateX(66px)}100%{transform:translateX(0)}}.wk{animation:wk 9s steps(9) infinite}"
           + show("op", 16, 32, 9) + show("no", 57, 91, 9))
    art = door(650, GREEN, "A") + G("op x", R(658, 100, 88, 128, CREAM) + PT(652, 66, "200 OK", 18, GREEN)) + door(1056, RED, "B")
    art += G("no", PT(1036, 66, "404", 40, YELLOW, RED)) + at(856, 130, G("wk", walker(7)))
    level("level-phishguard", 1, "PHISHGUARD", ["PHISHING TRAINING FOR MANY TEAMS", "ON ONE SERVER. YOU CAN ONLY", "OPEN YOUR OWN TEAM'S DOOR."], "NEXT.JS / POSTGRESQL / GOPHISH",
          "#0F4A3A", "#0A3026", css, art, "PhishGuard: door A opens with 200 OK, another team's door B answers 404")

    css = "@keyframes hop{0%,20%{transform:translate(0,0)}26%{transform:translate(60px,-60px)}32%{transform:translate(130px,-96px)}38%,90%{transform:translate(196px,-68px)}100%{transform:translate(0,0)}}.hop{animation:hop 9s steps(4) infinite}"
    css += "".join(show(f"z{i}", 40 + i * 7, 92, 9) for i in range(3)) + "@keyframes seal{0%,39%{opacity:1}40%,92%{opacity:0}93%,100%{opacity:1}}.seal{animation:seal 9s step-end infinite}"
    art = ""
    for i in range(4):
        x = 700 + i * 112
        block = lambda c, m: R(x, 142, 86, 86, INK) + R(x + 6, 148, 74, 74, c) + C(x + 43, 196, m, 24, INK)
        art += (R(x - 26, 178, 26, 12, CREAM) if i else "") + block(GREEN, "OK") + (G(f"z{i - 1}", block(RED, "X")) if i else "")
    art += G("seal x", PT(818, 74, "SEALED", 30, GREEN)) + G("z0", PT(776, 60, "TAMPERED!", 30, YELLOW, RED)) + at(632, 172, G("hop", sprite("slime", 8)))
    level("level-entrustory", 2, "ENTRUSTORY", ["PROVES A FILE HAS NOT CHANGED", "WITHOUT TRUSTING WHOEVER", "STORES IT."], "REACT / SUPABASE / ED25519",
          "#4A1238", "#300A24", css, art, "Entrustory: a slime touches one block and the seal breaks")

    nums = [0, 11, 24, 38, 49, 61, 72, 80, 86]
    css = "".join(show(f"m{i}", 4 + i * 17, 92, 9) for i in range(4)) + "@keyframes go{0%{transform:translateX(0);opacity:1}58%{transform:translateX(414px);opacity:1}60%,100%{transform:translateX(414px);opacity:0}}.go{animation:go 9s steps(18) infinite}"
    css += "@keyframes odo{" + "".join(f"{0 if i == 0 else 40 + i * 4}%{{transform:translateY({-i * 60}px)}}" for i in range(9)) + "96%{transform:translateY(-480px)}100%{transform:translateY(0)}}.odo{transform:translateY(-480px);animation:odo 9s step-end infinite}"
    art = ""
    for i, s in enumerate(("GET", "CLEAN", "ENRICH", "SCORE")):
        x = 642 + i * 138
        art += R(x, 118, 118, 110, INK) + R(x + 6, 124, 106, 98, "#2A3C9C") + G(f"m{i} x", R(x + 6, 124, 106, 98, "#2F86C9")) + C(x + 59, 150, s, 16)
        art += R(x + 118, 180, 20, 14, CREAM) if i < 3 else ""
    art += G("go x", R(682, 170, 34, 34, INK) + R(686, 174, 26, 26, YELLOW) + R(690, 178, 8, 8, CREAM))
    art += PT(642, 76, "THREAT SCORE", 20) + '<clipPath id="c"><rect x="900" y="34" width="86" height="56"/></clipPath><g clip-path="url(#c)">'
    art += G("odo", "".join(T(904, 82 + i * 60, f"{n:02d}", 40, YELLOW) for i, n in enumerate(nums))) + "</g>" + T(994, 82, "/100", 18)
    level("level-blacksignal", 3, "BLACKSIGNAL", ["TURNS RAW DARK WEB STYLE TEXT", "INTO A THREAT SCORE THAT", "SHOWS ITS REASONS."], "PYTHON / TOR / SPACY / FLASK",
          NIGHT, "#121640", css, art, "BlackSignal: an item moves through four rooms and gets a sample score of 86")


# ---------------------------------------------------------------- inventory
KIT = [("sword", "TESTING", "#FF7A96", ["BURP SUITE", "NMAP", "WIRESHARK", "FFUF"]),
       ("shield", "DEFENSE", CYAN, ["ACCESS CONTROL", "MULTI-TENANCY", "APPLIED CRYPTO", "API SECURITY"]),
       ("scroll", "LANGUAGES", CREAM, ["TYPESCRIPT", "PYTHON", "SQL", "BASH"]),
       ("chest", "BUILDING", YELLOW, ["NEXT.JS, REACT", "NODE.JS", "POSTGRESQL", "DOCKER, LINUX"])]


def inventory():
    css = "".join(f".i{i}{{animation:bob 1.2s steps(2,jump-none) {i * .3}s infinite}}" for i in range(4))

    def card(i):
        icon, title, col, items = KIT[i]
        out = R(0, 0, 276, 300, INK) + R(6, 6, 264, 288, CITY) + R(6, 6, 264, 6, col)
        out += R(20, 28, 72, 72, INK) + at(31, 39 if icon != "chest" else 44, G(f"i{i}", sprite(icon, 5))) + T(106, 72, title, 16, col)
        return out + "".join(R(20, 128 + k * 40, 8, 8, col) + T(38, 139 + k * 40, t, 15) for k, t in enumerate(items))
    label = "Inventory. " + ". ".join(f"{t.title()}: {', '.join(x.lower() for x in items)}" for _, t, _, items in KIT)
    save("inventory", 1200, 348, css, R(0, 0, 1200, 348, NIGHT) + "".join(at(24 + i * 292, 24, card(i)) for i in range(4)), label)
    save("inventory-m", 600, 656, css, R(0, 0, 600, 656, NIGHT) + "".join(at(16 + i % 2 * 292, 20 + i // 2 * 316, card(i)) for i in range(4)), label)


# ---------------------------------------------------------------- trophies
CUPS = [("trophy", "TOP 1%", "TRYHACKME"), ("star", "JR PENTESTER", "TRYHACKME PATH"), ("star", "OFFENSIVE", "PENTESTING PATH"), ("flag", "550+ PLAYERS", "CTF2026-JNU")]


def trophies():
    css = "".join(f"@keyframes s{i}{{0%,{10 + i * 18}%{{opacity:0}}{12 + i * 18}%,{17 + i * 18}%{{opacity:1}}{18 + i * 18}%,100%{{opacity:0}}}}.s{i}{{animation:s{i} 6s step-end infinite}}" for i in range(4))

    def cup(i):
        icon, a, b = CUPS[i]
        h = len(SPRITES[icon].split("\n")) * 10
        spark = R(10, -14, 6, 22, "#fff") + R(2, -6, 22, 6, "#fff")
        return (at(88, 150 - h, sprite(icon, 10)) + G(f"s{i} x", at(176, 60, spark)) + R(48, 150, 180, 16, YELLOW) + R(60, 166, 156, 46, "#B8791F")
                + C(138, 244, a, 18) + C(138, 272, b, 16, SOFT))
    label = "Trophies. " + ". ".join(f"{a.title()}, {b.title()}" for _, a, b in CUPS)
    save("trophies", 1200, 320, css, sky(1200, 212, 50, 31) + R(0, 212, 1200, 108, INK) + "".join(at(24 + i * 292, 14, cup(i)) for i in range(4)), label)
    save("trophies-m", 600, 640, css, sky(600, 640, 50, 32, [(0, 200, 600, 310), (0, 510, 600, 640)]) + "".join(at(16 + i % 2 * 292, 20 + i // 2 * 310, cup(i)) for i in range(4)), label)


# ---------------------------------------------------------------- ending
def ending():
    css = "@keyframes cd{" + "".join(f"{i * 10}%{{transform:translateY({-i * 100}px)}}" for i in range(10)) + "100%{transform:translateY(-900px)}}.cd{animation:cd 10s step-end infinite}"
    css += "@keyframes fl{50%{transform:scaleY(.86)}}.fl{transform-origin:0 64px;animation:fl .5s steps(2,jump-none) infinite}"

    def words(x, y):
        count = f'<clipPath id="n"><rect x="{x + 400}" y="{y - 62}" width="80" height="80"/></clipPath><g clip-path="url(#n)">'
        count += G("cd", "".join(T(x + 404, y + i * 100, 9 - i, 60, YELLOW) for i in range(10))) + "</g>"
        return PT(x, y, "CONTINUE?", 42, CREAM, RED, 4) + count + PT(x, y + 52, "INSERT ONE JOB OFFER", 20, CYAN) + G("bl", PT(x, y + 96, "CLICK TO SEND A MESSAGE", 18, YELLOW))
    camp = at(0, 0, sprite("hero", 8)) + at(150, 48, G("fl", sprite("flame", 8))) + R(140, 104, 84, 8, "#8A5A34")
    label = "Continue? Insert one job offer. Click to send a message."
    save("ending", 1200, 300, css, sky(1200, 200, 70, 41, [(40, 30, 600, 200)]) + R(0, 200, 1200, 40, NIGHT) + city(1200, 240, 9) + floor(1200, 240, 60) + words(52, 98) + at(800, 128, camp), label)
    save("ending-m", 600, 420, css, sky(600, 330, 60, 42, [(10, 20, 600, 200)]) + R(0, 320, 600, 40, NIGHT) + city(600, 360, 10) + floor(600, 360, 60) + words(24, 90) + at(190, 248, camp), label)


if __name__ == "__main__":
    for scene in (banner, buttons, player, levels, inventory, trophies, ending):
        scene()
    print(len(list(ASSETS.glob("*.svg"))), "images in assets/")
