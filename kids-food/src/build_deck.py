#!/usr/bin/env python3
"""Build «ما هو الغذاء؟ وما أهميته؟» — interactive kindergarten PowerPoint (14 slides).
Images: assets/png (drawn illustrations).  Sounds: assets/snd (embedded, played by animations).
Animations / triggers are written as native PowerPoint timing XML."""
import pathlib, random
from PIL import Image, ImageDraw, ImageFilter
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR
from pptx.opc.package import Part
from pptx.opc.packuri import PackURI
from pptx.oxml import parse_xml
from pptx.oxml.ns import qn

ROOT = pathlib.Path(__file__).resolve().parent.parent
PNG, SND, BG = ROOT / "assets/png", ROOT / "assets/snd", ROOT / "assets/bg"
BG.mkdir(exist_ok=True)
import os
BASIC = os.environ.get("BASIC") == "1"   # basic build: no sounds
OUT = ROOT / ("food-lesson-basic.pptx" if BASIC else "food-lesson.pptx")
FONT = "Arial"
TEACHER = "إعداد المعلمة: زينه القرني"

# ---------------------------------------------------------------- colours
C = dict(green="2E7D32", leaf="43A047", lime="8BC34A", orange="FB8C00", tomato="E53935", berry="D81B60",
         grape="7B1FA2", sun="FDD835", sky="0288D1", ink="3B2F2F", white="FFFFFF", cream="FFFDF7",
         mint="E8F5E9", peach="FFF3E0", lemon="FFFDE7", pink="FCE4EC", sky_l="E1F5FE", lav="F3E5F5")
rgb = lambda h: RGBColor.from_string(h)

# ---------------------------------------------------------------- backgrounds
def make_bg(name, base, blobs, seed):
    W, H = 1920, 1080
    r = random.Random(seed)
    im = Image.new("RGB", (W, H), base)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    for (x, y, rad, col, a) in blobs:
        d.ellipse([x - rad, y - rad, x + rad, y + rad], fill=col + (a,))
    layer = layer.filter(ImageFilter.GaussianBlur(6))
    im.paste(layer, (0, 0), layer)
    dots = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(dots)
    for _ in range(70):
        x, y, s = r.randint(0, W), r.randint(0, H), r.randint(5, 13)
        col = r.choice([(255, 255, 255), (255, 214, 102), (129, 199, 132), (255, 138, 101)])
        dd.ellipse([x, y, x + s, y + s], fill=col + (90,))
    im.paste(dots, (0, 0), dots)
    p = BG / f"{name}.png"; im.save(p); return p

def h2t(h): return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
BGS = {
    "cover": make_bg("cover", h2t("2E7D32"), [(150, 120, 260, h2t("66BB6A"), 160), (1800, 980, 330, h2t("1B5E20"), 200), (1750, 140, 180, h2t("FDD835"), 70), (200, 1000, 200, h2t("FB8C00"), 80), (960, 540, 520, h2t("388E3C"), 120)], 1),
    "mint": make_bg("mint", h2t("F1F8E9"), [(-40, -60, 330, h2t("C5E1A5"), 170), (1980, 1120, 380, h2t("FFE0B2"), 170), (1880, -40, 200, h2t("FFF59D"), 140)], 2),
    "peach": make_bg("peach", h2t("FFF8F0"), [(1960, -40, 340, h2t("FFCC80"), 160), (-40, 1100, 360, h2t("C8E6C9"), 170), (60, 60, 160, h2t("F8BBD0"), 120)], 3),
    "sky": make_bg("sky", h2t("F1F9FE"), [(-60, 1100, 380, h2t("B3E5FC"), 170), (1960, 60, 300, h2t("C5E1A5"), 160), (1500, 1120, 200, h2t("FFE082"), 140)], 4),
    "lemon": make_bg("lemon", h2t("FFFDF2"), [(1960, 1100, 380, h2t("FFF59D"), 190), (-60, -60, 320, h2t("FFAB91"), 130), (120, 1060, 180, h2t("B2DFDB"), 140)], 5),
    "pink": make_bg("pink", h2t("FFF7FA"), [(-60, 540, 320, h2t("F8BBD0"), 150), (1980, 1000, 340, h2t("D1C4E9"), 150), (1800, -40, 200, h2t("FFE0B2"), 140)], 6),
    "lav": make_bg("lav", h2t("F8F5FC"), [(1960, 540, 330, h2t("D1C4E9"), 150), (-40, -40, 300, h2t("B2EBF2"), 150), (300, 1120, 260, h2t("FFF59D"), 150)], 7),
}

# ---------------------------------------------------------------- presentation
prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]
core = prs.core_properties
core.title = "ما هو الغذاء؟ وما أهميته؟"; core.author = "زينه القرني"; core.subject = "وحدة الغذاء - رياض الأطفال"; core.language = "ar-SA"

# sound parts (shared by every slide)
RT_AUDIO = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/audio"
SOUND_PARTS = {n: Part(PackURI(f"/ppt/media/snd_{n}.wav"), "audio/wav", prs.part.package, (SND / f"{n}.wav").read_bytes())
               for n in ["applause", "correct", "tada", "tryagain", "pop", "magic"]}

# ---------------------------------------------------------------- shape helpers
def _rtl_run(run, size, color, bold):
    f = run.font; f.size = Pt(size); f.bold = bold; f.color.rgb = rgb(color); f.name = FONT
    rPr = run._r.get_or_add_rPr(); rPr.set("lang", "ar-SA")
    cs = rPr.find(qn("a:cs"))
    if cs is None:
        cs = rPr.makeelement(qn("a:cs"), {}); rPr.append(cs)
    cs.set("typeface", FONT)

def set_text(shape, parts, size=28, color=C["ink"], bold=True, align="ctr", anchor=MSO_ANCHOR.MIDDLE, margin=0.08, spacing=None):
    """parts: str  |  list of lines; each line = str or list of (text, color, bold)"""
    tf = shape.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    for side in ("left", "right", "top", "bottom"):
        setattr(tf, f"margin_{side}", Inches(margin))
    bodyPr = tf._txBody.find(qn("a:bodyPr")); bodyPr.set("rtlCol", "1")
    for el in bodyPr.findall(qn("a:spAutoFit")) + bodyPr.findall(qn("a:normAutofit")):
        bodyPr.remove(el)
    lines = parts if isinstance(parts, list) else [parts]
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        pPr = p._p.get_or_add_pPr(); pPr.set("algn", align); pPr.set("rtl", "1")
        if spacing: p.line_spacing = spacing
        runs = [(line, color, bold)] if isinstance(line, str) else line
        for (t, c, b) in runs:
            r = p.add_run(); r.text = t; _rtl_run(r, size if not isinstance(c, tuple) else c[1], c if not isinstance(c, tuple) else c[0], b)
    return shape

