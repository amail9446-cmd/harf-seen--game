#!/usr/bin/env python3
"""Illustrations for «من أين نحصل على الغذاء؟».
Reuses the drawing kit and food items of ../kids-food/src/illus.py and adds farm, animals,
plants, journeys and people. Writes assets/svg/<name>.svg (rasterised by raster.cjs)."""
import pathlib, importlib.util, math

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("illus", HERE.parent.parent / "kids-food/src/illus.py")
K = importlib.util.module_from_spec(spec); spec.loader.exec_module(K)
svg, rg, lg, shadow, hl, nest, kid, ITEMS, INK, SW = K.svg, K.rg, K.lg, K.shadow, K.hl, K.nest, K.kid, K.ITEMS, K.INK, K.SW
OUT = HERE.parent / "assets" / "svg"; OUT.mkdir(parents=True, exist_ok=True)
NEW = []
def item(name):
    def deco(fn):
        ITEMS[name] = fn(); NEW.append(name); return fn
    return deco
def inner(name):
    s = ITEMS[name]; return s[s.index('<defs>'):s.rindex('</svg>')]

# ================================================================== animals
@item("cow")
def _():
    b = shadow(130, 190, 95, 9)
    # tail
    b += f'<path d="M212 88 C232 100 228 130 226 150" fill="none" {SW} stroke-width="5"/>'
    b += f'<path d="M226 146 C216 152 220 168 230 166 C240 164 238 150 226 146 Z" fill="#4e342e" {SW} stroke-width="3"/>'
    # back legs (behind)
    for x in (92, 176):
        b += f'<rect x="{x}" y="128" width="20" height="54" rx="8" fill="#eeeeee" {SW}/><rect x="{x}" y="170" width="20" height="14" rx="5" fill="#4e342e" {SW} stroke-width="3"/>'
    # body
    b += f'<path d="M70 92 C70 66 96 60 130 62 C170 60 214 64 216 96 C218 124 206 142 176 144 L100 144 C78 144 70 122 70 92 Z" fill="#fafafa" {SW}/>'
    b += '<path d="M120 64 C132 80 128 96 146 100 C162 104 166 82 160 64 Z" fill="#3e2723"/>'
    b += '<path d="M188 104 C200 98 212 110 206 128 C196 136 182 126 188 104 Z" fill="#3e2723"/>'
    b += '<path d="M92 112 C104 106 116 118 108 132 C98 138 88 126 92 112 Z" fill="#3e2723"/>'
    # udder
    b += f'<path d="M150 140 C150 156 176 156 176 140 Z" fill="#f8a5c2" {SW} stroke-width="3"/>'
    b += '<path d="M156 152 L156 160 M163 154 L163 162 M170 152 L170 160" stroke="#e57399" stroke-width="4" stroke-linecap="round"/>'
    # front legs
    for x in (104, 188):
        b += f'<rect x="{x}" y="132" width="20" height="54" rx="8" fill="#fafafa" {SW}/><rect x="{x}" y="174" width="20" height="14" rx="5" fill="#4e342e" {SW} stroke-width="3"/>'
    # head
    b += f'<path d="M34 50 L24 30 L42 42 Z" fill="#ffe082" {SW} stroke-width="3"/><path d="M84 50 L96 30 L76 42 Z" fill="#ffe082" {SW} stroke-width="3"/>'
    b += f'<ellipse cx="18" cy="62" rx="18" ry="9" fill="#fafafa" {SW} stroke-width="3" transform="rotate(-20 18 62)"/>'
    b += f'<ellipse cx="102" cy="62" rx="18" ry="9" fill="#fafafa" {SW} stroke-width="3" transform="rotate(20 102 62)"/>'
    b += f'<path d="M30 60 C30 36 90 36 90 60 L92 96 C92 112 28 112 28 96 Z" fill="#fafafa" {SW}/>'
    b += '<path d="M60 40 C70 40 84 46 86 62 C76 60 66 52 60 40 Z" fill="#3e2723"/>'
    b += f'<ellipse cx="60" cy="102" rx="34" ry="22" fill="#f8bbd0" {SW}/>'
    b += '<ellipse cx="48" cy="102" rx="5" ry="7" fill="#c2185b"/><ellipse cx="72" cy="102" rx="5" ry="7" fill="#c2185b"/>'
    b += f'<ellipse cx="46" cy="72" rx="5.5" ry="7" fill="{INK}"/><circle cx="48" cy="69" r="2" fill="#fff"/>'
    b += f'<ellipse cx="74" cy="72" rx="5.5" ry="7" fill="{INK}"/><circle cx="76" cy="69" r="2" fill="#fff"/>'
    b += f'<path d="M50 116 Q60 122 70 116" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    # bell
    b += f'<path d="M50 124 Q60 120 70 124 L72 138 L48 138 Z" fill="#fbc02d" {SW} stroke-width="3"/><circle cx="60" cy="140" r="3" fill="{INK}"/>'
    return svg(b, 240, 200)

@item("hen")
def _():
    b = shadow(104, 186, 56, 8)
    b += f'<path d="M88 160 L84 182 M84 182 L72 186 M84 182 L92 188 M116 160 L118 182 M118 182 L108 188 M118 182 L130 186" stroke="#f57c00" stroke-width="5" stroke-linecap="round" fill="none"/>'
    # tail feathers
    b += f'<path d="M150 92 C168 58 196 64 186 96 C200 90 198 124 172 126 Z" fill="#8d4f1f" {SW}/>'
    b += f'<path d="M158 98 C176 80 190 92 178 112" fill="none" stroke="#5d3412" stroke-width="3"/>'
    # body
    b += f'<path d="M52 92 C44 136 76 168 112 166 C152 164 176 136 164 104 C156 84 128 92 104 96 C84 98 72 80 52 92 Z" fill="url(#henG)" {SW}/>'
    # wing
    b += f'<path d="M96 116 C110 100 150 104 150 124 C150 144 122 150 104 140 C112 136 116 130 110 128 C104 126 98 124 96 116 Z" fill="#a85f25" {SW} stroke-width="3.5"/>'
    b += '<path d="M112 132 L140 126 M116 140 L142 134" stroke="#7a4317" stroke-width="3" stroke-linecap="round"/>'
    # head
    b += f'<circle cx="62" cy="70" r="28" fill="url(#henG)" {SW}/>'
    b += f'<path d="M48 46 C46 30 58 30 60 42 C60 26 74 26 72 42 C76 30 88 34 82 50 Z" fill="#e53935" {SW} stroke-width="3"/>'
    b += f'<path d="M36 70 L18 78 L36 84 Z" fill="#fbc02d" {SW} stroke-width="3"/>'
    b += f'<path d="M36 86 C30 100 46 104 44 90 Z" fill="#e53935" {SW} stroke-width="3"/>'
    b += f'<ellipse cx="56" cy="66" rx="5" ry="6.5" fill="{INK}"/><circle cx="58" cy="63" r="2" fill="#fff"/>'
    b += '<ellipse cx="70" cy="80" rx="7" ry="4" fill="#ff8a80" opacity=".6"/>'
    return svg(b, defs=rg("henG", "#f0a35e", "#c46a24", .4, .3, .9))

