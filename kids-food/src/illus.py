#!/usr/bin/env python3
"""Hand-drawn style flat illustrations (SVG) for the kindergarten food deck.
Writes assets/svg/<name>.svg ; raster.cjs turns them into transparent PNGs."""
import pathlib, math

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "svg"
OUT.mkdir(parents=True, exist_ok=True)
INK = "#3b2f2f"
SW = 'stroke="#3b2f2f" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'

def svg(body, w=200, h=200, defs=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs>{defs}</defs>{body}</svg>'

def rg(i, c1, c2, cx=.35, cy=.3, r=.8):
    return f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient>'

def lg(i, c1, c2, vertical=True):
    x2, y2 = ("0", "1") if vertical else ("1", "0")
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'

def shadow(cx=100, cy=186, rx=60, ry=9):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="rgba(0,0,0,.13)"/>'

def hl(cx, cy, rx, ry, rot=-30, op=.55):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#fff" opacity="{op}" transform="rotate({rot} {cx} {cy})"/>'

def nest(name, x, y, w, h=None, rot=0):
    """embed another illustration (by name) inside a composition"""
    s = ITEMS[name]
    inner = s[s.index('<defs>'):s.rindex('</svg>')]
    vb = s[s.index('viewBox="') + 9:].split('"')[0]
    vw, vh = map(float, vb.split()[2:])
    h = h or w * vh / vw
    tr = f' transform="rotate({rot} {x + w/2} {y + h/2})"' if rot else ''
    return f'<g{tr}><svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg></g>'

ITEMS = {}
def item(name):
    def deco(fn):
        ITEMS[name] = fn()
        return fn
    return deco

# ------------------------------------------------------------------ fruits
@item("apple")
def _():
    d = rg("apG", "#ff6b6b", "#c81d25")
    b = shadow(100, 184, 58, 8)
    b += f'<path d="M100 58 C80 40 34 46 32 98 C30 150 66 182 92 176 C97 175 103 175 108 176 C134 182 170 150 168 98 C166 46 120 40 100 58 Z" fill="url(#apG)" {SW}/>'
    b += f'<path d="M100 60 C100 44 104 32 112 22" fill="none" {SW} stroke-width="6"/>'
    b += f'<path d="M108 40 C120 18 150 18 160 30 C146 46 122 50 108 40 Z" fill="#5cb85c" {SW}/>'
    b += '<path d="M112 38 C126 32 140 30 152 31" fill="none" stroke="#3e8e3e" stroke-width="3"/>'
    b += hl(62, 86, 10, 22, -25)
    return svg(b, defs=d)

@item("banana")
def _():
    d = lg("bnG", "#ffe066", "#f4b400")
    b = shadow(100, 178, 66, 8)
    b += f'<path d="M30 70 C34 134 92 172 160 150 C172 146 176 138 170 134 C120 140 76 120 52 64 C48 56 32 58 30 70 Z" fill="url(#bnG)" {SW}/>'
    b += f'<path d="M40 74 C58 120 100 142 150 142" fill="none" stroke="#d99a00" stroke-width="3"/>'
    b += f'<path d="M30 70 L26 56 L40 52 L44 64" fill="#7a5b26" {SW}/>'
    b += f'<path d="M168 134 L178 138 L172 148" fill="#5e4a2a" {SW}/>'
    b += hl(64, 98, 6, 22, -40, .45)
    return svg(b, defs=d)

@item("orange")
def _():
    d = rg("orG", "#ffb347", "#f57c00")
    b = shadow(100, 184, 56, 8)
    b += f'<circle cx="100" cy="108" r="70" fill="url(#orG)" {SW}/>'
    for (x, y) in [(70, 90), (120, 80), (140, 120), (90, 140), (110, 112), (64, 124), (130, 150)]:
        b += f'<circle cx="{x}" cy="{y}" r="2.6" fill="#e06c00"/>'
    b += f'<path d="M100 40 C110 22 140 22 150 30 C138 46 114 48 100 40 Z" fill="#5cb85c" {SW}/>'
    b += f'<circle cx="100" cy="40" r="5" fill="#6d4c2f" {SW} stroke-width="3"/>'
    b += hl(70, 82, 10, 20, -35)
    return svg(b, defs=d)

@item("grapes")
def _():
    d = rg("grG", "#b07cd8", "#6a2c91")
    b = shadow(100, 186, 46, 7)
    pts = [(80, 70), (104, 66), (128, 72), (68, 96), (92, 94), (116, 94), (140, 98), (80, 120), (104, 120), (128, 122), (92, 144), (116, 144), (104, 166)]
    for (x, y) in pts:
        b += f'<circle cx="{x}" cy="{y}" r="15" fill="url(#grG)" {SW} stroke-width="3.5"/>'
        b += f'<circle cx="{x-5}" cy="{y-5}" r="4" fill="#fff" opacity=".45"/>'
    b += f'<path d="M104 56 C104 40 110 30 118 24" fill="none" {SW} stroke-width="6"/>'
    b += f'<path d="M110 40 C124 22 154 26 160 38 C144 50 122 50 110 40 Z" fill="#5cb85c" {SW}/>'
    return svg(b, defs=d)

@item("strawberry")
def _():
    d = rg("stG", "#ff6b81", "#d6224a")
    b = shadow(100, 184, 44, 7)
    b += f'<path d="M100 178 C60 150 40 110 48 82 C56 60 82 58 100 64 C118 58 144 60 152 82 C160 110 140 150 100 178 Z" fill="url(#stG)" {SW}/>'
    for (x, y) in [(76, 92), (100, 96), (124, 92), (86, 120), (114, 120), (100, 146), (70, 112), (130, 112)]:
        b += f'<ellipse cx="{x}" cy="{y}" rx="2.6" ry="4" fill="#ffe08a"/>'
    b += f'<path d="M100 66 L78 50 L92 62 L70 66 L96 72 L100 84 L104 72 L130 66 L108 62 L122 50 Z" fill="#4caf50" {SW} stroke-width="3"/>'
    b += hl(72, 96, 6, 14, -25, .4)
    return svg(b, defs=d)

# ------------------------------------------------------------------ vegetables
@item("carrot")
def _():
    d = lg("caG", "#ffa94d", "#f76707", False)
    b = shadow(100, 186, 50, 7)
    b += f'<path d="M76 66 C96 56 124 60 132 74 C130 110 112 150 84 182 C78 186 74 182 74 176 C70 138 66 92 76 66 Z" fill="url(#caG)" {SW}/>'
    for y, x1, x2 in [(92, 80, 96), (112, 100, 118), (132, 78, 92), (152, 96, 108)]:
        b += f'<path d="M{x1} {y} L{x2} {y+4}" stroke="#c4540a" stroke-width="3.5" stroke-linecap="round"/>'
    b += f'<path d="M96 62 C88 40 70 30 60 34 C66 46 80 56 94 64 Z" fill="#4caf50" {SW} stroke-width="3"/>'
    b += f'<path d="M104 62 C104 36 112 20 120 18 C126 32 118 50 108 64 Z" fill="#66bb6a" {SW} stroke-width="3"/>'
    b += f'<path d="M112 66 C124 46 144 40 152 44 C148 58 130 64 114 68 Z" fill="#43a047" {SW} stroke-width="3"/>'
    return svg(b, defs=d)

@item("broccoli")
def _():
    d = rg("brG", "#7bd17f", "#2e8b3c")
    b = shadow(100, 186, 50, 7)
    b += f'<path d="M86 110 L80 176 C92 182 108 182 120 176 L114 110 Z" fill="#a5d6a7" {SW}/>'
    b += f'<path d="M100 120 L100 170 M90 130 L84 112 M110 130 L118 112" stroke="#6aa86d" stroke-width="3" fill="none"/>'
    for (x, y, r) in [(70, 96, 28), (130, 96, 28), (100, 72, 32), (84, 64, 24), (118, 62, 24), (100, 108, 24)]:
        b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#brG)" {SW} stroke-width="3.5"/>'
    for (x, y) in [(64, 88), (96, 60), (128, 86), (110, 74), (80, 70)]:
        b += f'<circle cx="{x}" cy="{y}" r="5" fill="#9be39e" opacity=".8"/>'
    return svg(b, defs=d)

@item("tomato")
def _():
    d = rg("toG", "#ff7b6b", "#d62d20")
    b = shadow(100, 184, 58, 8)
    b += f'<path d="M100 56 C150 50 172 86 168 118 C164 152 134 176 100 176 C66 176 36 152 32 118 C28 86 50 50 100 56 Z" fill="url(#toG)" {SW}/>'
    b += f'<path d="M100 62 L80 48 L90 64 L66 66 L92 72 L100 88 L108 72 L134 66 L110 64 L120 48 Z" fill="#43a047" {SW} stroke-width="3"/>'
    b += hl(66, 96, 8, 18, -30)
    return svg(b, defs=d)

@item("cucumber")
def _():
    d = lg("cuG", "#7fcf6b", "#2f7d32")
    b = shadow(100, 176, 70, 8)
    b += f'<rect x="36" y="74" width="136" height="64" rx="32" fill="url(#cuG)" transform="rotate(-18 104 106)" {SW}/>'
    for (x, y) in [(70, 112), (96, 96), (124, 92), (150, 80), (84, 126), (118, 112), (140, 102)]:
        b += f'<circle cx="{x}" cy="{y}" r="3" fill="#c5e8b7"/>'
    b += hl(80, 94, 30, 6, -18, .35)
    return svg(b, defs=d)

@item("lettuce")
def _():
    b = shadow(100, 184, 60, 8)
    for (r, c) in [(66, "#7cc576"), (52, "#97d68b"), (36, "#b6e3a6")]:
        b += f'<path d="M{100-r} 120 C{100-r} {120-r*1.1} {100+r} {120-r*1.1} {100+r} 120 C{100+r} {120+r*.8} {100-r} {120+r*.8} {100-r} 120 Z" fill="{c}" {SW} stroke-width="3.5"/>'
    b += '<path d="M100 82 L100 160 M100 110 L80 96 M100 110 L122 96 M100 136 L78 126 M100 136 L124 126" stroke="#5aa25a" stroke-width="3" fill="none"/>'
    return svg(b)

# ------------------------------------------------------------------ grains
@item("bread")
def _():
    d = lg("bdG", "#f6c36a", "#c98a2e")
    b = shadow(100, 180, 72, 8)
    b += f'<path d="M30 120 C26 76 64 58 100 58 C136 58 174 76 170 120 C168 148 160 168 150 172 L50 172 C40 168 32 148 30 120 Z" fill="url(#bdG)" {SW}/>'
    for x in (64, 96, 128):
        b += f'<path d="M{x} 84 C{x+10} 94 {x+14} 104 {x+14} 112" fill="none" stroke="#a96d1c" stroke-width="5" stroke-linecap="round"/>'
    b += hl(62, 78, 22, 7, -15, .4)
    return svg(b, defs=d)

@item("rice")
def _():
    d = lg("rcG", "#4fc3f7", "#0277bd")
    b = shadow(100, 182, 64, 8)
    b += f'<path d="M48 104 C48 70 152 70 152 104 Z" fill="#fffdf5" {SW}/>'
    for i in range(22):
        x = 60 + (i * 37) % 80; y = 82 + (i * 13) % 20
        b += f'<ellipse cx="{x}" cy="{y}" rx="4" ry="2" fill="#e9e1c8" transform="rotate({(i*47)%180} {x} {y})"/>'
    b += f'<path d="M30 102 L170 102 C166 146 136 172 100 172 C64 172 34 146 30 102 Z" fill="url(#rcG)" {SW}/>'
    b += '<path d="M44 124 C80 136 120 136 156 124" stroke="#ffffff" stroke-width="5" fill="none" opacity=".7"/>'
    return svg(b, defs=d)

@item("wheat")
def _():
    b = shadow(100, 186, 40, 6)
    b += f'<path d="M100 180 L100 40" {SW} stroke="#c9952c" stroke-width="6"/>'
    for i in range(6):
        y = 48 + i * 20
        b += f'<ellipse cx="86" cy="{y}" rx="12" ry="7" fill="#f3c25a" {SW} stroke-width="3" transform="rotate(-35 86 {y})"/>'
        b += f'<ellipse cx="114" cy="{y}" rx="12" ry="7" fill="#f3c25a" {SW} stroke-width="3" transform="rotate(35 114 {y})"/>'
    return svg(b)

# ------------------------------------------------------------------ dairy
@item("milk")
def _():
    b = shadow(100, 186, 50, 7)
    b += f'<path d="M58 70 L142 70 L142 178 L58 178 Z" fill="#ffffff" {SW}/>'
    b += f'<path d="M58 70 L76 40 L124 40 L142 70 Z" fill="#e3f2fd" {SW}/>'
    b += f'<path d="M76 40 L124 40 L124 28 L76 28 Z" fill="#ffffff" {SW}/>'
    b += f'<path d="M58 112 L142 112 L142 160 L58 160 Z" fill="#42a5f5" {SW} stroke-width="3"/>'
    b += '<text x="100" y="146" font-family="Messiri" font-weight="700" font-size="28" fill="#fff" text-anchor="middle">حليب</text>'
    b += '<path d="M66 100 C74 92 82 104 90 96" stroke="#90caf9" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return svg(b)

@item("milk_glass")
def _():
    b = shadow(100, 186, 44, 7)
    b += f'<path d="M60 40 L140 40 L130 178 L70 178 Z" fill="#e3f2fd" {SW}/>'
    b += '<path d="M64 64 L136 64 L129 172 L71 172 Z" fill="#ffffff"/>'
    b += '<path d="M64 64 C80 72 92 58 104 66 C116 74 126 60 136 64" stroke="#e8eef5" stroke-width="4" fill="none"/>'
    b += hl(82, 110, 4, 36, 0, .8)
    return svg(b)

@item("cheese")
def _():
    d = lg("chG", "#ffe27a", "#f2b705")
    b = shadow(100, 180, 70, 8)
    b += f'<path d="M30 110 L150 60 L172 92 L172 160 L30 160 Z" fill="url(#chG)" {SW}/>'
    b += f'<path d="M30 110 L172 92" {SW} stroke-width="3"/>'
    for (x, y, r) in [(64, 132, 10), (110, 124, 8), (146, 140, 11), (92, 148, 6), (136, 112, 5)]:
        b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e0a400"/>'
    return svg(b, defs=d)

@item("yogurt")
def _():
    b = shadow(100, 186, 46, 7)
    b += f'<path d="M56 70 L144 70 L134 178 L66 178 Z" fill="#fff" {SW}/>'
    b += f'<path d="M60 104 L140 104 L136 146 L64 146 Z" fill="#ff8fab"/>'
    b += f'<rect x="50" y="56" width="100" height="18" rx="6" fill="#f06292" {SW}/>'
    b += '<circle cx="100" cy="125" r="13" fill="#e53950"/><path d="M100 112 C104 104 110 104 112 106" stroke="#4caf50" stroke-width="3" fill="none"/>'
    return svg(b)

# ------------------------------------------------------------------ protein
@item("egg")
def _():
    b = shadow(100, 184, 66, 8)
    b += f'<path d="M66 60 C88 60 100 110 100 136 C100 162 86 176 66 176 C46 176 32 162 32 136 C32 110 44 60 66 60 Z" fill="#f5deb3" {SW}/>'
    b += f'<path d="M134 52 C156 52 168 104 168 130 C168 158 154 174 134 174 C114 174 100 158 100 130 C100 104 112 52 134 52 Z" fill="#fffaf0" {SW}/>'
    b += hl(52, 110, 6, 18, -10, .5) + hl(120, 100, 6, 18, -10, .7)
    return svg(b)

@item("fried_egg")
def _():
    b = shadow(100, 176, 70, 8)
    b += f'<path d="M40 100 C30 70 70 48 100 60 C130 40 176 66 164 104 C176 140 130 166 100 152 C64 168 26 136 40 100 Z" fill="#fff" {SW}/>'
    b += '<circle cx="100" cy="104" r="28" fill="#ffb300" stroke="#e08e00" stroke-width="4"/>' + hl(92, 96, 8, 5, -20, .7)
    return svg(b)

@item("chicken")
def _():
    d = lg("ckG", "#e9a55a", "#b8692a")
    b = shadow(100, 182, 66, 8)
    b += f'<path d="M132 44 C176 52 178 110 140 128 C122 136 104 132 92 124 L58 154 C64 168 48 178 40 166 C28 170 22 156 34 148 C28 136 42 128 50 136 L82 106 C74 90 78 68 92 56 C104 46 118 42 132 44 Z" fill="url(#ckG)" {SW}/>'
    b += hl(120, 66, 16, 7, -20, .45)
    b += '<path d="M112 92 C120 100 134 100 142 94" stroke="#a65d22" stroke-width="3" fill="none"/>'
    return svg(b, defs=d)

@item("fish")
def _():
    d = lg("fsG", "#ffb74d", "#ef6c00")
    b = shadow(100, 170, 70, 8)
    b += f'<path d="M30 104 C58 62 122 58 150 100 L182 72 L178 136 L150 108 C122 150 58 146 30 104 Z" fill="url(#fsG)" {SW}/>'
    b += f'<circle cx="58" cy="96" r="7" fill="#fff" {SW} stroke-width="3"/><circle cx="59" cy="96" r="3" fill="{INK}"/>'
    for x in (88, 108, 128):
        b += f'<path d="M{x} 82 L{x-8} 104 L{x} 126" stroke="#8d3d00" stroke-width="4" fill="none" stroke-linecap="round"/>'
    b += '<path d="M40 112 C48 118 56 118 62 114" stroke="#8d3d00" stroke-width="3" fill="none"/>'
    return svg(b, defs=d)

@item("beans")
def _():
    d = lg("bnB", "#ffcc80", "#ef8a3c")
    b = shadow(100, 182, 64, 8)
    import random
    r = random.Random(4)
    b += f'<path d="M48 104 C48 76 152 76 152 104 Z" fill="#c0573a" {SW} stroke-width="3"/>'
    for i in range(30):
        x = 58 + r.random() * 84; y = 84 + r.random() * 18
        b += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="6" ry="4" fill="{r.choice(["#d8673f","#a8412a","#e98a5a"])}" stroke="#7a2e1d" stroke-width="1.5"/>'
    b += f'<path d="M30 102 L170 102 C166 146 136 172 100 172 C64 172 34 146 30 102 Z" fill="url(#bnB)" {SW}/>'
    b += '<path d="M48 124 C60 132 70 118 82 128 C94 138 104 120 116 130 C128 140 138 122 152 128" stroke="#fff3e0" stroke-width="4" fill="none"/>'
    return svg(b, defs=d)

@item("meat")
def _():
    b = shadow(100, 178, 66, 8)
    b += f'<path d="M40 100 C40 64 96 52 132 64 C170 76 172 128 140 146 C110 162 54 156 42 132 Z" fill="#d9534f" {SW}/>'
    b += '<path d="M58 104 C70 86 100 80 124 90" stroke="#f7c6c4" stroke-width="8" fill="none" stroke-linecap="round"/>'
    b += f'<circle cx="128" cy="116" r="12" fill="#fff5f0" {SW} stroke-width="3"/>'
    return svg(b)

# ------------------------------------------------------------------ water
@item("water")
def _():
    d = lg("wtG", "#81d4fa", "#0288d1")
    b = shadow(100, 186, 44, 7)
    b += f'<path d="M58 40 L142 40 L132 178 L68 178 Z" fill="#e1f5fe" {SW}/>'
    b += '<path d="M62 76 L138 76 L131 172 L69 172 Z" fill="url(#wtG)" opacity=".9"/>'
    b += '<path d="M62 76 C76 84 88 70 100 78 C112 86 124 72 138 76" stroke="#b3e5fc" stroke-width="4" fill="none"/>'
    for (x, y) in [(86, 120), (110, 140), (98, 100)]:
        b += f'<circle cx="{x}" cy="{y}" r="5" fill="#fff" opacity=".7"/>'
    b += hl(76, 120, 4, 34, 0, .7)
    b += f'<path d="M160 60 C160 60 172 76 172 84 C172 92 166 96 160 96 C154 96 148 92 148 84 C148 76 160 60 160 60 Z" fill="#4fc3f7" {SW} stroke-width="3"/>'
    return svg(b, defs=d)

@item("water_bottle")
def _():
    b = shadow(100, 188, 40, 6)
    b += f'<rect x="84" y="20" width="32" height="20" rx="5" fill="#0288d1" {SW}/>'
    b += f'<path d="M80 40 L120 40 C136 52 140 64 140 80 L140 172 C140 180 134 184 126 184 L74 184 C66 184 60 180 60 172 L60 80 C60 64 64 52 80 40 Z" fill="#b3e5fc" {SW}/>'
    b += '<rect x="60" y="100" width="80" height="42" fill="#29b6f6"/>'
    b += '<text x="100" y="130" font-family="Messiri" font-weight="700" font-size="22" fill="#fff" text-anchor="middle">ماء</text>'
    b += hl(74, 86, 4, 20, 0, .8)
    return svg(b)

# ------------------------------------------------------------------ treats (moderation)
@item("lollipop")
def _():
    b = shadow(100, 188, 30, 5)
    b += f'<path d="M100 120 L100 184" {SW} stroke="#e0d6c8" stroke-width="9"/>'
    b += f'<circle cx="100" cy="76" r="56" fill="#ff80ab" {SW}/>'
    p = "M100 76"
    for i in range(1, 40):
        a = i * .45; r = i * 1.35
        p += f" L{100 + math.cos(a)*r:.1f} {76 + math.sin(a)*r:.1f}"
    b += f'<path d="{p}" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
    return svg(b)

@item("candy")
def _():
    b = shadow(100, 160, 70, 7)
    b += f'<path d="M58 100 L22 76 L30 100 L22 124 Z" fill="#ffd54f" {SW} stroke-width="3"/>'
    b += f'<path d="M142 100 L178 76 L170 100 L178 124 Z" fill="#ffd54f" {SW} stroke-width="3"/>'
    b += f'<ellipse cx="100" cy="100" rx="46" ry="32" fill="#ab47bc" {SW}/>'
    b += '<path d="M74 84 L92 120 M100 72 L118 128 M124 80 L134 104" stroke="#e1bee7" stroke-width="7" stroke-linecap="round"/>'
    return svg(b)

@item("soda")
def _():
    d = lg("sdG", "#ff5252", "#b71c1c", False)
    b = shadow(100, 188, 44, 7)
    b += f'<path d="M62 40 L138 40 L142 56 L142 168 L138 182 L62 182 L58 168 L58 56 Z" fill="url(#sdG)" {SW}/>'
    b += f'<path d="M66 30 L134 30 L138 40 L62 40 Z" fill="#cfd8dc" {SW} stroke-width="3"/>'
    b += '<path d="M58 96 C80 84 120 120 142 104 L142 128 C120 144 80 108 58 120 Z" fill="#fff"/>'
    for (x, y) in [(80, 64), (114, 70), (98, 150), (122, 160)]:
        b += f'<circle cx="{x}" cy="{y}" r="5" fill="none" stroke="#ffcdd2" stroke-width="3"/>'
    b += hl(72, 140, 4, 22, 0, .5)
    return svg(b, defs=d)

@item("chips")
def _():
    d = lg("cpG", "#ffd740", "#ff9100")
    b = shadow(100, 188, 54, 7)
    b += f'<path d="M50 40 L150 40 L142 64 L150 176 L50 176 L58 64 Z" fill="url(#cpG)" {SW}/>'
    b += '<path d="M50 40 L60 34 L70 40 L80 34 L90 40 L100 34 L110 40 L120 34 L130 40 L140 34 L150 40" fill="none" stroke="#3b2f2f" stroke-width="3"/>'
    b += f'<ellipse cx="100" cy="116" rx="34" ry="28" fill="#fff3c4" {SW} stroke-width="3"/>'
    b += '<path d="M80 110 C90 96 116 98 122 112 C112 130 86 130 80 110 Z" fill="#f9c74f" stroke="#c98a00" stroke-width="2"/>'
    b += '<path d="M90 120 C98 110 114 112 116 124" fill="none" stroke="#c98a00" stroke-width="2"/>'
    return svg(b, defs=d)

@item("donut")
def _():
    b = shadow(100, 176, 64, 8)
    b += f'<circle cx="100" cy="104" r="66" fill="#e0a060" {SW}/>'
    b += '<path d="M40 100 C44 62 80 44 108 44 C140 46 164 70 162 98 C150 92 146 108 136 104 C126 116 116 102 106 112 C94 120 84 106 74 114 C62 104 54 112 40 100 Z" fill="#ff8fc8"/>'
    b += f'<circle cx="100" cy="100" r="20" fill="#fff" {SW}/>'
    for i, c in enumerate(["#ffeb3b", "#4fc3f7", "#81c784", "#fff", "#ff7043", "#ba68c8"] * 2):
        a = i * .52; x = 100 + math.cos(a) * 42; y = 92 + math.sin(a) * 30
        b += f'<rect x="{x:.0f}" y="{y:.0f}" width="10" height="4" rx="2" fill="{c}" transform="rotate({i*37} {x:.0f} {y:.0f})"/>'
    return svg(b)

@item("cake")
def _():
    b = shadow(100, 182, 64, 8)
    b += f'<path d="M36 100 L164 100 L164 172 L36 172 Z" fill="#f8bbd0" {SW}/>'
    b += '<path d="M36 128 L164 128" stroke="#ec407a" stroke-width="8"/>'
    b += f'<path d="M36 100 C40 80 160 80 164 100 C156 112 148 100 140 112 C130 100 122 114 112 102 C102 114 94 100 84 112 C74 100 66 112 58 102 C50 112 42 104 36 100 Z" fill="#fff" {SW}/>'
    b += f'<circle cx="100" cy="76" r="13" fill="#e53935" {SW} stroke-width="3"/>'
    return svg(b)

# ------------------------------------------------------------------ objects
@item("plate_empty")
def _():
    b = shadow(100, 176, 86, 10)
    b += f'<ellipse cx="100" cy="110" rx="92" ry="62" fill="#ffffff" {SW}/>'
    b += '<ellipse cx="100" cy="110" rx="66" ry="42" fill="#f3f7fa" stroke="#d6e2ea" stroke-width="4"/>'
    return svg(b)

@item("plate_balanced")
def _():
    b = shadow(100, 180, 92, 10)
    b += f'<circle cx="100" cy="100" r="86" fill="#fff" {SW}/>'
    b += '<circle cx="100" cy="100" r="70" fill="#f6f8fa" stroke="#dde5ea" stroke-width="3"/>'
    b += '<path d="M100 100 L100 30 A70 70 0 0 1 170 100 Z" fill="#c8e6c9"/>'
    b += '<path d="M100 100 L170 100 A70 70 0 0 1 100 170 Z" fill="#ffe0b2"/>'
    b += '<path d="M100 100 L100 170 A70 70 0 0 1 30 100 Z" fill="#ffcdd2"/>'
    b += '<path d="M100 100 L30 100 A70 70 0 0 1 100 30 Z" fill="#fff59d"/>'
    b += '<path d="M100 30 L100 170 M30 100 L170 100" stroke="#fff" stroke-width="4"/>'
    return svg(b) + "<!--base-->"

@item("gift_closed")
def _():
    d = lg("gfG", "#ff7aa8", "#d81b60")
    b = shadow(100, 184, 72, 9)
    b += f'<rect x="34" y="86" width="132" height="92" rx="8" fill="url(#gfG)" {SW}/>'
    b += f'<rect x="26" y="66" width="148" height="30" rx="8" fill="#ff5c93" {SW}/>'
    b += f'<rect x="88" y="66" width="24" height="112" fill="#ffd54f" {SW} stroke-width="3"/>'
    b += f'<path d="M100 66 C80 30 50 38 62 58 C70 70 90 66 100 66 C110 66 130 70 138 58 C150 38 120 30 100 66 Z" fill="#ffd54f" {SW}/>'
    b += '<text x="58" y="148" font-family="Messiri" font-weight="700" font-size="42" fill="#fff" opacity=".9">؟</text>'
    b += '<text x="128" y="148" font-family="Messiri" font-weight="700" font-size="42" fill="#fff" opacity=".9">؟</text>'
    return svg(b, defs=d)

@item("gift_open")
def _():
    d = lg("goG", "#ff7aa8", "#d81b60")
    b = shadow(100, 184, 72, 9)
    for (x, y, a) in [(40, 40, 0), (160, 30, 20), (100, 14, -10), (24, 80, 30), (176, 70, -20)]:
        b += f'<path d="M{x} {y-12} L{x+4} {y-4} L{x+12} {y} L{x+4} {y+4} L{x} {y+12} L{x-4} {y+4} L{x-12} {y} L{x-4} {y-4} Z" fill="#ffd54f"/>'
    b += f'<path d="M34 96 L166 96 L166 178 L34 178 Z" fill="url(#goG)" {SW}/>'
    b += '<path d="M40 96 L160 96 L150 112 L50 112 Z" fill="#8e0d3c" opacity=".55"/>'
    b += f'<rect x="88" y="96" width="24" height="82" fill="#ffd54f" {SW} stroke-width="3"/>'
    b += f'<rect x="-74" y="-15" width="148" height="30" rx="8" fill="#ff5c93" {SW} transform="translate(56 64) rotate(-28)"/>'
    return svg(b, defs=d)

@item("star")
def _():
    d = rg("srG", "#fff176", "#ffb300")
    pts = " ".join(f"{100 + math.cos(-math.pi/2 + i*math.pi/5) * (80 if i % 2 == 0 else 36):.1f},{104 + math.sin(-math.pi/2 + i*math.pi/5) * (80 if i % 2 == 0 else 36):.1f}" for i in range(10))
    b = f'<polygon points="{pts}" fill="url(#srG)" {SW} stroke-width="5"/>'
    b += '<circle cx="86" cy="102" r="5" fill="#3b2f2f"/><circle cx="114" cy="102" r="5" fill="#3b2f2f"/>'
    b += '<path d="M88 118 C96 126 104 126 112 118" stroke="#3b2f2f" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return svg(b, defs=d)

def battery(level):
    cols = {1: "#ef5350", 2: "#ffca28", 3: "#66bb6a"}
    b = shadow(100, 176, 60, 7)
    b += f'<rect x="30" y="62" width="128" height="96" rx="16" fill="#fff" {SW} stroke-width="6"/>'
    b += f'<rect x="158" y="92" width="14" height="36" rx="4" fill="{INK}"/>'
    for i in range(level):
        b += f'<rect x="{42 + i*38}" y="74" width="30" height="72" rx="6" fill="{cols[level]}"/>'
    if level == 3:
        b += '<path d="M104 70 L80 112 L98 112 L90 150 L120 102 L102 102 Z" fill="#fff59d" stroke="#3b2f2f" stroke-width="3"/>'
    return svg(b)
for lv in (1, 2, 3):
    ITEMS[f"battery{lv}"] = battery(lv)

@item("heart_shield")
def _():
    b = shadow(100, 184, 54, 8)
    b += f'<path d="M100 22 L164 44 C164 110 140 154 100 176 C60 154 36 110 36 44 Z" fill="#4fc3f7" {SW}/>'
    b += f'<path d="M100 140 C70 118 60 98 64 84 C68 70 88 66 100 80 C112 66 132 70 136 84 C140 98 130 118 100 140 Z" fill="#ff5252" {SW} stroke-width="3"/>'
    b += hl(84, 86, 4, 8, -30, .7)
    return svg(b)

@item("bone")
def _():
    b = shadow(100, 170, 70, 7)
    b += f'<path d="M60 84 C44 70 26 84 36 98 C24 110 40 128 56 116 L144 116 C160 128 176 110 164 98 C174 84 156 70 140 84 Z" fill="#fffaf0" {SW}/>'
    return svg(b)

@item("muscle")
def _():
    b = shadow(100, 182, 60, 8)
    b += f'<path d="M40 170 L40 120 C40 96 54 80 70 70 L84 40 C88 30 104 30 106 42 L104 66 C120 58 150 64 160 92 C170 120 150 150 120 152 L90 152 L84 170 Z" fill="#ffcc99" {SW}/>'
    b += '<path d="M104 70 C118 74 128 90 126 108" stroke="#e0a070" stroke-width="4" fill="none"/>'
    return svg(b)

@item("book_brain")
def _():
    b = shadow(100, 182, 70, 8)
    b += f'<path d="M100 72 C76 56 44 58 26 66 L26 166 C44 158 76 158 100 172 C124 158 156 158 174 166 L174 66 C156 58 124 56 100 72 Z" fill="#fff" {SW}/>'
    b += f'<path d="M100 72 L100 172" {SW} stroke-width="3"/>'
    for y in (90, 106, 122, 138):
        b += f'<path d="M40 {y} C58 {y-6} 76 {y-4} 88 {y+2} M112 {y+2} C124 {y-4} 142 {y-6} 160 {y}" stroke="#90a4ae" stroke-width="4" fill="none" stroke-linecap="round"/>'
    b += f'<path d="M100 54 L106 40 L120 38 L108 30 L112 16 L100 24 L88 16 L92 30 L80 38 L94 40 Z" fill="#ffd54f" {SW} stroke-width="3"/>'
    return svg(b)

@item("ruler")
def _():
    b = f'<rect x="70" y="10" width="60" height="380" rx="8" fill="#ffe082" {SW}/>'
    for i in range(19):
        y = 24 + i * 19.5
        b += f'<path d="M70 {y:.0f} L{96 if i % 2 == 0 else 86} {y:.0f}" stroke="#8d6e63" stroke-width="3"/>'
    return svg(b, 200, 400)

@item("check")
def _():
    b = f'<circle cx="100" cy="100" r="84" fill="#43a047" {SW} stroke-width="6"/>'
    b += '<path d="M58 102 L88 132 L144 72" stroke="#fff" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(b)

@item("cross")
def _():
    b = f'<circle cx="100" cy="100" r="84" fill="#e53935" {SW} stroke-width="6"/>'
    b += '<path d="M66 66 L134 134 M134 66 L66 134" stroke="#fff" stroke-width="18" stroke-linecap="round"/>'
    return svg(b)

@item("chef_hat")
def _():
    b = f'<path d="M50 120 C20 110 24 64 58 66 C60 36 100 24 118 50 C140 30 178 50 166 84 C186 100 172 128 150 120 Z" fill="#fff" {SW}/>'
    b += f'<rect x="50" y="116" width="100" height="40" rx="6" fill="#fff" {SW}/>'
    return svg(b)

@item("spoon_fork")
def _():
    b = f'<path d="M70 190 L70 90" {SW} stroke="#90a4ae" stroke-width="12"/><ellipse cx="70" cy="56" rx="24" ry="38" fill="#cfd8dc" {SW}/>'
    b += f'<path d="M130 190 L130 100" {SW} stroke="#90a4ae" stroke-width="12"/><path d="M110 20 L110 80 C110 96 150 96 150 80 L150 20 M123 20 L123 76 M137 20 L137 76" fill="#cfd8dc" {SW}/>'
    return svg(b)

# ------------------------------------------------------------------ children
SKIN = "#f6c79d"; SKIN_D = "#d99a6c"

def face(mood, cx=100, cy=84):
    s = ''
    if mood in ("happy", "excited", "full"):
        s += f'<path d="M{cx-22} {cy+2} Q{cx-15} {cy-8} {cx-8} {cy+2}" stroke="{INK}" stroke-width="4.5" fill="none" stroke-linecap="round"/>' if mood == "excited" else \
             f'<ellipse cx="{cx-15}" cy="{cy}" rx="5.5" ry="7" fill="{INK}"/><circle cx="{cx-13}" cy="{cy-3}" r="2" fill="#fff"/>'
        s += f'<path d="M{cx+8} {cy+2} Q{cx+15} {cy-8} {cx+22} {cy+2}" stroke="{INK}" stroke-width="4.5" fill="none" stroke-linecap="round"/>' if mood == "excited" else \
             f'<ellipse cx="{cx+15}" cy="{cy}" rx="5.5" ry="7" fill="{INK}"/><circle cx="{cx+17}" cy="{cy-3}" r="2" fill="#fff"/>'
        s += f'<path d="M{cx-14} {cy+16} Q{cx} {cy+32} {cx+14} {cy+16} Z" fill="#c0392b" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
        s += f'<path d="M{cx-7} {cy+24} Q{cx} {cy+20} {cx+7} {cy+24}" fill="#ff8a80"/>'
    elif mood == "hungry":
        s += f'<path d="M{cx-24} {cy-14} L{cx-8} {cy-10}" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/><path d="M{cx+24} {cy-14} L{cx+8} {cy-10}" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>'
        s += f'<ellipse cx="{cx-15}" cy="{cy+1}" rx="5.5" ry="7" fill="{INK}"/><circle cx="{cx-13}" cy="{cy-2}" r="2" fill="#fff"/>'
        s += f'<ellipse cx="{cx+15}" cy="{cy+1}" rx="5.5" ry="7" fill="{INK}"/><circle cx="{cx+17}" cy="{cy-2}" r="2" fill="#fff"/>'
        s += f'<path d="M{cx-12} {cy+24} Q{cx} {cy+14} {cx+12} {cy+24}" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    elif mood == "think":
        s += f'<ellipse cx="{cx-15}" cy="{cy}" rx="5.5" ry="7" fill="{INK}"/><circle cx="{cx-13}" cy="{cy-4}" r="2" fill="#fff"/>'
        s += f'<ellipse cx="{cx+15}" cy="{cy}" rx="5.5" ry="7" fill="{INK}"/><circle cx="{cx+17}" cy="{cy-4}" r="2" fill="#fff"/>'
        s += f'<path d="M{cx-26} {cy-16} Q{cx-16} {cy-22} {cx-6} {cy-16}" stroke="{INK}" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
        s += f'<path d="M{cx-8} {cy+22} Q{cx+4} {cy+18} {cx+12} {cy+20}" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    s += f'<ellipse cx="{cx-26}" cy="{cy+14}" rx="8" ry="5" fill="#ff8a80" opacity=".55"/><ellipse cx="{cx+26}" cy="{cy+14}" rx="8" ry="5" fill="#ff8a80" opacity=".55"/>'
    return s

def kid(kind="boy", pose="stand", mood="happy", shirt="#ffca28", bottom="#1e88e5", hold=None):
    """viewBox 0 0 200 260"""
    s = ''
    lift = -22 if pose == "jump" else 0
    s += f'<ellipse cx="100" cy="252" rx="{34 if pose=="jump" else 50}" ry="8" fill="rgba(0,0,0,.14)"/>'
    g = f'<g transform="translate(0 {lift})">'
    shoes = "#e53935" if kind == "boy" else "#8e24aa"
    # legs
    if pose == "run":
        g += f'<path d="M92 196 Q80 214 66 224" stroke="{SKIN}" stroke-width="15" fill="none" stroke-linecap="round"/><ellipse cx="62" cy="228" rx="15" ry="8" fill="{shoes}" stroke="{INK}" stroke-width="3"/>'
        g += f'<path d="M108 196 Q122 216 138 214" stroke="{SKIN}" stroke-width="15" fill="none" stroke-linecap="round"/><ellipse cx="144" cy="216" rx="15" ry="8" fill="{shoes}" stroke="{INK}" stroke-width="3" transform="rotate(-20 144 216)"/>'
    elif pose == "jump":
        g += f'<path d="M92 196 Q78 212 90 228" stroke="{SKIN}" stroke-width="15" fill="none" stroke-linecap="round"/><ellipse cx="88" cy="232" rx="15" ry="8" fill="{shoes}" stroke="{INK}" stroke-width="3"/>'
        g += f'<path d="M108 196 Q122 212 110 228" stroke="{SKIN}" stroke-width="15" fill="none" stroke-linecap="round"/><ellipse cx="114" cy="232" rx="15" ry="8" fill="{shoes}" stroke="{INK}" stroke-width="3"/>'
    else:
        g += f'<path d="M90 196 L88 236 M110 196 L112 236" stroke="{SKIN}" stroke-width="15" stroke-linecap="round"/>'
        g += f'<ellipse cx="84" cy="242" rx="16" ry="8" fill="{shoes}" stroke="{INK}" stroke-width="3"/><ellipse cx="116" cy="242" rx="16" ry="8" fill="{shoes}" stroke="{INK}" stroke-width="3"/>'
    # bottom (shorts / skirt)
    if kind == "boy":
        g += f'<path d="M74 168 L126 168 L130 204 L104 204 L100 190 L96 204 L70 204 Z" fill="{bottom}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
    else:
        g += f'<path d="M76 166 L124 166 L140 212 L60 212 Z" fill="{bottom}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
        g += f'<path d="M66 204 L134 204" stroke="#fff" stroke-width="4" opacity=".6"/>'
    # arms (drawn before torso when behind)
    arms = {
        "stand": [("M76 128 Q62 150 64 172", (64, 174)), ("M124 128 Q138 150 136 172", (136, 174))],
        "tummy": [("M76 128 Q60 150 88 162", (90, 162)), ("M124 128 Q140 150 112 162", (110, 162))],
        "up":    [("M76 126 Q56 100 60 74", (60, 72)), ("M124 126 Q144 100 140 74", (140, 72))],
        "run":   [("M76 128 Q58 140 56 162", (56, 164)), ("M124 128 Q146 118 152 98", (152, 96))],
        "jump":  [("M76 126 Q56 100 58 74", (58, 72)), ("M124 126 Q144 100 142 74", (142, 72))],
        "hold":  [("M76 128 Q66 156 88 164", (90, 164)), ("M124 128 Q134 156 112 164", (110, 164))],
        "wave":  [("M76 128 Q62 150 64 172", (64, 174)), ("M124 126 Q148 104 146 76", (146, 74))],
        "chin":  [("M76 128 Q62 150 64 172", (64, 174)), ("M124 128 Q140 126 116 112", (114, 110))],
    }[pose]
    # torso
    g += f'<rect x="72" y="116" width="56" height="60" rx="20" fill="{shirt}" stroke="{INK}" stroke-width="3.5"/>'
    if kind == "girl":
        g += f'<path d="M86 118 Q100 132 114 118" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    else:
        g += f'<path d="M90 118 Q100 126 110 118" fill="none" stroke="{INK}" stroke-width="3"/>'
    for (d, (hx, hy)) in arms:
        g += f'<path d="{d}" stroke="{INK}" stroke-width="19" fill="none" stroke-linecap="round"/>'
        g += f'<path d="{d}" stroke="{shirt}" stroke-width="13" fill="none" stroke-linecap="round"/>'
        g += f'<circle cx="{hx}" cy="{hy}" r="9" fill="{SKIN}" stroke="{INK}" stroke-width="3"/>'
    if hold:
        g += nest(hold, 64, 128, 72)
    # head
    if kind == "girl":
        g += f'<circle cx="54" cy="72" r="20" fill="#5d3a1a" stroke="{INK}" stroke-width="3.5"/><circle cx="146" cy="72" r="20" fill="#5d3a1a" stroke="{INK}" stroke-width="3.5"/>'
        g += '<circle cx="66" cy="62" r="6" fill="#ff4081"/><circle cx="134" cy="62" r="6" fill="#ff4081"/>'
    g += f'<rect x="92" y="104" width="16" height="16" fill="{SKIN}"/>'
    g += f'<circle cx="62" cy="88" r="9" fill="{SKIN}" stroke="{INK}" stroke-width="3"/><circle cx="138" cy="88" r="9" fill="{SKIN}" stroke="{INK}" stroke-width="3"/>'
    g += f'<circle cx="100" cy="82" r="40" fill="{SKIN}" stroke="{INK}" stroke-width="3.5"/>'
    if kind == "boy":
        g += f'<path d="M60 82 C54 44 86 34 104 38 C130 36 148 56 140 82 C134 66 122 60 110 58 C112 64 108 68 102 66 C88 62 72 66 60 82 Z" fill="#4a2c17" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
    else:
        g += f'<path d="M60 86 C52 42 88 32 104 36 C128 34 150 52 140 86 C136 70 128 58 112 56 C100 66 80 62 70 64 C64 70 62 78 60 86 Z" fill="#5d3a1a" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
    g += face(mood)
    if pose == "chin":
        pass
    g += '</g>'
    s += g
    if pose == "run":
        s += f'<path d="M24 120 L46 120 M18 140 L44 140 M28 160 L48 160" stroke="#90a4ae" stroke-width="5" stroke-linecap="round"/>'
    if pose == "tummy" and mood == "hungry":
        s += f'<path d="M140 150 q8 -6 16 0 q8 6 16 0 M146 166 q8 -6 16 0 q8 6 16 0" stroke="#ef6c00" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return svg(s, 200, 260)

ITEMS["boy_hungry"] = kid("boy", "tummy", "hungry")
ITEMS["boy_full"] = kid("boy", "tummy", "happy", shirt="#66bb6a")
ITEMS["boy_run"] = kid("boy", "run", "excited", shirt="#ff7043")
ITEMS["girl_jump"] = kid("girl", "jump", "excited", shirt="#29b6f6", bottom="#ab47bc")
ITEMS["girl_hungry"] = kid("girl", "tummy", "hungry", shirt="#ffb74d", bottom="#ec407a")
ITEMS["girl_happy"] = kid("girl", "up", "excited", shirt="#ffb74d", bottom="#ec407a")
ITEMS["boy_think"] = kid("boy", "chin", "think", shirt="#26a69a")
ITEMS["girl_think"] = kid("girl", "chin", "think", shirt="#7e57c2", bottom="#26c6da")
ITEMS["boy_wave"] = kid("boy", "wave", "happy", shirt="#ffca28")
ITEMS["girl_plate"] = kid("girl", "hold", "happy", shirt="#81c784", bottom="#f06292", hold="plate_balanced")
ITEMS["boy_apple"] = kid("boy", "hold", "happy", shirt="#4fc3f7", hold="apple")

@item("chef_kid")
def _():
    s = ITEMS["girl_think"].replace("#7e57c2", "#ffffff")
    k = kid("boy", "wave", "happy", shirt="#ffffff", bottom="#546e7a")
    inner = k[k.index('<defs>'):k.rindex('</svg>')]
    b = f'<svg x="0" y="20" width="200" height="260" viewBox="0 0 200 260">{inner}</svg>'
    b += nest("chef_hat", 52, -6, 96)
    b += nest("spoon_fork", 4, 150, 46)
    return svg(b, 200, 280)

@item("baby")
def _():
    s = '<ellipse cx="100" cy="190" rx="56" ry="8" fill="rgba(0,0,0,.14)"/>'
    s += f'<ellipse cx="100" cy="158" rx="44" ry="32" fill="#fff" stroke="{INK}" stroke-width="3.5"/>'
    s += f'<path d="M62 176 L58 188 M138 176 L142 188" stroke="{SKIN}" stroke-width="16" stroke-linecap="round"/>'
    s += f'<path d="M66 136 Q48 140 46 156 M134 136 Q152 140 154 156" stroke="{SKIN}" stroke-width="14" fill="none" stroke-linecap="round"/>'
    s += f'<rect x="70" y="118" width="60" height="34" rx="14" fill="#90caf9" stroke="{INK}" stroke-width="3.5"/>'
    s += f'<circle cx="100" cy="82" r="38" fill="{SKIN}" stroke="{INK}" stroke-width="3.5"/>'
    s += f'<path d="M96 46 C92 36 102 32 106 40" stroke="#4a2c17" stroke-width="4" fill="none" stroke-linecap="round"/>'
    s += face("happy", 100, 82)
    return svg(s, 200, 200)

ITEMS["toddler"] = kid("boy", "stand", "happy", shirt="#ffd54f", bottom="#4db6ac")
ITEMS["kid_mid"] = kid("boy", "wave", "happy", shirt="#ff8a65", bottom="#5c6bc0")
ITEMS["kid_big"] = kid("boy", "up", "excited", shirt="#66bb6a", bottom="#3949ab")

# ------------------------------------------------------------------ compositions
@item("basket")
def _():
    b = nest("apple", 30, 10, 70) + nest("banana", 90, 0, 80, rot=-10) + nest("carrot", 60, -14, 64, rot=20) + nest("broccoli", 120, 20, 64) + nest("bread", 4, 40, 70)
    b += f'<path d="M14 96 L186 96 L166 186 L34 186 Z" fill="#c98b4a" {SW}/>'
    for x in range(30, 180, 22):
        b += f'<path d="M{x} 100 L{x+8} 182" stroke="#9b6532" stroke-width="4"/>'
    b += '<path d="M24 130 L178 130 M30 158 L172 158" stroke="#9b6532" stroke-width="4"/>'
    b += f'<rect x="8" y="88" width="184" height="18" rx="8" fill="#d9a05f" {SW}/>'
    return svg(b)

@item("fruits_group")
def _():
    return svg(nest("banana", 70, 30, 120, rot=-10) + nest("grapes", 0, 20, 100) + nest("orange", 40, 90, 90) + nest("apple", 110, 90, 90) + nest("strawberry", 0, 110, 70), 200, 200)

@item("veg_group")
def _():
    return svg(nest("broccoli", 0, 20, 100) + nest("carrot", 110, 0, 90, rot=15) + nest("tomato", 30, 100, 90) + nest("cucumber", 100, 90, 100), 200, 200)

@item("grain_group")
def _():
    return svg(nest("wheat", 120, 0, 80) + nest("bread", 0, 30, 130) + nest("rice", 70, 96, 110), 200, 200)

@item("dairy_group")
def _():
    return svg(nest("milk", 0, 0, 110) + nest("cheese", 90, 70, 110) + nest("yogurt", 20, 100, 90), 200, 200)

@item("protein_group")
def _():
    return svg(nest("fish", 0, 0, 120) + nest("chicken", 100, 10, 100) + nest("egg", 0, 100, 100) + nest("beans", 96, 100, 104), 200, 200)

@item("junk_group")
def _():
    return svg(nest("soda", 0, 20, 90) + nest("chips", 70, 0, 100) + nest("lollipop", 120, 90, 80) + nest("donut", 20, 110, 90), 200, 200)

@item("plate_full")
def _():
    b = nest("plate_balanced", 0, 0, 200)
    b += nest("broccoli", 104, 22, 58) + nest("carrot", 128, 40, 40, rot=40)
    b += nest("chicken", 100, 100, 64) + nest("fried_egg", 120, 120, 40)
    b += nest("rice", 32, 100, 66) + nest("apple", 34, 30, 54) + nest("grapes", 64, 40, 40)
    return svg(b)

for name, s in ITEMS.items():
    (OUT / f"{name}.svg").write_text(s, encoding="utf-8")
print(len(ITEMS), "illustrations")