def shadowize(shape, blur=8, dist=3, alpha=28):
    spPr = shape._element.spPr
    spPr.append(parse_xml(f'<a:effectLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:outerShdw blurRad="{blur*12700}" dist="{dist*12700}" dir="5400000" algn="t" rotWithShape="0"><a:srgbClr val="000000"><a:alpha val="{alpha*1000}"/></a:srgbClr></a:outerShdw></a:effectLst>'))

def box(slide, x, y, w, h, fill=None, line=None, lw=3, kind=MSO_SHAPE.ROUNDED_RECTANGLE, radius=.25, shadow=True, name=None, adj=None):
    s = slide.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    if kind == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = radius
    if adj:
        for i, v in enumerate(adj): s.adjustments[i] = v
    if fill: s.fill.solid(); s.fill.fore_color.rgb = rgb(fill)
    else: s.fill.background()
    if line: s.line.color.rgb = rgb(line); s.line.width = Pt(lw)
    else: s.line.fill.background()
    if shadow: shadowize(s)
    if name: s.name = name
    return s

def text(slide, parts, x, y, w, h, size=28, color=C["ink"], fill=None, line=None, bold=True, align="ctr", kind=MSO_SHAPE.ROUNDED_RECTANGLE, radius=.25, shadow=None, name=None, adj=None, lw=3, anchor=MSO_ANCHOR.MIDDLE, spacing=None):
    if shadow is None: shadow = fill is not None
    if fill is None and line is None and kind == MSO_SHAPE.ROUNDED_RECTANGLE:
        s = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        if name: s.name = name
    else:
        s = box(slide, x, y, w, h, fill, line, lw, kind, radius, shadow, name, adj)
    return set_text(s, parts, size, color, bold, align, anchor, spacing=spacing)

def pic(slide, name, x, y, h=None, w=None, alt=None, sname=None, center=False):
    p = PNG / f"{name}.png"
    iw, ih = Image.open(p).size
    if h is None: h = w * ih / iw
    if w is None: w = h * iw / ih
    if center: x, y = x - w / 2, y - h / 2
    s = slide.shapes.add_picture(str(p), Inches(x), Inches(y), Inches(w), Inches(h))
    s.name = sname or name
    s._element.nvPicPr.cNvPr.set("descr", alt or name)
    return s

def title(slide, t, color=C["green"], fill=C["white"]):
    return text(slide, t, 2.9, 0.3, 7.55, 0.95, size=40, color=color, fill=fill, line=None, radius=.5, name="العنوان")

def background(slide, key):
    slide.shapes.add_picture(str(BGS[key]), 0, 0, prs.slide_width, prs.slide_height).name = "الخلفية"

def notes(slide, t): slide.notes_slide.notes_text_frame.text = t

