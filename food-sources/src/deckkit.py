#!/usr/bin/env python3
"""Deck kit (helpers shared by the lesson builders), adapted from ../kids-food/src/build_deck.py.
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
OUT = ROOT / ("farm-lesson-basic.pptx" if BASIC else "farm-lesson.pptx")
TOTAL = 15
FONT = "Arial"
TEACHER = "إعداد المعلمة: زينه القرني"

# ---------------------------------------------------------------- colours
C = dict(soil="6D4C41", wheatc="F9A825", barn="D84315", green="2E7D32", leaf="43A047", lime="8BC34A", orange="FB8C00", tomato="E53935", berry="D81B60",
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
    "farm": PNG / "scene_farm.png",
    "meadow": make_bg("meadow", h2t("F4FAEC"), [(-40, -60, 330, h2t("C5E1A5"), 170), (1980, 1120, 380, h2t("DCEDC8"), 190), (1880, -40, 200, h2t("FFF59D"), 140)], 2),
    "wheat": make_bg("wheat", h2t("FFFBEF"), [(1960, -40, 340, h2t("FFE082"), 160), (-40, 1100, 360, h2t("C8E6C9"), 170), (60, 60, 160, h2t("FFCCBC"), 110)], 3),
    "sky": make_bg("sky", h2t("F1F9FE"), [(-60, 1100, 380, h2t("B3E5FC"), 170), (1960, 60, 300, h2t("C5E1A5"), 160), (1500, 1120, 200, h2t("FFE082"), 140)], 4),
    "sun": make_bg("sun", h2t("FFFDF2"), [(1960, 1100, 380, h2t("FFF59D"), 190), (-60, -60, 320, h2t("FFCC80"), 130), (120, 1060, 180, h2t("C5E1A5"), 150)], 5),
    "earth": make_bg("earth", h2t("FBF6F0"), [(-60, 540, 320, h2t("D7CCC8"), 150), (1980, 1000, 340, h2t("C5E1A5"), 170), (1800, -40, 200, h2t("FFE0B2"), 150)], 6),
    "leaf": make_bg("leaf", h2t("F1F8F2"), [(1960, 540, 330, h2t("A5D6A7"), 150), (-40, -40, 300, h2t("FFF59D"), 150), (300, 1120, 260, h2t("FFCC80"), 140)], 7),
    "green": make_bg("green", h2t("33691E"), [(150, 120, 260, h2t("689F38"), 160), (1800, 980, 330, h2t("1B5E20"), 200), (1750, 140, 180, h2t("FDD835"), 70), (960, 540, 520, h2t("558B2F"), 120)], 1),
}

# ---------------------------------------------------------------- presentation
prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]
core = prs.core_properties
core.title = "من أين نحصل على الغذاء؟"; core.author = "زينه القرني"; core.subject = "وحدة الغذاء - رياض الأطفال"; core.language = "ar-SA"

# sound parts (shared by every slide)
RT_AUDIO = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/audio"
SOUND_PARTS = {n: Part(PackURI(f"/ppt/media/snd_{n}.wav"), "audio/wav", prs.part.package, (SND / f"{n}.wav").read_bytes())
               for n in ["applause", "correct", "tada", "tryagain", "pop", "magic", "moo", "baa", "cluck", "birds"]}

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
        self.grp = {}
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
        grp = self.grp.get(spid, -1) + 1; self.grp[spid] = grp   # 0, 1, 2… per effect on the same shape
        if not shape.shape_type == 13:  # not a picture -> build list entry for text shapes
            self.build.add((spid, grp))
        cid = self._id()
        if isinstance(kind, tuple):   # ("move", dx, dy): motion path, fractions of slide width / height
            _, dx, dy = kind
            pid, cls, sub = 0, "path", 0
            body = (f'<p:animMotion origin="layout" path="M 0 0 L {dx:.4f} {dy:.4f} E" pathEditMode="relative" rAng="0" ptsTypes="AA">'
                    f'<p:cBhvr><p:cTn id="{self._id()}" dur="900" fill="hold"/>{self._tgt(spid)}<p:attrNameLst><p:attrName>ppt_x</p:attrName><p:attrName>ppt_y</p:attrName></p:attrNameLst></p:cBhvr>'
                    f'<p:rCtr x="{int(dx*50000)}" y="{int(dy*50000)}"/></p:animMotion>')
        elif kind == "fade":   pid, cls, sub, body = 10, "entr", 0, self._set(spid, "visible") + self._fade(spid, 600)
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
        return (f'<p:par><p:cTn id="{cid}" presetID="{pid}" presetClass="{cls}" presetSubtype="{sub}" fill="hold" grpId="{grp}" nodeType="{node}">'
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
        bld = "".join(f'<p:bldP spid="{s}" grpId="{g}" animBg="1"/>' for s, g in sorted(self.build))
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
    if idx < TOTAL - 1: items.append(("التالي ◀", 0.35, C["orange"], idx + 1))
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