@item("sheep")
def _():
    b = shadow(110, 188, 70, 8)
    for x in (70, 92, 130, 152):
        b += f'<rect x="{x}" y="132" width="15" height="50" rx="6" fill="#5d4037" {SW} stroke-width="3"/>'
    puffs = [(80, 96), (104, 82), (130, 82), (154, 96), (164, 118), (148, 138), (120, 144), (92, 140), (72, 120), (118, 112)]
    for (x, y) in puffs:
        b += f'<circle cx="{x}" cy="{y}" r="26" fill="#ffffff" {SW}/>'
    for (x, y) in puffs:
        b += f'<circle cx="{x}" cy="{y}" r="23" fill="#fdfdfd"/>'
    b += '<circle cx="112" cy="104" r="40" fill="#fdfdfd"/>'
    for (x, y) in [(96, 100), (128, 96), (140, 122), (104, 124)]:
        b += f'<path d="M{x-8} {y} q8 -8 16 0" stroke="#e0e0e0" stroke-width="3" fill="none"/>'
    # head
    b += f'<ellipse cx="32" cy="84" rx="16" ry="8" fill="#5d4037" {SW} stroke-width="3" transform="rotate(25 32 84)"/>'
    b += f'<ellipse cx="54" cy="100" rx="24" ry="30" fill="#6d4c41" {SW}/>'
    for (x, y) in [(42, 72), (56, 66), (68, 74)]:
        b += f'<circle cx="{x}" cy="{y}" r="11" fill="#ffffff" {SW} stroke-width="3"/>'
    b += '<rect x="38" y="70" width="34" height="10" fill="#fff"/>'
    b += f'<ellipse cx="46" cy="96" rx="4.5" ry="6" fill="#fff"/><circle cx="46" cy="97" r="3" fill="{INK}"/>'
    b += f'<ellipse cx="64" cy="96" rx="4.5" ry="6" fill="#fff"/><circle cx="64" cy="97" r="3" fill="{INK}"/>'
    b += '<ellipse cx="55" cy="118" rx="9" ry="5" fill="#4e342e"/>'
    return svg(b)

@item("cow_head")
def _():
    s = ITEMS["cow"]; b = f'<svg x="-10" y="-6" width="320" height="267" viewBox="0 0 240 200">{inner("cow")}</svg>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 140 160" width="140" height="160"><defs><clipPath id="ch"><rect x="0" y="0" width="140" height="160"/></clipPath></defs><g clip-path="url(#ch)">{b}</g></svg>'

@item("fish_plate")
def _():
    b = nest("plate_empty", 0, 10, 200)
    b += nest("fish", 26, 36, 148)
    b += '<path d="M70 96 L84 120 M96 92 L110 118 M122 92 L136 116" stroke="#8d4a1c" stroke-width="5" stroke-linecap="round" opacity=".55"/>'
    b += f'<path d="M140 128 A20 20 0 0 1 176 128 Z" fill="#fff176" {SW} stroke-width="3"/><path d="M158 128 L158 112 M158 128 L146 116 M158 128 L170 116" stroke="#f9a825" stroke-width="2"/>'
    return svg(b)

@item("meat_milk")
def _():
    return svg(nest("meat", 0, 40, 130) + nest("milk", 110, 0, 90), 200, 200)

# ================================================================== plants
def crown(cx, cy, r, col="#4caf50", dark="#2e7d32"):
    s = ''
    for (dx, dy, rr) in [(-.55, .1, .55), (.55, .1, .55), (0, -.4, .6), (-.3, .45, .5), (.3, .45, .5), (0, .05, .7)]:
        s += f'<circle cx="{cx+dx*r}" cy="{cy+dy*r}" r="{rr*r}" fill="{col}" {SW}/>'
    for (dx, dy, rr) in [(-.55, .1, .55), (.55, .1, .55), (0, -.4, .6), (-.3, .45, .5), (.3, .45, .5), (0, .05, .7)]:
        s += f'<circle cx="{cx+dx*r}" cy="{cy+dy*r}" r="{rr*r-2.5}" fill="{col}"/>'
    s += f'<circle cx="{cx-.35*r}" cy="{cy-.45*r}" r="{.22*r}" fill="#fff" opacity=".25"/>'
    return s

@item("apple_tree")
def _():
    b = shadow(100, 232, 70, 9)
    b += f'<path d="M86 230 C90 190 88 160 80 140 L96 150 L100 126 L106 150 L122 136 C112 162 110 196 116 230 Z" fill="#8d6e63" {SW}/>'
    b += '<path d="M98 220 C98 196 100 176 102 160" stroke="#6d4c41" stroke-width="3" fill="none"/>'
    b += crown(100, 92, 78)
    for (x, y) in [(52, 92), (90, 58), (138, 80), (120, 120), (70, 128), (150, 116), (104, 96), (46, 60)]:
        b += f'<circle cx="{x}" cy="{y}" r="11" fill="#e53935" {SW} stroke-width="3"/><circle cx="{x-3}" cy="{y-4}" r="3" fill="#fff" opacity=".6"/>'
        b += f'<path d="M{x} {y-10} l3 -6" stroke="{INK}" stroke-width="2.5"/>'
    return svg(b, 200, 240)