# ---------------------------------------------------------------- animation (timing XML)
class Anim:
    """main: list of click-groups; group = list of steps (kind, shape, delay_ms[, sound]).
       auto=True on a group -> plays on slide start.  triggers: list of (trigger_shape, steps)."""
    def __init__(self, slide):
        self.slide, self.main, self.triggers, self.nid, self.build = slide, [], [], 2, set()
        self.snd_rids = {}
    def click(self, *steps, auto=False): self.main.append((auto, steps)); return self
    def on(self, trig, *steps): self.triggers.append((trig, steps)); return self
    def _id(self): self.nid += 1; return self.nid
    def _rid(self, snd):
        if snd not in self.snd_rids:
            self.snd_rids[snd] = self.slide.part.relate_to(SOUND_PARTS[snd], RT_AUDIO)
        return self.snd_rids[snd]

    def _tgt(self, spid): return f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
    def _set(self, spid, val, delay=0):
        return (f'<p:set><p:cBhvr><p:cTn id="{self._id()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="{delay}"/></p:stCondLst></p:cTn>'
                f'{self._tgt(spid)}<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="{val}"/></p:to></p:set>')
    def _anim(self, spid, attr, v0, v1, dur):
        return (f'<p:anim calcmode="lin" valueType="num"><p:cBhvr additive="base"><p:cTn id="{self._id()}" dur="{dur}" fill="hold"/>{self._tgt(spid)}'
                f'<p:attrNameLst><p:attrName>{attr}</p:attrName></p:attrNameLst></p:cBhvr><p:tavLst><p:tav tm="0"><p:val><p:strVal val="{v0}"/></p:val></p:tav>'
                f'<p:tav tm="100000"><p:val><p:strVal val="{v1}"/></p:val></p:tav></p:tavLst></p:anim>')
    def _fade(self, spid, dur, tr="in"):
        return f'<p:animEffect transition="{tr}" filter="fade"><p:cBhvr><p:cTn id="{self._id()}" dur="{dur}"/>{self._tgt(spid)}</p:cBhvr></p:animEffect>'

    def effect(self, kind, shape, delay, node, snd=None):
        spid = shape.shape_id
        if not shape.shape_type == 13:  # not a picture -> build list entry for text shapes
            self.build.add(spid)
        cid = self._id()
        if kind == "fade":   pid, cls, sub, body = 10, "entr", 0, self._set(spid, "visible") + self._fade(spid, 600)
        elif kind == "zoom": pid, cls, sub, body = 53, "entr", 16, self._set(spid, "visible") + self._anim(spid, "ppt_w", "0", "#ppt_w", 500) + self._anim(spid, "ppt_h", "0", "#ppt_h", 500) + self._fade(spid, 500)
        elif kind == "up":   pid, cls, sub, body = 2, "entr", 4, self._set(spid, "visible") + self._anim(spid, "ppt_x", "#ppt_x", "#ppt_x", 700) + self._anim(spid, "ppt_y", "1+#ppt_h/2", "#ppt_y", 700)
        elif kind == "right":pid, cls, sub, body = 2, "entr", 2, self._set(spid, "visible") + self._anim(spid, "ppt_x", "1+#ppt_w/2", "#ppt_x", 700) + self._anim(spid, "ppt_y", "#ppt_y", "#ppt_y", 700)
        elif kind == "out":  pid, cls, sub, body = 10, "exit", 0, self._fade(spid, 400, "out") + self._set(spid, "hidden", 399)
        elif kind == "pulse":
            pid, cls, sub = 6, "emph", 0
            body = (f'<p:animScale><p:cBhvr><p:cTn id="{self._id()}" dur="250" autoRev="1" fill="hold"/>{self._tgt(spid)}</p:cBhvr>'
                    f'<p:by x="125000" y="125000"/></p:animScale>')
        else: raise ValueError(kind)
        sub_tn = ""
        if snd and not BASIC:
            rid = self._rid(snd)
            sub_tn = (f'<p:subTnLst><p:audio><p:cMediaNode vol="80000"><p:cTn id="{self._id()}" display="0" masterRel="sameClick"><p:stCondLst><p:cond evt="begin" delay="0"><p:tn val="{cid}"/></p:cond></p:stCondLst>'
                      f'<p:endCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:endCondLst></p:cTn>'
                      f'<p:tgtEl><p:sndTgt r:embed="{rid}" name="{snd}.wav"/></p:tgtEl></p:cMediaNode></p:audio></p:subTnLst>')
        return (f'<p:par><p:cTn id="{cid}" presetID="{pid}" presetClass="{cls}" presetSubtype="{sub}" fill="hold" grpId="0" nodeType="{node}">'
                f'<p:stCondLst><p:cond delay="{delay}"/></p:stCondLst><p:childTnLst>{body}</p:childTnLst>{sub_tn}</p:cTn></p:par>')

    def _group(self, steps, first_node):
        inner = ""
        for i, st in enumerate(steps):
            kind, shape, delay = st[:3]; snd = st[3] if len(st) > 3 else None
            inner += self.effect(kind, shape, delay, first_node if i == 0 else "withEffect", snd)
        return f'<p:par><p:cTn id="{self._id()}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{inner}</p:childTnLst></p:cTn></p:par>'

    def write(self):
        if not self.main and not self.triggers: return
        parts = []
        if self.main:
            clicks = ""
            for auto, steps in self.main:
                cid = self._id()
                cond = '<p:cond delay="indefinite"/>' + ('<p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond>' if auto else "")
                clicks += (f'<p:par><p:cTn id="{cid}" fill="hold"><p:stCondLst>{cond}</p:stCondLst><p:childTnLst>'
                           f'{self._group(steps, "afterEffect" if auto else "clickEffect")}</p:childTnLst></p:cTn></p:par>')
            parts.append(f'<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{clicks}</p:childTnLst></p:cTn>'
                         '<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
                         '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>')
        for trig, steps in self.triggers:
            t = trig.shape_id
            cond = f'<p:cond evt="onClick" delay="0"><p:tgtEl><p:spTgt spid="{t}"/></p:tgtEl></p:cond>'
            parts.append(f'<p:seq concurrent="1" nextAc="seek"><p:cTn id="{self._id()}" restart="whenNotActive" fill="hold" evtFilter="cancelBubble" nodeType="interactiveSeq">'
                         f'<p:stCondLst>{cond}</p:stCondLst><p:endSync evt="end" delay="0"><p:rtn val="all"/></p:endSync><p:childTnLst>'
                         f'<p:par><p:cTn id="{self._id()}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{self._group(steps, "clickEffect")}</p:childTnLst></p:cTn></p:par>'
                         f'</p:childTnLst></p:cTn><p:nextCondLst>{cond}</p:nextCondLst></p:seq>')
        bld = "".join(f'<p:bldP spid="{s}" grpId="0" animBg="1"/>' for s in sorted(self.build))
        xml = ('<p:timing xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
               f'<p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>{"".join(parts)}</p:childTnLst></p:cTn></p:par></p:tnLst>'
               + (f'<p:bldLst>{bld}</p:bldLst>' if bld else '') + '</p:timing>')
        sld = self.slide._element
        old = sld.find(qn("p:timing"))
        if old is not None: sld.remove(old)
        # p:timing goes after p:clrMapOvr / p:transition, before p:extLst
        ext = sld.find(qn("p:extLst"))
        node = parse_xml(xml)
        if ext is not None: ext.addprevious(node)
        else: sld.append(node)

def transition(slide, kind="fade"):
    xml = {"fade": '<p:fade/>', "push": '<p:push dir="l"/>', "wipe": '<p:wipe dir="l"/>', "zoom": '<p:zoom/>', "cover": '<p:cover dir="l"/>'}[kind]
    node = parse_xml(f'<p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" spd="med">{xml}</p:transition>')
    slide._element.find(qn("p:clrMapOvr")).addnext(node) if slide._element.find(qn("p:clrMapOvr")) is not None else slide._element.insert(2, node)

SLIDES, NAV = [], []
def new_slide(bgkey, trans="fade"):
    s = prs.slides.add_slide(BLANK); background(s, bgkey); SLIDES.append(s); s._trans = trans; return s

def nav(slide, idx, light=False):
    """navigation buttons (hyperlinks): التالي (left) / السابق (right) / الرئيسية"""
    fg = C["white"]
    items = []
    if idx < 13: items.append(("التالي ◀", 0.35, C["orange"], idx + 1))
    if idx > 0: items.append(("▶ السابق", 11.43, C["leaf"], idx - 1))
    if idx > 0: items.append(("الرئيسية", 5.89, C["sky"], 0))
    for (t, x, col, target) in items:
        b = text(slide, t, x, 6.83, 1.55, 0.5, size=16, color=fg, fill=col, radius=.5, name=f"زر {t}")
        NAV.append((b, target))

def bubble(slide, t, x, y, w, h, size=28, fill=C["white"], line=C["orange"], color=C["ink"], tail=(-0.3, 0.85), name="سؤال"):
    return text(slide, t, x, y, w, h, size=size, fill=fill, line=line, color=color, kind=MSO_SHAPE.ROUNDED_RECTANGULAR_CALLOUT, adj=list(tail) + [0.16667], name=name)

def icon_card(slide, img, label, x, y, w, h, fill=C["white"], line=C["leaf"], size=22, imgh=None, name=None, color=C["ink"]):
    """card with picture on top and a label under it -> returns (card, picture, label)"""
    card = box(slide, x, y, w, h, fill=fill, line=line, lw=3, radius=.15, name=name or f"بطاقة {label}")
    imgh = imgh or h * .62
    p = pic(slide, img, x + w / 2, y + .12 + imgh / 2, h=imgh, center=True, alt=label, sname=f"صورة {label}")
    if p.width > Inches(w - .2):
        r = (w - .2) / (p.width / 914400); p.width = Inches(w - .2); p.height = int(p.height * r); p.left = Inches(x + .1)
    lab = text(slide, label, x + .05, y + h - (h - imgh) + .05, w - .1, h - imgh - .15, size=size, color=color, name=f"نص {label}")
    return card, p, lab

# ================================================================= SLIDE 1 — cover
s = new_slide("cover", "zoom"); a = Anim(s)
card = box(s, 3.3, 1.45, 6.75, 3.35, fill=C["white"], radius=.18, name="بطاقة العنوان")
t1 = text(s, [[("ما هو ", C["green"], True), ("الغذاء", C["orange"], True), ("؟", C["green"], True)], [("وما أهميته؟", C["tomato"], True)]], 3.45, 1.6, 6.45, 3.05, size=60, spacing=1.05, name="عنوان الدرس")
unit = text(s, "الوحدة: الغذاء", 4.9, 5.05, 3.55, 0.6, size=24, color=C["green"], fill=C["sun"], radius=.5, name="الوحدة")
who = text(s, TEACHER, 3.9, 5.8, 5.55, 0.62, size=26, color=C["white"], fill=C["orange"], radius=.5, name="المعلمة")
foods = [("apple", .45, .35, 1.5), ("banana", 1.95, .5, 1.3), ("carrot", .45, 2.2, 1.5), ("milk", 1.85, 2.05, 1.3), ("bread", .3, 4.0, 1.55),
         ("orange", 11.4, .35, 1.4), ("broccoli", 10.0, .45, 1.4), ("fish", 11.2, 2.3, 1.6), ("egg", 10.1, 2.25, 1.15), ("grapes", 11.5, 4.0, 1.4)]
fs = [pic(s, n, x, y, h=h, alt=n) for (n, x, y, h) in foods]
girl = pic(s, "girl_happy", 1.85, 4.05, h=3.25, alt="طفلة سعيدة")
boy = pic(s, "boy_wave", 10.1, 4.05, h=3.25, alt="طفل يلوّح")
start = text(s, "هيا نبدأ ◀", 5.65, 6.6, 2.05, 0.62, size=22, color=C["white"], fill=C["tomato"], radius=.5, name="زر ابدأ")
NAV.append((start, 1))
a.click(("zoom", card, 0, "magic"), ("zoom", t1, 0), *[("zoom", f, 300 + i * 120) for i, f in enumerate(fs)],
        ("up", girl, 900), ("up", boy, 1000), ("fade", unit, 1500), ("fade", who, 1700), ("zoom", start, 2100), auto=True)
a.write()
notes(s, "الغلاف: ترحيب بالأطفال. تظهر الأطعمة تلقائيًا. اسألي: ماذا ترون حول العنوان؟ ثم اضغطي «هيا نبدأ».")

# ================================================================= SLIDE 2 — surprise box
s = new_slide("peach", "push"); a = Anim(s)
title(s, "صندوق المفاجآت!", C["berry"])
gift = pic(s, "gift_closed", 3.0, 3.2, h=3.0, alt="صندوق مفاجآت مغلق", sname="الصندوق المغلق")
hint = bubble(s, "انقروا على الصندوق!", 0.45, 4.3, 2.4, 1.0, size=22, line=C["berry"], tail=(0.75, 0.2), name="تلميح")
opened = pic(s, "gift_open", 3.0, 3.2, h=3.0, alt="صندوق مفاجآت مفتوح", sname="الصندوق المفتوح")
items = [("apple", "تفاحة", .45, 1.55), ("bread", "خبز", 2.3, 1.45), ("milk", "حليب", 4.15, 1.4), ("carrot", "جزر", 6.0, 1.55)]
ip, il = [], []
for n, lab, x, y in items:
    ip.append(pic(s, n, x, y, h=1.45, alt=lab, sname=f"صورة {lab}"))
    il.append(text(s, lab, x - .05, y + 1.45, 1.55, 0.5, size=22, color=C["white"], fill=C["orange"], radius=.5, name=f"اسم {lab}"))
qs = ["ماذا تشاهدون؟", "ماذا نسمي هذه الأشياء؟", "لماذا نحتاج إليها؟"]
qb = [bubble(s, q, 8.35, 1.55 + i * 1.6, 4.45, 1.05, size=28, line=C["berry"], tail=(-0.62, 0.3), name=f"سؤال {i+1}") for i, q in enumerate(qs)]
ans = text(s, "نسميها: غذاء", 9.6, 5.95, 2.7, 0.55, size=22, color=C["white"], fill=C["leaf"], radius=.5, name="إجابة: غذاء")
a.click(("pulse", hint, 0), auto=True)
a.on(gift, ("out", gift, 0, "magic"), ("out", hint, 0), ("zoom", opened, 100),
     *[x for i in range(4) for x in (("up", ip[i], 400 + i * 350, "pop" if i else None), ("fade", il[i], 700 + i * 350))])
for i, q in enumerate(qb):
    a.click(("zoom", q, 0, "pop"))
    if i == 1: a.click(("zoom", ans, 0, "correct"))
a.write()
notes(s, "التهيئة: أحضري دمية وقولي بصوتها: «أنا جائعة وليس لدي طاقة للعب معكم، هل تستطيعون مساعدتي؟» استمعي لاقتراحات الأطفال لمعرفة خبراتهم السابقة.\n"
         "اضغطي على الصندوق ليُفتح وتظهر التفاحة والخبز والحليب والجزر، ثم اضغطي في أي مكان آخر لإظهار الأسئلة واحدًا تلو الآخر.")

# ================================================================= SLIDE 3 — inquiry: hungry child
s = new_slide("lemon", "push"); a = Anim(s)
title(s, "لماذا يشعر الطفل بالجوع؟", C["orange"])
kidp = pic(s, "girl_hungry", 9.35, 1.45, h=5.0, alt="طفلة تشعر بالجوع")
bat = pic(s, "battery1", 11.55, 1.5, h=0.85, alt="طاقة منخفضة")
growl = text(s, "قرقرة… قرقرة!", 9.05, 6.3, 3.4, 0.5, size=18, color=C["orange"], name="صوت البطن")
QA = [("لماذا يشعر الطفل بالجوع؟", "لأن جسمه يحتاج إلى الطعام."), ("ماذا يحتاج جسمه؟", "يحتاج إلى الغذاء والماء."), ("ماذا يحدث لو لم نتناول الغذاء؟", "نشعر بالتعب ولا نستطيع اللعب.")]
for i, (q, an) in enumerate(QA):
    y = 1.5 + i * 1.75
    qq = text(s, q, 2.4, y, 6.6, 0.8, size=28, color=C["white"], fill=C["orange"], radius=.5, name=f"سؤال {i+1}")
    aa = text(s, an, 0.6, y + 0.85, 6.6, 0.72, size=24, color=C["green"], fill=C["white"], line=C["leaf"], radius=.5, name=f"إجابة {i+1}")
    a.click(("right", qq, 0, "pop")); a.click(("zoom", aa, 0, "correct"))