@item("palm_tree")
def _():
    b = shadow(110, 232, 60, 8)
    b += f'<path d="M98 232 C104 180 108 130 100 70 L116 70 C124 130 122 180 122 232 Z" fill="#a1887f" {SW}/>'
    for y in range(84, 228, 14):
        b += f'<path d="M{101 + (y-70)*.04} {y} L{119 + (y-70)*.01} {y-4}" stroke="#795548" stroke-width="3"/>'
    fronds = [(-160, 70), (-130, 80), (-100, 74), (-60, 74), (-30, 80), (-5, 70), (-82, 64)]
    for ang, L in fronds:
        a = math.radians(ang); x2, y2 = 108 + L * math.cos(a), 66 + L * math.sin(a) * .8 + 30
        cx, cy = 108 + L * .55 * math.cos(a), 40 + L * .55 * math.sin(a) * .9
        b += f'<path d="M108 66 Q{cx} {cy} {x2} {y2} Q{(cx+108)/2+6} {(cy+66)/2+10} 108 66 Z" fill="#43a047" {SW} stroke-width="3"/>'
        b += f'<path d="M108 66 Q{cx} {cy} {x2} {y2}" fill="none" stroke="#2e7d32" stroke-width="2.5"/>'
    for (x0, y0) in [(84, 80), (128, 80)]:
        for i in range(9):
            x = x0 + (i % 3 - 1) * 9; y = y0 + (i // 3) * 11 + (i % 2) * 3
            b += f'<ellipse cx="{x}" cy="{y}" rx="5.5" ry="7.5" fill="#d35400" stroke="#6d2b00" stroke-width="2"/>'
    return svg(b, 200, 240)

@item("dates")
def _():
    b = shadow(100, 180, 66, 8)
    b += f'<path d="M100 30 C96 60 80 70 70 90 M100 30 C104 60 120 70 132 90 M100 30 L100 96" stroke="#c49a49" stroke-width="5" fill="none" stroke-linecap="round"/>'
    pts = [(60, 110), (84, 104), (108, 104), (132, 110), (150, 128), (72, 134), (96, 130), (120, 132), (142, 152), (84, 156), (108, 156), (56, 150)]
    for i, (x, y) in enumerate(pts):
        b += f'<ellipse cx="{x}" cy="{y}" rx="14" ry="19" fill="url(#dtG)" stroke="#4a1f00" stroke-width="3" transform="rotate({(i*23)%40-20} {x} {y})"/>'
        b += f'<ellipse cx="{x-4}" cy="{y-6}" rx="3" ry="6" fill="#fff" opacity=".45" transform="rotate(-20 {x-4} {y-6})"/>'
    return svg(b, defs=rg("dtG", "#c0571b", "#6d2600"))

def soil_box(y=112, h=78):
    return (f'<rect x="14" y="{y}" width="172" height="{h}" rx="18" fill="#8d5a3b" {SW}/>'
            f'<path d="M14 {y+16} Q100 {y-4} 186 {y+16}" fill="#6d4027" opacity=".5"/>'
            + "".join(f'<circle cx="{x}" cy="{yy}" r="3" fill="#5d3a24"/>' for x, yy in [(34, y+40), (60, y+62), (150, y+36), (168, y+60), (120, y+66), (44, y+66)]))

@item("carrot_soil")
def _():
    b = shadow(100, 194, 78, 6)
    b += f'<rect x="10" y="40" width="180" height="80" fill="#e3f2fd" opacity="0"/>'
    b += soil_box(96, 94)
    b += f'<path d="M88 104 C90 140 96 170 104 184 C110 168 116 140 114 104 Z" fill="#fb8c00" {SW}/>'
    b += '<path d="M94 124 L104 122 M96 146 L106 144 M100 164 L108 162" stroke="#e65100" stroke-width="3" stroke-linecap="round"/>'
    for (d, c) in [("M100 104 C80 80 70 60 62 40", "#43a047"), ("M102 104 C102 76 100 54 104 28", "#66bb6a"), ("M106 104 C120 80 132 62 144 44", "#43a047")]:
        b += f'<path d="{d}" stroke="{INK}" stroke-width="12" fill="none" stroke-linecap="round"/><path d="{d}" stroke="{c}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    for (x, y) in [(62, 40), (104, 28), (144, 44), (76, 64), (130, 64)]:
        b += f'<ellipse cx="{x}" cy="{y}" rx="12" ry="7" fill="#66bb6a" {SW} stroke-width="3"/>'
    return svg(b)

@item("tomato_plant")
def _():
    b = shadow(100, 232, 64, 8)
    b += f'<path d="M58 196 L142 196 L132 230 L68 230 Z" fill="#d7714a" {SW}/><rect x="52" y="186" width="96" height="16" rx="6" fill="#e5875f" {SW}/>'
    b += f'<path d="M100 190 C96 150 104 110 98 40" stroke="#2e7d32" stroke-width="8" fill="none" stroke-linecap="round"/>'
    b += f'<path d="M112 190 L112 30" stroke="#a1887f" stroke-width="5"/>'
    for (x, y, r) in [(70, 70, -30), (130, 90, 30), (66, 120, -20), (134, 140, 25), (80, 160, -15), (122, 52, 20)]:
        b += f'<path d="M100 {y+10} Q{(x+100)/2} {y-14} {x} {y} Q{(x+100)/2} {y+16} 100 {y+10} Z" fill="#4caf50" {SW} stroke-width="3"/>'
    for (x, y) in [(74, 96), (128, 112), (90, 136), (124, 166), (76, 176)]:
        b += f'<circle cx="{x}" cy="{y}" r="15" fill="url(#tpG)" {SW} stroke-width="3"/><path d="M{x-6} {y-14} l6 4 l6 -4" stroke="#2e7d32" stroke-width="3" fill="none"/><circle cx="{x-5}" cy="{y-4}" r="3.5" fill="#fff" opacity=".55"/>'
    return svg(b, 200, 240, defs=rg("tpG", "#ff6f60", "#c62828"))

@item("wheat_field")
def _():
    b = shadow(100, 190, 86, 7)
    b += f'<path d="M12 150 Q100 136 188 150 L188 186 L12 186 Z" fill="#a1683c" {SW}/>'
    for i, x in enumerate(range(26, 186, 18)):
        top = 40 + (i % 3) * 12
        b += f'<path d="M{x} 160 C{x-2} 120 {x+2} 90 {x} {top}" stroke="#c9952c" stroke-width="4" fill="none"/>'
        for k in range(4):
            y = top + 6 + k * 11
            b += f'<ellipse cx="{x-6}" cy="{y}" rx="7" ry="4" fill="#f3c25a" stroke="{INK}" stroke-width="2" transform="rotate(-35 {x-6} {y})"/>'
            b += f'<ellipse cx="{x+6}" cy="{y}" rx="7" ry="4" fill="#f3c25a" stroke="{INK}" stroke-width="2" transform="rotate(35 {x+6} {y})"/>'
    return svg(b)

@item("grains")
def _():
    b = shadow(100, 180, 70, 8)
    b += f'<path d="M30 120 Q100 210 170 120 Z" fill="#8d6e63" {SW}/><ellipse cx="100" cy="120" rx="70" ry="16" fill="#a1887f" {SW}/>'
    import random; r = random.Random(4)
    for _ in range(46):
        x = r.uniform(42, 158); y = r.uniform(98, 124) - (1 - abs(x - 100) / 60) * 26
        b += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="7" ry="4.5" fill="#e8b04b" stroke="#8a5a14" stroke-width="1.8" transform="rotate({r.randint(-60, 60)} {x:.1f} {y:.1f})"/>'
    b += nest("wheat", 120, 0, 80, rot=25)
    return svg(b)

def plant_part(focus):
    """generic plant with one part highlighted: roots / leaves / fruit / seeds"""
    b = ''
    glow = {"roots": (100, 186, 52), "leaves": (100, 104, 56), "fruit": (100, 70, 40), "seeds": (100, 70, 40)}[focus]
    b += f'<circle cx="{glow[0]}" cy="{glow[1]}" r="{glow[2]}" fill="#fff59d" opacity=".9"/>'
    b += f'<rect x="10" y="160" width="180" height="76" rx="14" fill="#8d5a3b" opacity=".85" {SW}/>'
    for d in ["M100 162 C92 184 76 196 64 222", "M100 162 C102 190 98 208 100 230", "M100 162 C110 186 126 198 138 220", "M84 190 L70 196", "M116 192 L130 198"]:
        b += f'<path d="{d}" stroke="#fff3e0" stroke-width="5" fill="none" stroke-linecap="round"/>'
    b += f'<path d="M100 162 L100 64" stroke="#2e7d32" stroke-width="8" stroke-linecap="round"/>'
    for (x, y, sgn) in [(58, 130, -1), (142, 112, 1), (60, 96, -1), (140, 148, 1)]:
        b += f'<path d="M100 {y+6} Q{(x+100)/2} {y-20} {x} {y} Q{(x+100)/2} {y+20} 100 {y+6} Z" fill="#66bb6a" {SW} stroke-width="3"/>'
    if focus == "seeds":
        for k in range(5):
            y = 30 + k * 10
            b += f'<ellipse cx="88" cy="{y}" rx="9" ry="5" fill="#f3c25a" {SW} stroke-width="2.5" transform="rotate(-35 88 {y})"/><ellipse cx="112" cy="{y}" rx="9" ry="5" fill="#f3c25a" {SW} stroke-width="2.5" transform="rotate(35 112 {y})"/>'
    else:
        b += f'<circle cx="100" cy="58" r="22" fill="#e53935" {SW}/><circle cx="93" cy="51" r="5" fill="#fff" opacity=".6"/><path d="M100 36 l4 -10" stroke="{INK}" stroke-width="3"/>'
    b += f'<circle cx="{glow[0]}" cy="{glow[1]}" r="{glow[2]}" fill="#fff59d" opacity="{.35 if focus == "roots" else 0}"/><circle cx="{glow[0]}" cy="{glow[1]}" r="{glow[2]}" fill="none" stroke="#f57f17" stroke-width="6" stroke-dasharray="12 8"/>'
    return svg(b, 200, 240)
for f in ("roots", "leaves", "fruit", "seeds"):
    ITEMS[f"part_{f}"] = plant_part(f); NEW.append(f"part_{f}")

# ================================================================== journeys
@item("planting")
def _():
    b = shadow(100, 190, 86, 7)
    b += f'<path d="M10 140 Q100 120 190 140 L190 186 L10 186 Z" fill="#8d5a3b" {SW}/>'
    for x in (40, 84, 128, 168):
        b += f'<path d="M{x} 136 L{x} 112" stroke="#43a047" stroke-width="5" stroke-linecap="round"/>'
        b += f'<path d="M{x} 118 Q{x-14} 104 {x-18} 112 Q{x-10} 122 {x} 118 Z M{x} 114 Q{x+14} 98 {x+18} 106 Q{x+10} 118 {x} 114 Z" fill="#66bb6a" {SW} stroke-width="2.5"/>'
    # watering can
    b += f'<path d="M60 40 L120 40 L116 92 L64 92 Z" fill="#29b6f6" {SW}/><path d="M120 52 L166 30 L170 38 L122 66" fill="#29b6f6" {SW} stroke-width="3"/>'
    b += f'<path d="M70 40 C70 16 110 16 110 40" fill="none" {SW} stroke-width="6"/>'
    for (x, y) in [(170, 52), (178, 66), (166, 74), (184, 84), (172, 96)]:
        b += f'<path d="M{x} {y} q-3 6 0 8 q3 -2 0 -8 Z" fill="#4fc3f7" stroke="#0288d1" stroke-width="1.5"/>'
    return svg(b)

@item("harvest")
def _():
    b = nest("wheat_field", 0, 0, 200)
    b += f'<path d="M150 70 C180 70 196 100 186 128 C176 108 160 98 140 98" fill="#cfd8dc" {SW} stroke-width="3.5"/>'
    b += f'<path d="M146 92 L110 170" stroke="#8d6e63" stroke-width="10" stroke-linecap="round"/><path d="M146 92 L110 170" stroke="{INK}" stroke-width="3" fill="none" opacity=".4"/>'
    return svg(b)

@item("windmill")
def _():
    b = shadow(100, 232, 60, 8)
    b += f'<path d="M72 232 L84 96 L116 96 L128 232 Z" fill="#ffe0b2" {SW}/><path d="M80 96 L100 70 L120 96 Z" fill="#e53935" {SW}/>'
    b += f'<path d="M90 232 L90 196 Q100 184 110 196 L110 232 Z" fill="#8d6e63" {SW} stroke-width="3"/><circle cx="100" cy="150" r="9" fill="#90caf9" {SW} stroke-width="3"/>'
    for ang in (45, 135, 225, 315):
        b += f'<g transform="rotate({ang} 100 96)"><rect x="96" y="16" width="8" height="80" fill="#8d6e63" {SW} stroke-width="2.5"/><rect x="104" y="20" width="26" height="62" fill="#fff8e1" {SW} stroke-width="3"/>'
        b += '<path d="M104 40 L130 40 M104 60 L130 60" stroke="#bcaaa4" stroke-width="2"/></g>'
    b += f'<circle cx="100" cy="96" r="9" fill="#5d4037" {SW} stroke-width="3"/>'
    return svg(b, 200, 240)

@item("flour")
def _():
    b = shadow(100, 186, 62, 8)
    b += f'<path d="M50 70 C40 110 40 160 54 180 L146 180 C160 160 160 110 150 70 Z" fill="#efe0c4" {SW}/>'
    b += f'<path d="M50 70 C70 54 130 54 150 70 C130 80 70 80 50 70 Z" fill="#fff" {SW} stroke-width="3"/>'
    b += f'<path d="M66 64 C74 40 126 40 134 64" fill="#fafafa" {SW} stroke-width="3"/>'
    b += '<path d="M60 86 C56 120 58 150 66 172" stroke="#d7c3a0" stroke-width="3" fill="none"/>'
    b += f'<rect x="62" y="104" width="76" height="46" rx="10" fill="#fff8e1" stroke="#c49a49" stroke-width="3"/>'
    b += '<text x="100" y="138" text-anchor="middle" font-family="Messiri" font-weight="700" font-size="26" fill="#8d5a14">دقيق</text>'
    b += nest("wheat", 128, 96, 60, rot=20)
    return svg(b)

@item("dough")
def _():
    b = shadow(100, 186, 76, 8)
    b += f'<path d="M24 110 Q100 200 176 110 Z" fill="#81d4fa" {SW}/><ellipse cx="100" cy="110" rx="76" ry="18" fill="#4fc3f7" {SW}/>'
    b += f'<path d="M50 112 C50 70 150 70 150 112 C130 120 70 120 50 112 Z" fill="#f6e3c1" {SW}/>'
    b += hl(80, 92, 10, 6, -10, .7)
    b += f'<rect x="20" y="30" width="160" height="22" rx="11" fill="#d7a86e" {SW} transform="rotate(-12 100 41)"/>'
    b += f'<rect x="4" y="44" width="30" height="12" rx="6" fill="#a1683c" {SW} stroke-width="3" transform="rotate(-12 100 41)"/><rect x="166" y="26" width="30" height="12" rx="6" fill="#a1683c" {SW} stroke-width="3" transform="rotate(-12 100 41)"/>'
    for (x, y) in [(40, 160), (160, 158), (150, 64)]:
        b += f'<circle cx="{x}" cy="{y}" r="4" fill="#fff" stroke="#e0e0e0" stroke-width="1"/>'
    return svg(b)

@item("milking")
def _():
    b = shadow(100, 188, 70, 8)
    b += f'<path d="M44 80 L58 176 L142 176 L156 80 Z" fill="url(#bkG)" {SW}/>'
    b += f'<ellipse cx="100" cy="80" rx="56" ry="14" fill="#fafafa" {SW}/>'
    b += '<path d="M52 110 L148 110" stroke="#90a4ae" stroke-width="4"/>'
    b += f'<path d="M44 80 C40 40 160 40 156 80" fill="none" stroke="{INK}" stroke-width="5"/>'
    for (x, y, r) in [(82, 58, 7), (100, 44, 9), (118, 60, 6), (70, 70, 5), (130, 72, 5)]:
        b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#cfd8dc" stroke-width="2"/>'
    b += '<path d="M100 10 L100 40" stroke="#fff" stroke-width="7" stroke-linecap="round"/><path d="M100 10 L100 40" stroke="#e0e0e0" stroke-width="2" stroke-dasharray="4 6"/>'
    return svg(b, defs=lg("bkG", "#eceff1", "#90a4ae", False))

@item("factory")
def _():
    b = shadow(100, 190, 92, 7)
    b += f'<rect x="132" y="30" width="22" height="70" fill="#b0bec5" {SW}/><path d="M128 30 L158 30" stroke="{INK}" stroke-width="6"/>'
    for (x, y, r) in [(150, 18, 10), (166, 8, 7), (178, 2, 5)]:
        b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#eceff1" stroke="#b0bec5" stroke-width="2"/>'
    b += f'<path d="M12 186 L12 90 L52 70 L52 90 L92 70 L92 90 L132 70 L132 90 L188 90 L188 186 Z" fill="#e3f2fd" {SW}/>'
    b += '<path d="M12 90 L188 90" stroke="#90caf9" stroke-width="4"/>'
    for x in (26, 66, 106):
        b += f'<rect x="{x}" y="104" width="26" height="22" rx="4" fill="#4fc3f7" {SW} stroke-width="3"/>'
    b += f'<rect x="80" y="140" width="40" height="46" fill="#42a5f5" {SW}/>'
    b += f'<path d="M160 100 C150 118 146 128 160 134 C174 128 170 118 160 100 Z" fill="#fff" {SW} stroke-width="3"/>'
    b += f'<rect x="138" y="150" width="40" height="26" rx="5" fill="#fff" {SW} stroke-width="2.5"/>'
    return svg(b)

@item("milk_bottles")
def _():
    b = shadow(100, 188, 82, 8)
    for i, x in enumerate((34, 70, 106, 142)):
        b += f'<path d="M{x+6} 50 L{x+6} 70 C{x-4} 80 {x-4} 92 {x-4} 100 L{x-4} 150 L{x+28} 150 L{x+28} 100 C{x+28} 92 {x+28} 80 {x+18} 70 L{x+18} 50 Z" fill="#fff" {SW} stroke-width="3.5"/>'
        b += f'<rect x="{x+4}" y="40" width="16" height="12" rx="3" fill="{["#e53935","#1e88e5","#43a047","#fb8c00"][i]}" {SW} stroke-width="3"/>'
        b += f'<rect x="{x-2}" y="104" width="28" height="22" fill="#bbdefb"/>'
        b += hl(x + 2, 90, 3, 10, 0, .9)
    b += f'<rect x="18" y="120" width="164" height="62" rx="8" fill="#ffca28" {SW}/>'
    b += '<path d="M18 140 L182 140 M18 160 L182 160" stroke="#f9a825" stroke-width="3"/>'
    return svg(b)

@item("store")
def _():
    b = shadow(100, 192, 94, 7)
    b += f'<rect x="16" y="70" width="168" height="116" fill="#fff8e1" {SW}/>'
    b += f'<rect x="40" y="22" width="120" height="34" rx="8" fill="#43a047" {SW}/>'
    b += '<text x="100" y="48" text-anchor="middle" font-family="Messiri" font-weight="700" font-size="24" fill="#fff">متجر</text>'
    for i in range(7):
        col = "#e53935" if i % 2 == 0 else "#ffffff"
        b += f'<path d="M{8+i*26} 56 L{34+i*26} 56 L{34+i*26} 84 Q{21+i*26} 96 {8+i*26} 84 Z" fill="{col}" {SW} stroke-width="3"/>'
    b += f'<rect x="28" y="102" width="86" height="64" fill="#b3e5fc" {SW} stroke-width="3"/>'
    b += '<path d="M28 126 L114 126 M28 150 L114 150" stroke="#8d6e63" stroke-width="4"/>'
    for (x, y, c) in [(40, 118, "#e53935"), (54, 118, "#fb8c00"), (68, 118, "#fdd835"), (84, 118, "#43a047"), (100, 118, "#e53935"), (44, 142, "#8d6e63"), (62, 142, "#fff"), (80, 142, "#fb8c00"), (98, 142, "#43a047")]:
        b += f'<circle cx="{x}" cy="{y}" r="6" fill="{c}" stroke="{INK}" stroke-width="1.5"/>'
    b += f'<rect x="128" y="102" width="44" height="84" fill="#8d6e63" {SW} stroke-width="3"/><circle cx="162" cy="146" r="3.5" fill="#ffd54f"/>'
    return svg(b)

@item("house")
def _():
    b = shadow(100, 192, 88, 7)
    b += f'<rect x="136" y="34" width="20" height="40" fill="#bcaaa4" {SW} stroke-width="3"/>'
    b += f'<rect x="30" y="88" width="140" height="98" fill="#fff3e0" {SW}/>'
    b += f'<path d="M14 96 L100 26 L186 96 Z" fill="#e57373" {SW}/>'
    b += f'<rect x="84" y="124" width="34" height="62" rx="4" fill="#8d6e63" {SW} stroke-width="3"/><circle cx="110" cy="158" r="3" fill="#ffd54f"/>'
    for x in (42, 134):
        b += f'<rect x="{x}" y="112" width="28" height="28" fill="#81d4fa" {SW} stroke-width="3"/><path d="M{x+14} 112 L{x+14} 140 M{x} 126 L{x+28} 126" stroke="{INK}" stroke-width="2.5"/>'
    b += f'<path d="M30 186 C40 170 56 172 60 186 Z M140 186 C146 168 166 170 170 186 Z" fill="#66bb6a" {SW} stroke-width="3"/>'
    return svg(b)

@item("barn")
def _():
    b = shadow(100, 192, 92, 7)
    b += f'<path d="M20 186 L20 90 L54 50 L146 50 L180 90 L180 186 Z" fill="#d84315" {SW}/>'
    b += f'<path d="M12 94 L52 44 L148 44 L188 94" fill="none" stroke="#fff" stroke-width="9" stroke-linejoin="round"/><path d="M12 94 L52 44 L148 44 L188 94" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round" opacity=".5"/>'
    b += f'<rect x="80" y="64" width="40" height="26" fill="#fff8e1" {SW} stroke-width="3"/>'
    b += f'<rect x="58" y="110" width="84" height="76" fill="#bf360c" stroke="#fff" stroke-width="6"/>'
    b += '<path d="M58 110 L142 186 M142 110 L58 186 M100 110 L100 186" stroke="#fff" stroke-width="5"/>'
    b += f'<path d="M14 186 C20 176 36 176 40 186 Z M166 186 C170 176 184 176 188 186 Z" fill="#7cb342" {SW} stroke-width="3"/>'
    return svg(b)

@item("crate")
def _():
    b = shadow(100, 188, 84, 8)
    b += nest("apple", 22, 44, 62) + nest("tomato", 70, 50, 56) + nest("carrot", 100, 20, 60, rot=30) + nest("apple", 120, 46, 60) + nest("lettuce", 64, 30, 60)
    b += f'<rect x="16" y="96" width="168" height="86" rx="6" fill="#d7a86e" {SW}/>'
    b += '<path d="M16 124 L184 124 M16 152 L184 152" stroke="#a1683c" stroke-width="4"/>'
    b += f'<rect x="16" y="96" width="16" height="86" fill="#c4935c" {SW} stroke-width="3"/><rect x="168" y="96" width="16" height="86" fill="#c4935c" {SW} stroke-width="3"/>'
    return svg(b)

@item("truck")
def _():
    b = shadow(120, 186, 104, 8)
    b += f'<rect x="96" y="60" width="132" height="98" rx="6" fill="#ffca28" {SW}/>'
    b += nest("crate", 104, 8, 70) + nest("crate", 166, 8, 70)
    b += f'<path d="M14 158 L14 110 L34 78 L96 78 L96 158 Z" fill="#1e88e5" {SW}/>'
    b += f'<path d="M38 86 L86 86 L86 114 L24 114 Z" fill="#b3e5fc" {SW} stroke-width="3"/>'
    b += f'<rect x="8" y="134" width="22" height="12" rx="3" fill="#fff59d" {SW} stroke-width="2.5"/>'
    b += '<text x="162" y="118" text-anchor="middle" font-family="Messiri" font-weight="700" font-size="20" fill="#5d4037">خضار وفواكه</text>'
    for x in (48, 190):
        b += f'<circle cx="{x}" cy="160" r="22" fill="#37474f" {SW}/><circle cx="{x}" cy="160" r="9" fill="#cfd8dc" {SW} stroke-width="3"/>'
    return svg(b, 240, 200)

@item("table")
def _():
    b = shadow(100, 192, 92, 7)
    b += f'<path d="M30 120 L22 190 M170 120 L178 190" stroke="#8d6e63" stroke-width="10" stroke-linecap="round"/>'
    b += f'<path d="M8 110 L192 110 L180 140 L20 140 Z" fill="#fff" {SW}/>'
    for x in range(20, 186, 20):
        b += f'<path d="M{x} 112 L{x - 2} 138" stroke="#ef9a9a" stroke-width="6"/>'
    b += nest("plate_full", 56, 40, 88) + nest("bread", 4, 62, 60) + nest("milk_glass", 146, 40, 44) + nest("dates", 140, 66, 52)
    return svg(b)

@item("calendar")
def _():
    b = shadow(100, 192, 80, 7)
    b += f'<rect x="20" y="28" width="160" height="160" rx="18" fill="#fff" {SW}/>'
    b += f'<path d="M20 46 Q20 28 38 28 L162 28 Q180 28 180 46 L180 74 L20 74 Z" fill="#e53935" {SW}/>'
    for x in (52, 100, 148):
        b += f'<rect x="{x-6}" y="12" width="12" height="30" rx="6" fill="#90a4ae" {SW} stroke-width="3"/>'
    for r in range(3):
        for c in range(5):
            x, y = 36 + c * 29, 90 + r * 30
            b += f'<rect x="{x}" y="{y}" width="20" height="20" rx="5" fill="{"#fff59d" if (r, c) == (1, 2) else "#f1f8e9"}" stroke="#c5e1a5" stroke-width="2"/>'
    return svg(b)

@item("basket_closed")
def _():
    b = shadow(100, 190, 82, 8)
    b += f'<path d="M24 96 L176 96 L160 184 L40 184 Z" fill="#c98b4a" {SW}/>'
    for x in range(40, 170, 20):
        b += f'<path d="M{x} 100 L{x + 6} 180" stroke="#9b6532" stroke-width="4"/>'
    b += '<path d="M30 128 L170 128 M34 156 L166 156" stroke="#9b6532" stroke-width="4"/>'
    b += f'<path d="M30 58 C70 28 130 28 170 58" fill="none" {SW} stroke-width="10"/><path d="M30 58 C70 28 130 28 170 58" fill="none" stroke="#b07a3f" stroke-width="5"/>'
    b += f'<path d="M14 96 Q100 64 186 96 L186 108 L14 108 Z" fill="#d9a05f" {SW}/>'
    for x in range(20, 186, 14):
        b += f'<rect x="{x}" y="96" width="7" height="12" fill="{"#e53935" if (x // 14) % 2 else "#fff"}"/>'
    b += f'<path d="M14 96 Q100 64 186 96" fill="none" {SW}/>'
    b += f'<circle cx="100" cy="88" r="10" fill="#fdd835" {SW} stroke-width="3"/>'
    return svg(b)

@item("basket_open")
def _():
    b = shadow(100, 190, 82, 8)
    b += f'<path d="M150 80 L196 20 L200 32 L160 92 Z" fill="#d9a05f" {SW} stroke-width="3"/>'
    b += f'<path d="M30 58 C70 28 130 28 170 58" fill="none" {SW} stroke-width="10"/><path d="M30 58 C70 28 130 28 170 58" fill="none" stroke="#b07a3f" stroke-width="5"/>'
    b += f'<path d="M24 96 L176 96 L160 184 L40 184 Z" fill="#c98b4a" {SW}/>'
    for x in range(40, 170, 20):
        b += f'<path d="M{x} 100 L{x + 6} 180" stroke="#9b6532" stroke-width="4"/>'
    b += '<path d="M30 128 L170 128 M34 156 L166 156" stroke="#9b6532" stroke-width="4"/>'
    b += f'<rect x="18" y="88" width="164" height="16" rx="8" fill="#d9a05f" {SW}/>'
    for (x, y) in [(40, 60), (150, 50), (100, 40)]:
        b += f'<path d="M{x} {y-10} L{x+3} {y-3} L{x+10} {y} L{x+3} {y+3} L{x} {y+10} L{x-3} {y+3} L{x-10} {y} L{x-3} {y-3} Z" fill="#ffd54f" stroke="#f9a825" stroke-width="2"/>'
    return svg(b)

@item("basket_empty")
def _():
    b = shadow(110, 150, 100, 9)
    b += f'<path d="M14 40 L206 40 L188 144 L32 144 Z" fill="#c98b4a" {SW}/>'
    for x in range(30, 200, 20):
        b += f'<path d="M{x} 44 L{x + 6} 140" stroke="#9b6532" stroke-width="4"/>'
    b += '<path d="M22 74 L198 74 M28 108 L192 108" stroke="#9b6532" stroke-width="4"/>'
    b += f'<rect x="6" y="30" width="208" height="20" rx="10" fill="#d9a05f" {SW}/>'
    return svg(b, 220, 160)

@item("leaf_badge")
def _():
    b = f'<circle cx="100" cy="100" r="86" fill="#e8f5e9" stroke="#43a047" stroke-width="8"/>'
    b += f'<path d="M58 140 C46 80 96 46 150 50 C154 108 116 150 58 140 Z" fill="#66bb6a" {SW}/>'
    b += '<path d="M58 140 C84 112 110 88 140 62 M92 112 L84 88 M110 94 L116 74 M76 126 L64 108" stroke="#2e7d32" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return svg(b)

@item("animal_badge")
def _():
    b = f'<circle cx="100" cy="100" r="86" fill="#fff3e0" stroke="#fb8c00" stroke-width="8"/>'
    b += nest("cow_head", 42, 30, 116)
    return svg(b)

@item("plants_group")
def _():
    return svg(nest("apple_tree", 0, 0, 110) + nest("palm_tree", 92, 0, 108) + nest("carrot", 14, 110, 70, rot=-10) + nest("tomato", 70, 126, 66) + nest("wheat", 128, 104, 76), 200, 200)

@item("animals_group")
def _():
    return svg(nest("cow", 0, 10, 140) + nest("sheep", 118, 30, 84) + nest("hen", 10, 110, 86) + nest("fish", 96, 120, 100), 200, 200)

@item("farm_icon")
def _():
    return svg(nest("barn", 30, 10, 140) + nest("apple_tree", 0, 60, 64) + nest("hen", 140, 130, 56) + nest("sheep", 120, 120, 40), 200, 200)

@item("thanks_food")
def _():
    return svg(nest("table", 0, 30, 200), 200, 200)

# ================================================================== people (kids dressed for the role)
def person(pose, shirt, bottom, hat, hold=None, kind="boy", extra=""):
    k = kid(kind, pose, "happy", shirt=shirt, bottom=bottom, hold=hold)
    b = f'<svg x="0" y="20" width="200" height="260" viewBox="0 0 200 260">{k[k.index("<defs>"):k.rindex("</svg>")]}</svg>'
    if hat == "straw":
        b += f'<path d="M66 62 C66 30 134 30 134 62 Z" fill="#ffd54f" {SW}/><ellipse cx="100" cy="64" rx="64" ry="13" fill="#ffe082" {SW}/><path d="M68 56 L132 56" stroke="#e53935" stroke-width="6"/>'
    elif hat == "helmet":
        b += f'<path d="M62 70 C60 26 140 26 138 70 Z" fill="#fdd835" {SW}/><rect x="54" y="64" width="92" height="10" rx="5" fill="#fbc02d" {SW} stroke-width="3"/><path d="M100 34 L100 64" stroke="#f9a825" stroke-width="5"/>'
    elif hat == "cap":
        b += f'<path d="M64 68 C62 30 138 30 136 68 Z" fill="#1e88e5" {SW}/><path d="M60 66 L22 72 Q30 60 64 60 Z" fill="#1565c0" {SW} stroke-width="3"/><circle cx="100" cy="36" r="5" fill="#fff" {SW} stroke-width="2"/>'
    b += extra
    return svg(b, 200, 280)

ITEMS["farmer"] = person("hold", "#e57373", "#1565c0", "straw", hold="wheat", extra=f'<path d="M78 140 L78 196 M122 140 L122 196" stroke="#1565c0" stroke-width="7"/>'); NEW.append("farmer")
ITEMS["worker"] = person("hold", "#ff9800", "#455a64", "helmet", hold="crate", extra='<path d="M74 150 L126 150" stroke="#fff59d" stroke-width="5" opacity=".9"/>'); NEW.append("worker")
ITEMS["driver"] = person("wave", "#90caf9", "#37474f", "cap"); NEW.append("driver")
ITEMS["seller"] = person("wave", "#ffffff", "#5d4037", None, kind="girl",
                         extra=f'<path d="M80 150 L120 150 L126 214 L74 214 Z" fill="#66bb6a" {SW} stroke-width="3"/>'); NEW.append("seller")
ITEMS["kids_thanks"] = svg(nest("girl_happy", 0, 0, 100) + nest("boy_wave", 100, 0, 100), 200, 130); NEW.append("kids_thanks")

# silhouettes for the riddle game
def silhouette(name, col="#4a3f6b"):
    s = ITEMS[name]; vb = s[s.index('viewBox="') + 9:].split('"')[0]; vw, vh = map(float, vb.split()[2:])
    f = f'<filter id="sil"><feFlood flood-color="{col}"/><feComposite in2="SourceAlpha" operator="in"/></filter>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{vw:g}" height="{vh:g}"><defs>{f}</defs><g filter="url(#sil)">{s[s.index("<defs>"):s.rindex("</svg>")]}</g></svg>'
for n in ("cow", "palm_tree", "hen", "wheat_field"):
    ITEMS[f"sil_{n}"] = silhouette(n); NEW.append(f"sil_{n}")

# ================================================================== farm scene (slide background, 16:9)
def farm_scene(with_sky_items=True):
    W, H = 1600, 900
    b = f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'
    if with_sky_items:
        b += '<circle cx="1420" cy="150" r="90" fill="#fff59d" opacity=".5"/><circle cx="1420" cy="150" r="64" fill="#ffeb3b"/>'
        for (x, y, s) in [(260, 140, 1), (700, 90, .8), (1080, 170, .7)]:
            b += f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="90" ry="34" fill="#fff"/><circle cx="-36" cy="-20" r="34" fill="#fff"/><circle cx="20" cy="-30" r="42" fill="#fff"/></g>'
    b += f'<path d="M0 560 C260 430 520 470 760 540 C1000 470 1300 420 1600 520 L1600 900 L0 900 Z" fill="#9ccc65"/>'
    b += f'<path d="M0 640 C300 560 640 600 900 650 C1160 600 1400 570 1600 620 L1600 900 L0 900 Z" fill="#7cb342"/>'
    b += f'<path d="M0 740 C400 690 1100 700 1600 740 L1600 900 L0 900 Z" fill="#689f38"/>'
    for i in range(9):
        b += f'<path d="M{980 + i*60} 900 C{1040 + i*50} 780 {1120 + i*40} 700 {1180 + i*36} 650" stroke="#c5e1a5" stroke-width="6" fill="none" opacity=".5"/>'
    # fence
    for x in range(20, 620, 50):
        b += f'<rect x="{x}" y="660" width="16" height="80" rx="4" fill="#d7ccc8" stroke="#8d6e63" stroke-width="3"/>'
    b += '<rect x="10" y="680" width="620" height="12" fill="#d7ccc8" stroke="#8d6e63" stroke-width="3"/><rect x="10" y="712" width="620" height="12" fill="#d7ccc8" stroke="#8d6e63" stroke-width="3"/>'
    for (x, y) in [(120, 820), (420, 860), (760, 800), (1300, 860), (1500, 790)]:
        b += f'<g fill="#fff"><circle cx="{x}" cy="{y}" r="6"/><circle cx="{x+12}" cy="{y-4}" r="6"/><circle cx="{x+8}" cy="{y+8}" r="6"/></g><circle cx="{x+7}" cy="{y+2}" r="5" fill="#fdd835"/>'
    return svg(b, W, H, defs=lg("sky", "#81d4fa", "#e1f5fe"))
ITEMS["scene_farm"] = farm_scene(); NEW.append("scene_farm")

NEED = set(NEW) | {"apple", "egg", "milk", "carrot", "bread", "tomato", "lettuce", "wheat", "fish", "meat", "milk_glass", "star", "cross", "check",
                   "basket", "plate_full", "girl_happy", "boy_wave", "girl_think", "boy_think", "girl_jump", "boy_apple", "chef_kid", "water"}
for name in sorted(NEED):
    (OUT / f"{name}.svg").write_text(ITEMS[name], encoding="utf-8")
print(len(NEED), "illustrations")