a.click(("pulse", bat, 0), ("fade", growl, 0), auto=True)
a.main.insert(0, a.main.pop())  # play the auto group first
a.write()
notes(s, "اسألي الأطفال أولًا ودعيهم يجيبون، ثم اضغطي لإظهار الإجابة. لاحظوا البطارية الحمراء: لا توجد طاقة!")

# ================================================================= SLIDE 4 — what is food
s = new_slide("mint", "wipe"); a = Anim(s)
title(s, "ما هو الغذاء؟", C["green"])
basket = pic(s, "basket", 9.6, 1.45, h=2.45, alt="سلة أطعمة")
water = pic(s, "water", 11.75, 2.0, h=1.75, alt="كوب ماء")
think = bubble(s, "فكّروا… ما هو الغذاء؟", 0.7, 1.75, 4.6, 0.95, size=28, line=C["leaf"], tail=(0.6, 0.4), name="سؤال التفكير")
G, O, T = C["green"], C["orange"], C["tomato"]
defin = text(s, [[("الغذاء ", G, True), ("هو ما نتناوله من ", C["ink"], True), ("أطعمة ومشروبات", O, True), (" يحتاج إليها جسمنا", C["ink"], True)],
                 [("لـ", C["ink"], True), ("النمو", T, True), (" و", C["ink"], True), ("الصحة", C["sky"], True), (" والحصول على ", C["ink"], True), ("الطاقة", C["grape"], True), (".", C["ink"], True)]],
             0.7, 1.55, 8.65, 2.2, size=30, fill=C["white"], line=C["leaf"], radius=.15, spacing=1.15, name="تعريف الغذاء")
cards = []
for i, (img, lab, col) in enumerate([("kid_big", "النمو", C["tomato"]), ("heart_shield", "الصحة", C["sky"]), ("battery3", "الطاقة", C["grape"])]):
    cards.append(icon_card(s, img, lab, 8.95 - i * 4.0, 4.1, 3.4, 2.55, line=col, size=30, color=col))
a.click(("pulse", think, 0), auto=True)
a.click(("out", think, 0), ("zoom", defin, 200, "correct"))
for c in cards: a.click(("zoom", c[0], 0, "pop"), ("zoom", c[1], 150), ("fade", c[2], 300))
a.write()
notes(s, "اسألي: ما هو الغذاء في رأيكم؟ استمعي للإجابات، ثم اضغطي لإظهار التعريف. اضغطي ثلاث مرات لإظهار: النمو، الصحة، الطاقة.")

# ================================================================= SLIDE 5 — why we need food
s = new_slide("sky", "push"); a = Anim(s)
title(s, "لماذا نحتاج إلى الغذاء؟", C["sky"])
center = pic(s, "girl_plate", 6.67, 4.25, h=4.4, alt="طفلة تحمل طبقًا صحيًا", center=True)
reasons = [("kid_big", "يساعدنا على النمو", 8.75, 1.55), ("battery3", "يمنحنا الطاقة", 8.75, 3.3), ("bone", "يبني العضلات والعظام", 8.75, 5.05),
           ("heart_shield", "يدعم صحة الجسم ومناعته", 0.55, 2.2), ("book_brain", "يساعدنا على اللعب والتعلم والتركيز", 0.55, 4.25)]
cols = [C["tomato"], C["grape"], C["orange"], C["sky"], C["leaf"]]
for i, (img, lab, x, y) in enumerate(reasons):
    w = 4.05; h = 1.45 if i < 3 else 1.75
    c = box(s, x, y, w, h, fill=C["white"], line=cols[i], lw=3.5, radius=.3, name=f"سبب {i+1}")
    circ = box(s, x + w - 1.3, y + (h - 1.15) / 2, 1.15, 1.15, fill=C["cream"], line=cols[i], lw=2.5, kind=MSO_SHAPE.OVAL, shadow=False, name=f"دائرة {i+1}")
    ic = pic(s, img, x + w - .725, y + h / 2, h=.85, center=True, alt=lab, sname=f"أيقونة {i+1}")
    tx = text(s, lab, x + .1, y + .05, w - 1.5, h - .1, size=22, color=cols[i], align="r", name=f"نص {i+1}")
    a.click(("zoom", c, 0, "pop"), ("zoom", circ, 100), ("zoom", ic, 200), ("fade", tx, 300))
a.write()
notes(s, "قبل كل نقرة اسألي: ماذا يفعل الغذاء لأجسامنا أيضًا؟ ثم اضغطي لإظهار الإجابة التالية.")

# ================================================================= SLIDE 6 — energy
s = new_slide("peach", "wipe"); a = Anim(s)
title(s, "الغذاء يمنحنا الطاقة", C["orange"])
runb = pic(s, "boy_run", 0.4, 1.7, h=4.7, alt="طفل يجري")
jump = pic(s, "girl_jump", 3.25, 1.45, h=4.7, alt="طفلة تقفز")
q6 = bubble(s, "من أين يحصل جسمنا على الطاقة للعب والحركة؟", 6.4, 1.5, 6.4, 1.35, size=28, line=C["orange"], tail=(-0.56, 0.55), name="سؤال الطاقة")
a6 = text(s, "من الغذاء الذي نأكله!", 7.1, 3.05, 5.2, 0.75, size=28, color=C["white"], fill=C["leaf"], radius=.5, name="إجابة الطاقة")
bats = []
for i, (lv, lab) in enumerate([(1, "جائع"), (2, "أكلتُ قليلًا"), (3, "أكلتُ غذاءً صحيًا")]):
    x = 11.05 - i * 2.2
    b_ = pic(s, f"battery{lv}", x, 4.15, h=1.35, alt=f"بطارية {lab}")
    l_ = text(s, lab, x - .25, 5.55, 2.1, 0.55, size=20, color=C["ink"], name=f"تسمية {lab}")
    bats.append((b_, l_))
arrows = [text(s, "◀", 10.45 - i * 2.2, 4.5, 0.6, 0.6, size=28, color=C["orange"], name=f"سهم {i+1}") for i in range(2)]
a.click(("zoom", a6, 0, "correct"))
a.click(*[x for i, (b_, l_) in enumerate(bats) for x in (("zoom", b_, i * 700, "pop"), ("fade", l_, i * 700 + 150))],
        *[("fade", ar, 500 + i * 700) for i, ar in enumerate(arrows)])
a.click(("pulse", runb, 0, "tada"), ("pulse", jump, 200))
a.write()
notes(s, "اطلبي من الأطفال القفز في أماكنهم. اسألي: من أين جاءت هذه الطاقة؟ ثم اضغطي للإجابة، ثم للبطاريات: كلما أكلنا غذاءً صحيًا امتلأت طاقتنا.")

# ================================================================= SLIDE 7 — growth
s = new_slide("pink", "push"); a = Anim(s)
title(s, "الغذاء يساعدنا على النمو", C["berry"])
q7 = bubble(s, "كيف يساعدنا الغذاء على أن ننمو ونكبر؟", 3.3, 1.4, 7.4, 0.95, size=26, line=C["berry"], tail=(0.3, 0.9), name="سؤال النمو")
stages = [("baby", "رضيع", 11.35, 1.8), ("toddler", "صغير", 9.25, 2.55), ("kid_mid", "طفل", 6.95, 3.25), ("kid_big", "أكبر وأقوى", 4.5, 3.85)]
st_shapes = []
for (img, lab, x, h) in stages:
    p = pic(s, img, x, 6.25 - h, h=h, alt=lab)
    l = text(s, lab, x - .25, 6.25, p.width / 914400 + .5, 0.5, size=20, color=C["berry"], name=f"مرحلة {lab}")
    st_shapes.append((p, l))
steps = box(s, 4.3, 6.18, 8.7, 0.08, fill=C["berry"], shadow=False, name="خط النمو")
a7 = text(s, ["الغذاء الصحي", "يبني أجسامنا،", "فنكبر ونصبح أقوى."],
          0.4, 2.6, 3.9, 2.4, size=26, color=C["green"], fill=C["white"], line=C["leaf"], radius=.2, name="إجابة النمو")
milkp = pic(s, "milk_glass", 0.8, 5.1, h=1.2, alt="كوب حليب"); applep = pic(s, "apple", 2.3, 5.15, h=1.1, alt="تفاحة")
for (p, l) in st_shapes: a.click(("up", p, 0, "pop"), ("fade", l, 300))
a.click(("zoom", a7, 0, "correct"), ("zoom", milkp, 300), ("zoom", applep, 450))
a.write()
notes(s, "اضغطي لإظهار مراحل النمو من اليمين إلى اليسار. اسألي: من الأكبر؟ ماذا أكل ليكبر؟ ثم اضغطي لإظهار الإجابة.")

# ================================================================= SLIDE 8 — food types
s = new_slide("lemon", "push"); a = Anim(s)
title(s, "أنواع الغذاء", C["green"])
types = [("fruits_group", "الفواكه", C["tomato"]), ("veg_group", "الخضراوات", C["leaf"]), ("grain_group", "الحبوب", C["orange"]),
         ("dairy_group", "الحليب ومشتقاته", C["sky"]), ("protein_group", "اللحوم والبيض والبقوليات", C["berry"])]
for i, (img, lab, col) in enumerate(types):
    x = 10.6 - i * 2.5
    cd = icon_card(s, img, lab, x, 1.45, 2.3, 3.3, line=col, size=20 if len(lab) > 12 else 24, imgh=2.0, color=col)
    a.click(("zoom", cd[0], 0, "pop"), ("zoom", cd[1], 150), ("fade", cd[2], 300))
wb = box(s, 0.5, 4.95, 12.3, 1.7, fill=C["sky_l"], line=C["sky"], lw=3, radius=.3, name="شريط الماء")
wg = pic(s, "water", 10.65, 5.0, h=1.6, alt="كوب ماء"); wbt = pic(s, "water_bottle", 11.65, 4.95, h=1.7, alt="قارورة ماء")
wt = text(s, [[("ولا ننسى ", C["ink"], True), ("الماء", C["sky"], True), (" كل يوم،", C["ink"], True)], [("فهو مهم جدًا لصحة أجسامنا!", C["ink"], True)]], 1.0, 5.0, 9.4, 1.6, size=28, name="نص الماء")
a.click(("up", wb, 0, "correct"), ("zoom", wg, 300), ("zoom", wbt, 400), ("fade", wt, 500))
a.write()
notes(s, "مع كل بطاقة اسألي: ماذا ترون؟ اذكروا أطعمة أخرى من هذا النوع. ثم أكدي أهمية شرب الماء يوميًا.")

# ================================================================= SLIDE 9 — healthy plate (triggers)
s = new_slide("mint", "zoom"); a = Anim(s)
title(s, "طبقي الصحي", C["green"])
q9 = bubble(s, "ماذا تختار لتضع في طبقك الصحي؟", 3.2, 1.35, 7.0, 0.85, size=26, line=C["leaf"], tail=(0.0, 1.0), name="سؤال الطبق")
plate = pic(s, "plate_empty", 6.67, 4.5, w=6.0, alt="طبق فارغ", center=True)
help9 = text(s, "انقروا على الطعام ليقفز إلى الطبق!", 4.17, 6.22, 5.0, 0.5, size=17, color=C["green"], fill=C["white"], radius=.5, name="تعليمات")
choices = [("apple", "تفاحة", 11.15, 1.45), ("broccoli", "بروكلي", 11.15, 2.75), ("fish", "سمك", 11.15, 4.05), ("milk_glass", "حليب", 11.15, 5.35),
           ("rice", "أرز", 0.95, 1.45), ("carrot", "جزر", 0.95, 2.75), ("fried_egg", "بيض", 0.95, 4.05), ("bread", "خبز", 0.95, 5.35)]
spots = [(5.3, 3.4), (6.6, 3.15), (7.9, 3.45), (8.6, 4.5), (4.75, 4.5), (5.6, 5.4), (7.0, 5.45), (8.05, 5.35)]
for i, (img, lab, x, y) in enumerate(choices):
    disk = box(s, x - .1, y - .05, 1.45, 1.25, fill=C["white"], line=C["lime"], lw=2.5, kind=MSO_SHAPE.OVAL, name=f"خيار {lab}")
    src = pic(s, img, x + .625, y + .575, h=1.0, alt=lab, sname=f"اختيار {lab}", center=True)
    dst = pic(s, img, spots[i][0], spots[i][1], h=1.05, alt=lab, sname=f"في الطبق {lab}", center=True)
    for trig in (disk, src):
        a.on(trig, ("zoom", dst, 0, "pop" if i % 2 else "correct"), ("pulse", src, 0))
star9 = pic(s, "star", 11.6, 0.25, h=1.1, alt="نجمة")
a.click(("pulse", q9, 0), auto=True)
a.click(("zoom", star9, 0, "applause"))
a.write()
notes(s, "اطلبي من كل طفل أن يختار طعامًا. اضغطي على الطعام الذي يختاره فيظهر داخل الطبق. ناقشوا: هل طبقنا متنوع؟ هل فيه فاكهة وخضار وحبوب وبروتين وحليب؟ اضغطي في مكان فارغ لإظهار نجمة التشجيع.")

# ================================================================= SLIDE 10 — moderation
s = new_slide("pink", "push"); a = Anim(s)
title(s, "أطعمة نتناولها باعتدال", C["berry"])
thinker = pic(s, "boy_think", 0.45, 1.55, h=4.9, alt="طفل يفكر")
q10 = bubble(s, "هل نأكل هذه الأطعمة كل يوم؟", 3.4, 1.4, 6.6, 0.9, size=28, line=C["berry"], tail=(-0.6, 0.45), name="سؤال الاعتدال")
treats = [("soda", "مشروبات غازية", 10.15), ("chips", "رقائق البطاطس", 7.45), ("lollipop", "حلوى", 4.75)]
badges = []
for img, lab, x in treats:
    pc = pic(s, img, x + 1.2, 3.55, h=2.0, alt=lab, center=True)
    lb = text(s, lab, x, 4.6, 2.4, 0.5, size=20, color=C["ink"], name=f"اسم {lab}")
    bd = text(s, "قليلًا فقط", x + .3, 2.35, 1.8, 0.5, size=18, color=C["ink"], fill=C["sun"], radius=.5, name=f"شارة {lab}")
    badges.append(bd)
a10 = text(s, [[("نتناولها ", C["ink"], True), ("قليلًا", C["berry"], True), (" وأحيانًا فقط،", C["ink"], True)], [("لأن كثرتها تضر أسناننا وصحتنا.", C["ink"], True)]],
           3.4, 5.25, 9.4, 1.4, size=26, fill=C["white"], line=C["berry"], radius=.25, name="إجابة الاعتدال")
a.click(*[("zoom", b, i * 250, "pop" if i == 0 else None) for i, b in enumerate(badges)])
a.click(("up", a10, 0, "correct"))
a.write()
notes(s, "اسألي: هل نأكل الحلوى والمشروبات الغازية كل يوم؟ لماذا؟ دعي الأطفال يفكرون ثم اضغطي لإظهار الشارات والإجابة.")

# ================================================================= SLIDE 11 — game: feed the child (triggers)
s = new_slide("sky", "zoom"); a = Anim(s)
title(s, "لعبة: أطعم الطفل", C["sky"])
instr = text(s, "اختاروا الطعام المناسب لوجبة متوازنة!", 3.6, 1.35, 6.15, 0.6, size=22, color=C["white"], fill=C["sky"], radius=.5, name="تعليمات اللعبة")
hungry = pic(s, "boy_hungry", 6.67, 4.3, h=3.15, alt="طفل جائع", center=True)
full = pic(s, "boy_full", 6.67, 4.3, h=3.15, alt="طفل شبعان", center=True)
thanks = bubble(s, "شكرًا! شبعتُ الآن", 4.75, 2.05, 3.85, 0.7, size=22, line=C["leaf"], tail=(0.1, 0.95), name="شكرًا")
foods11 = [("apple", True, 11.0, 2.1), ("fried_egg", True, 9.0, 2.1), ("soda", False, 11.0, 4.2), ("broccoli", True, 9.0, 4.2),
           ("milk_glass", True, 2.6, 2.1), ("chips", False, 0.6, 2.1), ("bread", True, 2.6, 4.2), ("candy", False, 0.6, 4.2)]
for img, good, x, y in foods11:
    tile = box(s, x, y, 1.75, 1.75, fill=C["white"], line=C["sky"], lw=3, radius=.25, name=f"بطاقة {img}")
    fp = pic(s, img, x + .875, y + .875, h=1.35, alt=img, sname=f"طعام {img}", center=True)
    mark = pic(s, "star" if good else "cross", x + 1.35, y - .25, h=.75, alt="نجمة" if good else "خطأ", sname=f"علامة {img}")
    if good:
        steps = [("zoom", mark, 0, "applause"), ("pulse", fp, 0)]
    else:
        steps = [("zoom", mark, 0, "tryagain"), ("out", mark, 1400)]
    a.on(tile, *steps); a.on(fp, *steps)
done = text(s, "هل شبع الطفل؟", 5.12, 5.98, 3.1, 0.7, size=22, color=C["white"], fill=C["leaf"], radius=.5, name="زر هل شبع")
a.on(done, ("out", hungry, 0), ("zoom", full, 300, "tada"), ("zoom", thanks, 700))
a.write()
notes(s, "يختار الأطفال الأطعمة الصحية بالنقر عليها: تظهر نجمة وتصفيق عند الاختيار الصحيح، وعلامة حمراء مع صوت «حاول مرة أخرى» عند اختيار الحلوى أو المشروب الغازي أو الرقائق. في النهاية اضغطي «هل شبع الطفل؟».")

# ================================================================= SLIDE 12 — game: true / false (triggers)
s = new_slide("lav", "push"); a = Anim(s)
title(s, "لعبة: صح أم خطأ؟", C["grape"])
stmts = [("الغذاء يساعدنا على النمو.", True, "kid_big"), ("نحتاج إلى الماء يوميًا.", True, "water"),
         ("نستطيع الاكتفاء بالحلوى طوال اليوم.", False, "lollipop"), ("الغذاء يمنحنا الطاقة.", True, "battery3")]
for i, (st, truth, img) in enumerate(stmts):
    y = 1.45 + i * 1.33
    row = box(s, 3.8, y, 9.0, 1.15, fill=C["white"], line=C["grape"], lw=2.5, radius=.35, name=f"عبارة {i+1}")
    ic = pic(s, img, 12.15, y + .575, h=.95, alt=st, sname=f"صورة العبارة {i+1}", center=True)
    tx = text(s, st, 6.3, y + .05, 5.25, 1.05, size=26, color=C["ink"], align="r", name=f"نص العبارة {i+1}")
    yes = text(s, "صح", 2.05, y + .15, 1.5, 0.85, size=26, color=C["white"], fill=C["leaf"], radius=.5, name=f"زر صح {i+1}")
    no = text(s, "خطأ", 0.4, y + .15, 1.5, 0.85, size=26, color=C["white"], fill=C["tomato"], radius=.5, name=f"زر خطأ {i+1}")
    good = text(s, "أحسنت!", 3.95, y + .2, 2.2, 0.75, size=24, color=C["white"], fill=C["leaf"], radius=.5, name=f"صحيح {i+1}")
    bad = text(s, "فكّر مرة أخرى", 3.9, y + .2, 2.5, 0.75, size=19, color=C["white"], fill=C["orange"], radius=.5, name=f"خطأ {i+1}")
    right_btn, wrong_btn = (yes, no) if truth else (no, yes)
    a.on(right_btn, ("zoom", good, 0, "applause"), ("pulse", right_btn, 0))
    a.on(wrong_btn, ("zoom", bad, 0, "tryagain"), ("out", bad, 1500))
a.write()
notes(s, "اقرئي العبارة، ودعي الأطفال يرفعون أيديهم (صح أو خطأ)، ثم اضغطي على الزر الذي اختاروه. الإجابة الصحيحة تظهر «أحسنت!» مع تصفيق.")

# ================================================================= SLIDE 13 — thinking cards (triggers)
s = new_slide("peach", "push"); a = Anim(s)
title(s, "نفكّر ونستكشف", C["orange"])
Q13 = [("كيف يساعدنا الغذاء على اللعب؟", "girl_jump"), ("لماذا نتناول وجبة الإفطار؟", "fried_egg"), ("ماذا يحدث لو لم نشرب الماء؟", "water"),
       ("هل يحتاج جميع الأطفال إلى الغذاء؟", "girl_happy"), ("لو كنت طاهيًا، ماذا ستعد من غذاء صحي؟", "chef_kid"), ("ما وجبتك الصحية المفضلة؟", "plate_full")]
nums = "١٢٣٤٥٦"; ccol = [C["tomato"], C["orange"], C["sky"], C["leaf"], C["grape"], C["berry"]]
for i, (q, img) in enumerate(Q13):
    col_i, row_i = i % 3, i // 3
    x, y = 8.95 - col_i * 4.2, 1.45 + row_i * 2.65
    back = text(s, [[(nums[i], C["white"], True)], [("؟", C["white"], True)]], x, y, 3.85, 2.4, size=54, fill=ccol[i], radius=.15, spacing=.9, name=f"بطاقة مقلوبة {nums[i]}")
    front = box(s, x, y, 3.85, 2.4, fill=C["white"], line=ccol[i], lw=4, radius=.15, name=f"سؤال {nums[i]}")
    im = pic(s, img, x + .75, y + 1.2, h=1.55 if img != "fried_egg" else 1.1, alt=q, sname=f"صورة سؤال {nums[i]}", center=True)
    qt = text(s, q, x + 1.45, y + .1, 2.32, 2.2, size=21, color=ccol[i], align="r", name=f"نص سؤال {nums[i]}")
    a.on(back, ("out", back, 0, "pop"), ("zoom", front, 150), ("zoom", im, 300), ("fade", qt, 400))
a.write()
notes(s, "يختار الطفل رقمًا، فتضغط المعلمة على البطاقة لتنقلب ويظهر السؤال. شجعي الأطفال على التفكير والتعبير بجمل كاملة، ولا توجد إجابة خاطئة في أسئلة الرأي.")

# ================================================================= SLIDE 14 — vocabulary + closing
s = new_slide("mint", "zoom"); a = Anim(s)
title(s, "مراجعة المفردات", C["green"])
VOC = [("basket", "الغذاء", C["green"]), ("battery3", "الطاقة", C["grape"]), ("kid_big", "النمو", C["tomato"]), ("heart_shield", "الصحة", C["sky"]),
       ("boy_hungry", "الجوع", C["orange"]), ("boy_full", "الشبع", C["leaf"]), ("plate_full", "الغذاء المتوازن", C["berry"])]
for i, (img, w_, col) in enumerate(VOC):
    if i < 4: x, y = 9.85 - i * 3.1, 1.4
    else:     x, y = 8.3 - (i - 4) * 3.1, 3.95
    cd = icon_card(s, img, w_, x, y, 2.85, 2.4, line=col, size=26, imgh=1.6, color=col)
    a.click(("zoom", cd[0], 0, "pop"), ("zoom", cd[1], 150), ("fade", cd[2], 300))
# closing overlay
ov = box(s, 0.45, 0.35, 12.43, 6.8, fill=C["green"], line=C["sun"], lw=6, radius=.08, name="لوحة الختام")
c_girl = pic(s, "girl_happy", 0.9, 2.2, h=4.2, alt="طفلة سعيدة"); c_boy = pic(s, "boy_full", 10.35, 2.2, h=4.2, alt="طفل شبعان")
c_t = text(s, [[("غذائي الصحي", C["sun"], True)], [("سرّ قوّتي ونشاطي", C["white"], True)]], 3.3, 1.0, 6.75, 2.9, size=56, spacing=1.1, name="عبارة الختام")
c_plate = pic(s, "plate_full", 5.67, 3.85, h=1.95, alt="طبق متوازن")
c_who = text(s, TEACHER, 3.9, 6.0, 5.55, 0.65, size=26, color=C["green"], fill=C["white"], radius=.5, name="المعلمة - الختام")
c_home = text(s, "البداية ↻", 9.7, 6.08, 1.5, 0.55, size=16, color=C["green"], fill=C["sun"], radius=.5, name="زر البداية")
NAV.append((c_home, 0))
a.click(("zoom", ov, 0, "tada"), ("zoom", c_t, 400), ("up", c_girl, 600), ("up", c_boy, 700), ("zoom", c_plate, 900, "applause"), ("fade", c_who, 1300), ("fade", c_home, 1500))
a.write()
notes(s, "اضغطي لإظهار كل مفردة مع صورتها، واطلبي من الأطفال ترديدها. النقرة الأخيرة تُظهر عبارة الختام: «غذائي الصحي سر قوتي ونشاطي».")

# ---------------------------------------------------------------- navigation + transitions
for i, sl in enumerate(SLIDES):
    nav(sl, i)
    transition(sl, sl._trans)
# put the closing overlay of slide 14 above its nav buttons
sp_tree = SLIDES[13].shapes._spTree
for shp in [ov, c_girl, c_boy, c_t, c_plate, c_who, c_home]:
    sp_tree.remove(shp._element); sp_tree.append(shp._element)
for (shape, target) in NAV:
    shape.click_action.target_slide = SLIDES[target]

prs.save(OUT)
print("saved", OUT.name)
