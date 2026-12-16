#!/usr/bin/env python3
"""Build «من أين نحصل على الغذاء؟» — interactive kindergarten PowerPoint (15 slides).
Images: assets/png (drawn illustrations).  Sounds: assets/snd (embedded, played by animations).
BASIC=1 builds the same deck without sounds."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from deckkit import *
from pptx.enum.shapes import MSO_CONNECTOR
from pptx.enum.dml import MSO_LINE_DASH_STYLE

SW_, SH_ = 13.333, 7.5
def arrow(s, x, y, w=.55, h=.42, kind=MSO_SHAPE.LEFT_ARROW, col=None, name="سهم"):
    return box(s, x, y, w, h, fill=col or C["orange"], kind=kind, shadow=False, name=name)
def center_of(shape):
    return (shape.left + shape.width / 2) / 914400, (shape.top + shape.height / 2) / 914400
def fit_pic(s, img, cx, cy, maxw, maxh, alt=None, sname=None):
    """picture centred on (cx, cy) inside a maxw x maxh box"""
    iw, ih = Image.open(PNG / f"{img}.png").size
    h = maxh if iw / ih * maxh <= maxw else maxw * ih / iw
    return pic(s, img, cx, cy, h=h, center=True, alt=alt or img, sname=sname)

# ================================================================= 1 — cover
s = new_slide("farm", "zoom"); a = Anim(s)
card = box(s, 3.35, 0.45, 6.65, 2.45, fill=C["white"], radius=.2, name="بطاقة العنوان")
t1 = text(s, [[("من أين ", C["green"], True), ("نحصل", C["orange"], True)], [("على ", C["green"], True), ("الغذاء؟", C["barn"], True)]],
          3.5, 0.55, 6.35, 2.25, size=58, spacing=1.0, name="عنوان الدرس")
unit = text(s, "الوحدة: الغذاء", 5.15, 3.05, 3.05, 0.55, size=22, color=C["green"], fill=C["sun"], radius=.5, name="الوحدة")
who = text(s, TEACHER, 4.1, 3.7, 5.15, 0.6, size=24, color=C["white"], fill=C["orange"], radius=.5, name="المعلمة")
barn = pic(s, "barn", 0.35, 1.55, h=2.75, alt="حظيرة المزرعة")
tree = pic(s, "apple_tree", 2.45, 2.2, h=2.5, alt="شجرة تفاح")
palm = pic(s, "palm_tree", 10.95, 1.1, h=3.2, alt="نخلة")
cow = pic(s, "cow", 8.55, 4.35, h=2.1, alt="بقرة")
sheep = pic(s, "sheep", 7.05, 5.0, h=1.45, alt="خروف")
hen = pic(s, "hen", 3.25, 5.05, h=1.4, alt="دجاجة")
crate = pic(s, "crate", 4.75, 5.25, h=1.25, alt="صندوق خضار وفواكه")
field = pic(s, "wheat_field", 10.8, 4.6, h=1.9, alt="حقل قمح")
start = text(s, "هيا نبدأ ◀", 5.65, 4.45, 2.05, 0.62, size=22, color=C["white"], fill=C["barn"], radius=.5, name="زر ابدأ")
NAV.append((start, 1))
a.click(("zoom", card, 0, "birds"), ("zoom", t1, 0), ("up", barn, 300), ("up", tree, 450), ("up", palm, 600), ("up", field, 750),
        ("right", cow, 1000, "moo"), ("right", sheep, 1900), ("right", hen, 2300), ("zoom", crate, 2600),
        ("fade", unit, 2800), ("fade", who, 3000), ("zoom", start, 3300), auto=True)
a.write()
notes(s, "الغلاف: رحّبي بالأطفال واسأليهم: أين نحن؟ ماذا ترون في المزرعة؟ تظهر عناصر المزرعة تلقائيًا مع زقزقة العصافير وخوار البقرة.")

# ================================================================= 2 — day and date
s = new_slide("sun", "push"); a = Anim(s)
title(s, "اليوم والتاريخ", C["orange"])
cal = pic(s, "calendar", 0.7, 1.45, h=5.1, alt="تقويم")
cal_h = text(s, "تقويمي", 1.35, 2.2, 3.8, 0.85, size=36, color=C["white"], name="عنوان التقويم")
lbl_day = text(s, "اليوم هو:", 9.65, 1.5, 3.15, 0.7, size=28, color=C["white"], fill=C["green"], radius=.5, name="اليوم هو")
DAYS = ["الأحد", "الاثنين", "الثلاثاء", "الأربعاء", "الخميس"]
dcol = [C["tomato"], C["orange"], C["wheatc"], C["leaf"], C["sky"]]
pills, stars = [], []
for i, d in enumerate(DAYS):
    x = 11.42 - i * 1.4
    p_ = text(s, d, x, 2.45, 1.32, 0.7, size=17, color=C["white"], fill=dcol[i], radius=.5, name=f"يوم {d}")
    st = pic(s, "star", x + .66, 3.55, h=.7, center=True, alt="نجمة", sname=f"نجمة {d}")
    pills.append(p_); stars.append(st)
    a.on(p_, ("zoom", st, 0, "correct"), ("pulse", p_, 0))
lbl_date = text(s, "التاريخ:", 9.65, 4.2, 3.15, 0.7, size=28, color=C["white"], fill=C["green"], radius=.5, name="التاريخ")
dnum = text(s, "١٦", 10.6, 5.05, 1.6, 1.4, size=54, color=C["barn"], fill=C["white"], line=C["barn"], kind=MSO_SHAPE.OVAL, name="رقم اليوم")
month = text(s, "ديسمبر", 7.85, 5.15, 2.5, 0.75, size=28, color=C["green"], fill=C["white"], line=C["leaf"], radius=.5, name="الشهر")
year = text(s, "٢٠٢٦", 5.6, 5.15, 2.0, 0.75, size=28, color=C["green"], fill=C["white"], line=C["leaf"], radius=.5, name="السنة")
a.click(("zoom", cal, 0, "pop"), ("fade", cal_h, 300), auto=True)
a.click(("right", lbl_day, 0, "pop"), *[("up", p_, 150 + i * 120) for i, p_ in enumerate(pills)])
a.click(("right", lbl_date, 0, "pop"), ("zoom", dnum, 300, "magic"), ("zoom", month, 600), ("zoom", year, 800))
a.write()
notes(s, "عدّلي رقم اليوم والشهر والسنة قبل الحصة (انقري على النص واكتبي). يختار الأطفال اسم اليوم: انقري على اسم اليوم الصحيح لتظهر نجمة فوقه.\n"
         "ترتيب النقرات: «اليوم هو» وأيام الأسبوع، ثم التاريخ.")

# ================================================================= 3 — surprise basket
s = new_slide("earth", "push"); a = Anim(s)
title(s, "سلة المفاجآت!", C["barn"])
bclosed = pic(s, "basket_closed", 2.25, 3.25, h=3.35, alt="سلة مغلقة", sname="السلة المغلقة")
hint = bubble(s, "انقروا على السلة!", 0.3, 4.3, 2.25, 0.95, size=20, line=C["barn"], tail=(0.75, 0.2), name="تلميح")
bopen = pic(s, "basket_open", 2.25, 3.25, h=3.35, alt="سلة مفتوحة", sname="السلة المفتوحة")
FOODS3 = [("apple", "تفاحة"), ("egg", "بيض"), ("milk", "حليب"), ("carrot", "جزر"), ("bread", "خبز")]
ips, ils = [], []
for i, (img, lab) in enumerate(FOODS3):
    cx = 6.85 - i * 1.48
    ips.append(fit_pic(s, img, cx, 2.0, 1.25, 1.2, alt=lab, sname=f"صورة {lab}"))
    ils.append(text(s, lab, cx - .65, 2.7, 1.3, 0.48, size=20, color=C["white"], fill=C["leaf"], radius=.5, name=f"اسم {lab}"))
QS3 = ["ماذا يوجد داخل السلة؟", "من أين جاءت هذه الأطعمة؟", "هل جميع الأطعمة تأتي من المصدر نفسه؟"]
qb = [bubble(s, q, 8.1, 1.45 + i * 1.45, 4.8, 1.05, size=24, line=C["barn"], tail=(-0.6, 0.3), name=f"سؤال {i+1}") for i, q in enumerate(QS3)]
ans3 = text(s, "لا، بعضها من النباتات وبعضها من الحيوانات!", 8.1, 5.85, 4.8, 0.8, size=19, color=C["white"], fill=C["green"], radius=.3, name="الإجابة")
a.click(("pulse", hint, 0), auto=True)
a.on(bclosed, ("out", bclosed, 0, "magic"), ("out", hint, 0), ("zoom", bopen, 100),
     *[x for i in range(5) for x in (("up", ips[i], 400 + i * 300, "pop" if i else None), ("fade", ils[i], 650 + i * 300))])
for q in qb:
    a.click(("zoom", q, 0, "pop"))
a.click(("zoom", ans3, 0, "correct"))
a.write()
notes(s, "التهيئة: انقري على السلة لتُفتح وتخرج منها التفاحة والبيض والحليب والجزر والخبز. ثم اضغطي في أي مكان لإظهار الأسئلة واحدًا تلو الآخر.\n"
         "دعي الأطفال يتوقعون: من أين جاء البيض؟ من أين جاءت التفاحة؟ ثم أظهري الإجابة.")

# ================================================================= 4 — trip to the farm
s = new_slide("farm", "wipe"); a = Anim(s)
title(s, "رحلة إلى المزرعة", C["green"])
q4 = bubble(s, "ماذا يمكن أن نحصل عليه من هذه المزرعة؟", 0.35, 1.4, 5.3, 1.05, size=24, line=C["green"], tail=(0.3, 0.95), name="سؤال المزرعة")
strip = box(s, 0.35, 2.7, 5.3, 1.15, fill=C["white"], line=C["leaf"], radius=.3, name="إجابات المزرعة")
gets = [fit_pic(s, n, 5.15 - i * .9, 3.27, .78, .9, alt=n) for i, n in enumerate(["milk", "egg", "apple", "dates", "bread", "meat"])]
palm4 = pic(s, "palm_tree", 5.95, 1.25, h=3.0, alt="نخلة")
tree4 = pic(s, "apple_tree", 7.95, 1.4, h=2.85, alt="شجرة تفاح")
barn4 = pic(s, "barn", 10.15, 1.5, h=2.7, alt="حظيرة")
field4 = pic(s, "wheat_field", 10.45, 4.5, h=2.2, alt="حقل قمح")
cow4 = pic(s, "cow", 6.95, 4.25, h=2.35, alt="بقرة")
sheep4 = pic(s, "sheep", 5.15, 4.95, h=1.65, alt="خروف")
hen4 = pic(s, "hen", 3.3, 5.05, h=1.55, alt="دجاجة")
a.click(("fade", barn4, 0, "birds"), auto=True)
a.click(("up", palm4, 0, "pop"), ("up", tree4, 250))
a.click(("up", field4, 0, "pop"))
a.click(("right", cow4, 0, "moo"))
a.click(("right", sheep4, 0, "baa"))
a.click(("right", hen4, 0, "cluck"))
a.click(("zoom", q4, 0, "pop"))
a.click(("zoom", strip, 0, "correct"), *[("zoom", g, 200 + i * 150) for i, g in enumerate(gets)])
a.write()
notes(s, "رحلة خيالية إلى المزرعة: مع كل نقرة يظهر عنصر جديد ونسمع صوته (البقرة، الخروف، الدجاجة). اطلبي من الأطفال تقليد الأصوات!\n"
         "ثم اسألي: ماذا يمكن أن نحصل عليه من هذه المزرعة؟ وبعد مشاركاتهم أظهري الإجابات: حليب، بيض، تفاح، تمر، خبز، لحم.")

# ================================================================= 5 — the two sources
s = new_slide("meadow", "zoom"); a = Anim(s)
title(s, "مصادر الغذاء", C["green"])
for side, (x, col, badge, label, grp, foods, snd) in enumerate([
        (6.95, C["leaf"], "leaf_badge", "المصدر النباتي", "plants_group", ["apple", "carrot", "dates", "bread"], "birds"),
        (0.4, C["orange"], "animal_badge", "المصدر الحيواني", "animals_group", ["milk", "egg", "meat", "fish_plate"], "moo")]):
    panel = box(s, x, 1.45, 5.95, 5.15, fill=C["white"], line=col, lw=5, radius=.1, name=f"لوحة {label}")
    bd = pic(s, badge, x + 4.75, 1.6, h=1.0, alt=label)
    lt = text(s, label, x + .3, 1.65, 4.4, 0.8, size=34, color=col, name=f"عنوان {label}")
    gp = fit_pic(s, grp, x + 2.98, 3.7, 3.4, 2.65, alt=label, sname=f"صورة {label}")
    fps = [fit_pic(s, f, x + 5.1 - i * 1.4, 5.85, 1.1, .95, alt=f) for i, f in enumerate(foods)]
    a.click(("zoom", panel, 0, "pop"), ("zoom", bd, 200), ("fade", lt, 300), ("zoom", gp, 500, snd))
    a.click(*[("up", f, i * 150, "pop" if i == 0 else None) for i, f in enumerate(fps)])
a.write()
notes(s, "نحصل على كثير من غذائنا من مصدرين: المصدر النباتي (الأشجار والخضروات والحبوب) والمصدر الحيواني (البقرة والدجاجة والأغنام والأسماك).\n"
         "مع كل نقرة تظهر لوحة ثم أمثلة من الأطعمة. اسألي الأطفال أن يذكروا أطعمة أخرى من كل مصدر.")

# ================================================================= 6 — food from plants
s = new_slide("leaf", "push"); a = Anim(s)
title(s, "الغذاء من النباتات", C["green"])
q6 = bubble(s, "ما الأطعمة التي نحصل عليها من النباتات؟", 3.2, 1.3, 6.95, 0.75, size=24, line=C["leaf"], tail=(0.0, 0.9), name="سؤال النباتات")
P6 = [("apple_tree", "apple", "التفاح من شجرة التفاح"), ("palm_tree", "dates", "التمر من النخلة"), ("carrot_soil", "carrot", "الجزر من التربة"),
      ("tomato_plant", "tomato", "الطماطم من نبات الطماطم"), ("wheat_field", "grains", "القمح من السنابل")]
cols6 = [C["tomato"], C["barn"], C["orange"], C["berry"], C["wheatc"]]
a.click(("zoom", q6, 0, "pop"))
for i, (src, food, lab) in enumerate(P6):
    x = 10.75 - i * 2.48
    frame = box(s, x, 2.25, 2.3, 3.95, fill=C["white"], line=cols6[i], lw=3.5, radius=.12, name=f"بطاقة {lab}")
    sp = fit_pic(s, src, x + 1.15, 3.05, 2.0, 1.5, alt=lab.split(" من ")[1], sname=f"مصدر {i+1}")
    ar = arrow(s, x + .93, 3.85, .44, .38, kind=MSO_SHAPE.DOWN_ARROW, col=cols6[i], name=f"سهم {i+1}")
    fp = fit_pic(s, food, x + 1.15, 4.68, 1.4, .95, alt=lab.split(" من ")[0], sname=f"غذاء {i+1}")
    lt = text(s, lab, x + .05, 5.25, 2.2, 0.9, size=18, color=cols6[i], name=f"نص {i+1}")
    a.click(("zoom", frame, 0, "pop"), ("zoom", sp, 150))
    a.click(("fade", ar, 0), ("up", fp, 150, "correct"), ("fade", lt, 450))
a.write()
notes(s, "اسألي السؤال أولًا ودعي الأطفال يجيبون. ثم مع كل نقرة يظهر النبات، وبالنقرة التالية يظهر الغذاء الذي نحصل عليه منه.\n"
         "يمكن إحضار تمرة أو تفاحة حقيقية ليلمسها الأطفال.")

# ================================================================= 7 — plant parts we eat
s = new_slide("wheat", "wipe"); a = Anim(s)
title(s, "ماذا نأكل من النباتات؟", C["orange"])
P7 = [("part_roots", "الجذور", "carrot", "الجزر"), ("part_leaves", "الأوراق", "lettuce", "الخس"),
      ("part_fruit", "الثمار", "apple", "التفاح"), ("part_seeds", "البذور", "grains", "القمح")]
cols7 = [C["soil"], C["leaf"], C["tomato"], C["wheatc"]]
for i, (part, pl, food, fl) in enumerate(P7):
    x = 9.9 - i * 3.13
    cd = box(s, x, 1.45, 2.9, 5.2, fill=C["white"], line=cols7[i], lw=4, radius=.1, name=f"بطاقة {pl}")
    pp = fit_pic(s, part, x + 1.45, 2.55, 2.4, 1.95, alt=f"جزء النبات: {pl}", sname=f"صورة {pl}")
    plb = text(s, pl, x + .45, 3.6, 2.0, 0.6, size=26, color=C["white"], fill=cols7[i], radius=.5, name=f"اسم {pl}")
    ar = arrow(s, x + 1.22, 4.3, .46, .4, kind=MSO_SHAPE.DOWN_ARROW, col=cols7[i], name=f"سهم {pl}")
    fp = fit_pic(s, food, x + 1.45, 5.3, 1.5, 1.0, alt=fl, sname=f"صورة {fl}")
    fl_ = text(s, fl, x + .3, 5.95, 2.3, 0.6, size=26, color=cols7[i], name=f"اسم {fl}")
    a.click(("up", cd, 0, "pop"), ("zoom", pp, 200), ("fade", plb, 400))
    a.click(("fade", ar, 0), ("zoom", fp, 150, "correct"), ("fade", fl_, 400))
a.write()
notes(s, "نأكل أجزاء مختلفة من النباتات: الجذور (الجزر)، والأوراق (الخس)، والثمار (التفاح)، والبذور (القمح).\n"
         "مع كل نقرة يظهر جزء النبات مضيئًا، ثم يظهر الغذاء المرتبط به. اسألي قبل الإظهار: ماذا نأكل من الجذور؟")

# ================================================================= 8 — food from animals
s = new_slide("sun", "push"); a = Anim(s)
title(s, "الغذاء من الحيوانات", C["barn"])
q8 = bubble(s, "ماذا نستفيد من هذه الحيوانات؟", 3.6, 1.3, 6.15, 0.75, size=24, line=C["orange"], tail=(0.0, 0.9), name="سؤال الحيوانات")
A8 = [("cow", "moo", "milk", "البقرة تعطينا الحليب"), ("hen", "cluck", "egg", "الدجاجة تعطينا البيض"),
      ("sheep", "baa", "meat_milk", "الأغنام تعطينا اللحم والحليب"), ("fish", "pop", "fish_plate", "الأسماك تعطينا لحم السمك")]
cols8 = [C["green"], C["orange"], C["grape"], C["sky"]]
a.click(("zoom", q8, 0, "pop"))
for i, (an, snd, prod, cap) in enumerate(A8):
    x, y = (6.85 if i % 2 == 0 else 0.5), (2.2 if i < 2 else 4.45)
    cd = box(s, x, y, 5.95, 2.15, fill=C["white"], line=cols8[i], lw=4, radius=.15, name=f"بطاقة {cap}")
    ap = fit_pic(s, an, x + 4.6, y + .8, 2.3, 1.35, alt=cap.split()[0], sname=f"حيوان {i+1}")
    ar = arrow(s, x + 2.75, y + .6, .62, .42, col=cols8[i], name=f"سهم {i+1}")
    pp = fit_pic(s, prod, x + 1.4, y + .8, 2.0, 1.3, alt=cap, sname=f"منتج {i+1}")
    ct = text(s, cap, x + .2, y + 1.55, 5.55, 0.55, size=22, color=cols8[i], name=f"نص {i+1}")
    a.click(("zoom", cd, 0), ("right", ap, 150, snd))
    a.click(("fade", ar, 0), ("zoom", pp, 150, "correct"), ("fade", ct, 400))
a.write()
notes(s, "اسألي: ماذا نستفيد من هذه الحيوانات؟ مع كل نقرة يظهر حيوان مع صوته، ثم بالنقرة التالية يظهر ما نحصل عليه منه.\n"
         "شجعي الأطفال على تقليد أصوات الحيوانات قبل ظهور الإجابة.")

# ================================================================= 9 — where does bread come from
s = new_slide("wheat", "push"); a = Anim(s)
title(s, "من أين يأتي الخبز؟", C["orange"])
B9 = [("planting", "زراعة القمح"), ("harvest", "حصاد القمح"), ("windmill", "طحن القمح"), ("flour", "الدقيق"), ("dough", "إعداد العجين"), ("bread", "الخبز")]
nums = "١٢٣٤٥٦"
pos9 = [(9.15, 1.4), (5.35, 1.4), (1.55, 1.4), (1.55, 3.7), (5.35, 3.7), (9.15, 3.7)]
for i, ((img, lab), (x, y)) in enumerate(zip(B9, pos9)):
    cd = box(s, x, y, 3.25, 2.05, fill=C["white"], line=C["wheatc"], lw=4, radius=.15, name=f"خطوة {i+1}")
    num = text(s, nums[i], x + 2.75, y - .15, .62, .62, size=22, color=C["white"], fill=C["orange"], kind=MSO_SHAPE.OVAL, name=f"رقم {i+1}")
    ip = fit_pic(s, img, x + 1.62, y + .82, 2.4, 1.35, alt=lab, sname=f"صورة {lab}")
    lt = text(s, lab, x + .1, y + 1.5, 3.05, 0.5, size=22, color=C["soil"], name=f"نص {lab}")
    steps = [("zoom", cd, 0, "pop"), ("fade", num, 100), ("zoom", ip, 200), ("fade", lt, 400)]
    if i in (0, 1):   ar = arrow(s, x - .5, y + .82, .42, .4, col=C["orange"], name=f"سهم {i+1}")
    elif i == 2:      ar = arrow(s, x + 1.43, y + 2.1, .4, .42, kind=MSO_SHAPE.DOWN_ARROW, col=C["orange"], name=f"سهم {i+1}")
    elif i in (3, 4): ar = arrow(s, x + 3.33, y + .82, .42, .4, kind=MSO_SHAPE.RIGHT_ARROW, col=C["orange"], name=f"سهم {i+1}")
    else:             ar = None
    if i: a.click(*steps)
    else: a.click(*steps)
    if ar is not None: a.main[-1] = (False, tuple(steps) + (("fade", ar, 600),))
q9 = bubble(s, "هل الخبز مصدره نباتي أم حيواني؟", 1.55, 5.95, 6.0, 0.7, size=22, line=C["orange"], tail=(-0.2, -0.9), name="سؤال الخبز")
a9 = text(s, "نباتي، من القمح!", 7.8, 5.98, 2.9, 0.65, size=22, color=C["white"], fill=C["leaf"], radius=.5, name="إجابة الخبز")
a.click(("zoom", q9, 0, "pop"))
a.click(("zoom", a9, 0, "applause"))
a.write()
notes(s, "رحلة الخبز خطوة خطوة: زراعة القمح ← الحصاد ← الطحن في المطحنة ← الدقيق ← العجين ← الخبز. مع كل نقرة تظهر خطوة جديدة.\n"
         "في النهاية اسألي: هل الخبز مصدره نباتي أم حيواني؟ ثم أظهري الإجابة.")

# ================================================================= 10 — where does milk come from
s = new_slide("sky", "wipe"); a = Anim(s)
title(s, "من أين يأتي الحليب؟", C["sky"])
M10 = [("cow", "البقرة", "moo"), ("milking", "حلب البقرة", "pop"), ("factory", "مصنع الحليب ومعالجته", "pop"),
       ("milk_bottles", "التعبئة", "pop"), ("store", "المتجر", "pop"), ("house", "المنزل", "correct")]
mcols = [C["green"], C["sky"], C["grape"], C["orange"], C["tomato"], C["berry"]]
pos10 = [(11.05 - i * 2.1, 1.4 if i % 2 == 0 else 2.55) for i in range(6)]
for i in range(5):  # dotted road between stations (drawn first, below the circles)
    (x1, y1), (x2, y2) = pos10[i], pos10[i + 1]
    ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1 + .9), Inches(y1 + .9), Inches(x2 + .9), Inches(y2 + .9))
    ln.line.color.rgb = rgb("90A4AE"); ln.line.width = Pt(5); ln.line.dash_style = MSO_LINE_DASH_STYLE.ROUND_DOT; ln.name = f"طريق {i+1}"
for i, ((img, lab, snd), (x, y)) in enumerate(zip(M10, pos10)):
    ci = box(s, x, y, 1.8, 1.8, fill=C["white"], line=mcols[i], lw=5, kind=MSO_SHAPE.OVAL, name=f"محطة {i+1}")
    ip = fit_pic(s, img, x + .9, y + .9, 1.3, 1.15, alt=lab, sname=f"صورة {lab}")
    lt = text(s, lab, x - .25, y + 1.85, 2.3, 0.75, size=18, color=mcols[i], name=f"نص {lab}")
    a.click(("zoom", ci, 0), ("zoom", ip, 150, snd), ("fade", lt, 350))
q10 = bubble(s, "كيف يصل الحليب إلى منزلنا؟", 3.9, 5.3, 5.5, 0.72, size=24, line=C["sky"], tail=(0.0, -0.9), name="سؤال الحليب")
a10 = text(s, "من البقرة إلى المصنع، ثم المتجر، ثم إلى بيتنا.", 2.65, 6.1, 8.0, 0.62, size=22, color=C["white"], fill=C["sky"], radius=.5, name="إجابة الحليب")
a.click(("zoom", q10, 0, "pop"))
a.click(("zoom", a10, 0, "applause"))
a.write()
notes(s, "رحلة الحليب: البقرة ← حلب البقرة ← مصنع الحليب (تنظيفه وتعقيمه) ← التعبئة في العبوات ← المتجر ← منزلنا.\n"
         "مع كل نقرة تظهر محطة جديدة على الطريق. ثم اسألي: كيف يصل الحليب إلى منزلنا؟")

# ================================================================= 11 — food journey to our table
s = new_slide("meadow", "push"); a = Anim(s)
title(s, "رحلة الغذاء إلى مائدتنا", C["green"])
J11 = [("barn", "المزرعة"), ("crate", "الحصاد وجمع المنتجات"), ("truck", "النقل"), ("store", "المتجر"), ("house", "المنزل"), ("table", "المائدة")]
for i, (img, lab) in enumerate(J11):
    x = 11.08 - i * 2.13
    cd = box(s, x, 1.4, 1.8, 2.25, fill=C["white"], line=C["leaf"], lw=3.5, radius=.15, name=f"مرحلة {lab}")
    ip = fit_pic(s, img, x + .9, 2.15, 1.55, 1.2, alt=lab, sname=f"صورة {lab}")
    lt = text(s, lab, x + .05, 2.85, 1.7, 0.75, size=16, color=C["green"], name=f"نص {lab}")
    steps = [("right", cd, 0, "pop" if i < 5 else "correct"), ("right", ip, 0), ("right", lt, 0)]
    if i < 5:
        ar = arrow(s, x - .3, 2.35, .28, .36, col=C["orange"], name=f"سهم {i+1}"); steps.append(("fade", ar, 650))
    a.click(*steps)
roles_t = text(s, "مَن يساعد في رحلة الغذاء؟", 3.95, 3.85, 5.45, 0.6, size=24, color=C["white"], fill=C["orange"], radius=.5, name="عنوان الأدوار")
a.click(("zoom", roles_t, 0, "pop"))
R11 = [("farmer", "المزارع", "يزرع ويحصد"), ("worker", "العامل", "يجمع ويعبّئ"), ("driver", "السائق", "ينقل الغذاء"), ("seller", "البائع", "يبيع لنا الغذاء")]
rcols = [C["green"], C["orange"], C["sky"], C["berry"]]
for i, (img, nm, ds) in enumerate(R11):
    x = 9.95 - i * 3.13
    cd = box(s, x, 4.6, 2.9, 2.05, fill=C["white"], line=rcols[i], lw=3.5, radius=.15, name=f"دور {nm}")
    ip = fit_pic(s, img, x + 2.25, 5.62, 1.2, 1.9, alt=nm, sname=f"صورة {nm}")
    t_ = text(s, [[(nm, (rcols[i], 24), True)], [(ds, (C["ink"], 17), True)]], x + .08, 4.75, 1.65, 1.75, size=22, name=f"نص {nm}")
    a.click(("up", cd, 0, "pop"), ("up", ip, 100), ("fade", t_, 300))
a.write()
notes(s, "تابعوا رحلة الغذاء: من المزرعة ← الحصاد وجمع المنتجات ← النقل بالشاحنة ← المتجر ← المنزل ← المائدة.\n"
         "ثم تعرّفوا على من يساعد في هذه الرحلة: المزارع والعامل والسائق والبائع. اسألي: كيف نشكر هؤلاء؟ (نحافظ على الطعام ولا نرميه).")

# ================================================================= 12 — game: sort the food (triggers + motion paths)
s = new_slide("leaf", "zoom"); a = Anim(s)
title(s, "لعبة: صنّف الغذاء", C["green"])
BASK = {"plant": (7.2, "المصدر النباتي", C["leaf"], "leaf_badge"), "animal": (1.9, "المصدر الحيواني", C["orange"], "animal_badge")}
for k, (x, lab, col, badge) in BASK.items():
    pic(s, "basket_empty", x, 3.72, w=4.2, alt=f"سلة {lab}", sname=f"سلة {lab}")
    text(s, lab, x + 1.05, 5.55, 2.85, 0.58, size=22, color=C["white"], fill=col, radius=.5, name=f"اسم سلة {lab}")
    pic(s, badge, x + .2, 5.4, h=.85, alt=lab)
G12 = [("apple", "plant"), ("egg", "animal"), ("milk", "animal"), ("carrot", "plant"), ("dates", "plant"), ("fish", "animal"), ("wheat", "plant")]
slots = {"plant": [(7.95, 4.2), (8.95, 4.05), (9.95, 4.2), (10.9, 4.1)], "animal": [(2.75, 4.15), (4.0, 4.05), (5.25, 4.15)]}
used = {"plant": 0, "animal": 0}
for i, (img, src) in enumerate(G12):
    x = 11.5 - i * 1.83
    tile = box(s, x, 1.35, 1.6, 1.25, fill=C["white"], line=C["sky"], lw=3, radius=.2, name=f"بطاقة {img}")
    fp = fit_pic(s, img, x + .8, 1.97, 1.3, 1.0, alt=img, sname=f"غذاء {img}")
    b_pl = text(s, "نباتي", x, 2.67, 1.6, 0.4, size=16, color=C["white"], fill=C["leaf"], radius=.5, name=f"زر نباتي {img}")
    b_an = text(s, "حيواني", x, 3.12, 1.6, 0.4, size=16, color=C["white"], fill=C["orange"], radius=.5, name=f"زر حيواني {img}")
    star = pic(s, "star", x + 1.2, 1.15, h=.6, alt="نجمة", sname=f"نجمة {img}")
    cross = pic(s, "cross", x + 1.2, 1.15, h=.55, alt="حاول مرة أخرى", sname=f"خطأ {img}")
    sx, sy = slots[src][used[src]]; used[src] += 1
    cx, cy = center_of(fp)
    good, bad = (b_pl, b_an) if src == "plant" else (b_an, b_pl)
    a.on(good, (("move", (sx - cx) / SW_, (sy - cy) / SH_), fp, 0, "applause"), ("zoom", star, 0), ("out", good, 300), ("out", bad, 300))
    a.on(bad, ("zoom", cross, 0, "tryagain"), ("pulse", bad, 0), ("out", cross, 1300))
a.write()
notes(s, "لعبة التصنيف: يختار الطفل لكل طعام «نباتي» أو «حيواني» (انقري على الزر الذي يختاره).\n"
         "الإجابة الصحيحة: تنتقل صورة الطعام إلى السلة المناسبة مع تصفيق ونجمة. الإجابة الخاطئة: علامة حمراء وصوت «حاول مرة أخرى».\n"
         "تطبيق عملي: أحضري سلتين وأطعمة حقيقية، وليصنّف الأطفال الأطعمة بأيديهم، ثم قارنوا إجاباتهم باللعبة.")

# ================================================================= 13 — game: who am I? (silhouettes)
s = new_slide("earth", "push"); a = Anim(s)
title(s, "لعبة: من أنا؟", C["grape"])
R13 = [("أنا حيوان أعطيك الحليب، فمن أنا؟", "cow", "البقرة", "moo"), ("أنا شجرة أعطيك التمر، فمن أنا؟", "palm_tree", "النخلة", "magic"),
       ("أنا حيوان أعطيك البيض، فمن أنا؟", "hen", "الدجاجة", "cluck"), ("أنا نبات نصنع من حبوبي الخبز، فمن أنا؟", "wheat_field", "القمح", "magic")]
cols13 = [C["green"], C["barn"], C["orange"], C["wheatc"]]
for i, (rq, img, ans, snd) in enumerate(R13):
    x, y = (6.85 if i % 2 == 0 else 0.5), (1.45 if i < 2 else 4.1)
    cd = box(s, x, y, 5.95, 2.45, fill=C["white"], line=cols13[i], lw=4, radius=.15, name=f"لغز {i+1}")
    qt = text(s, rq, x + 2.45, y + .15, 3.35, 2.15, size=24, color=C["ink"], align="r", name=f"نص اللغز {i+1}")
    sil = fit_pic(s, f"sil_{img}", x + 1.25, y + 1.0, 2.1, 1.6, alt="ظل غامض", sname=f"ظل {i+1}")
    real = fit_pic(s, img, x + 1.25, y + 1.0, 2.1, 1.6, alt=ans, sname=f"إجابة {i+1}")
    al = text(s, ans, x + .3, y + 1.85, 1.9, 0.5, size=20, color=C["white"], fill=cols13[i], radius=.5, name=f"اسم الإجابة {i+1}")
    steps = (("out", sil, 0), ("zoom", real, 100, snd), ("zoom", al, 400, "applause" if snd == "magic" else None))
    for trig in (cd, qt, sil):
        a.on(trig, *steps)
a.write()
notes(s, "اقرئي اللغز بصوت مشوّق، ودعي الأطفال يخمّنون من خلال الظل. ثم انقري على بطاقة اللغز لتظهر الصورة الحقيقية والإجابة مع الصوت.\n"
         "تعليم عن بُعد: يكتب الأطفال إجاباتهم في المحادثة قبل أن تنقري.")

# ================================================================= 14 — thinking & inquiry (flip cards)
s = new_slide("sky", "push"); a = Anim(s)
title(s, "نفكّر ونستقصي", C["sky"])
Q14 = [("كيف نحصل على الغذاء من النباتات؟", "harvest"), ("لماذا نحتاج إلى المزارع؟", "farmer"), ("ماذا لو لم تكن لدينا مزارع؟", "farm_icon"),
       ("أين ينمو الجزر؟", "carrot_soil"), ("هل الحليب مصدره نباتي؟", "cow"), ("كيف يصل الغذاء إلى منزلنا؟", "truck"), ("ماذا يمكن أن نزرع في حديقة منزلنا؟", "planting")]
n7 = "١٢٣٤٥٦٧"; c14 = [C["tomato"], C["orange"], C["green"], C["sky"], C["grape"], C["berry"], C["soil"]]
for i, (q, img) in enumerate(Q14):
    x, y = ((9.95 - i * 3.1), 1.4) if i < 4 else ((8.4 - (i - 4) * 3.1), 4.1)
    back = text(s, [[(n7[i], C["white"], True)], [("؟", C["white"], True)]], x, y, 2.9, 2.5, size=50, fill=c14[i], radius=.15, spacing=.9, name=f"بطاقة مقلوبة {n7[i]}")
    front = box(s, x, y, 2.9, 2.5, fill=C["white"], line=c14[i], lw=4, radius=.15, name=f"سؤال {n7[i]}")
    im = fit_pic(s, img, x + 1.45, y + .62, 1.6, .95, alt=q, sname=f"صورة سؤال {n7[i]}")
    qt = text(s, q, x + .1, y + 1.15, 2.7, 1.25, size=19, color=c14[i], name=f"نص سؤال {n7[i]}")
    a.on(back, ("out", back, 0, "pop"), ("zoom", front, 150), ("zoom", im, 300), ("fade", qt, 400))
a.write()
notes(s, "يختار الطفل رقمًا، فتنقر المعلمة على البطاقة لتنقلب ويظهر السؤال. ناقشي الأطفال واستمعي لأفكارهم، وشجعيهم على الإجابة بجمل كاملة.")

# ================================================================= 15 — vocabulary + closing
s = new_slide("meadow", "zoom"); a = Anim(s)
title(s, "مراجعة المفردات", C["green"])
V15 = [("basket", "الغذاء"), ("barn", "المزرعة"), ("farmer", "المزارع"), ("plants_group", "المصدر النباتي"),
       ("animals_group", "المصدر الحيواني"), ("planting", "الزراعة"), ("harvest", "الحصاد"), ("crate", "المحصول")]
vcols = [C["green"], C["barn"], C["orange"], C["leaf"], C["orange"], C["soil"], C["wheatc"], C["tomato"]]
for i, (img, w_) in enumerate(V15):
    x, y = 9.95 - (i % 4) * 3.1, (1.4 if i < 4 else 4.05)
    cd = box(s, x, y, 2.9, 2.45, fill=C["white"], line=vcols[i], lw=4, radius=.15, name=f"بطاقة {w_}")
    ip = fit_pic(s, img, x + 1.45, y + .92, 2.4, 1.5, alt=w_, sname=f"صورة {w_}")
    lt = text(s, w_, x + .1, y + 1.75, 2.7, 0.6, size=24, color=vcols[i], name=f"كلمة {w_}")
    a.click(("zoom", cd, 0, "pop"), ("zoom", ip, 150), ("fade", lt, 300))
ov = box(s, 0.45, 0.35, 12.43, 6.8, fill=C["green"], line=C["sun"], lw=6, radius=.08, name="لوحة الختام")
c_t = text(s, [[("الحمد لله على نعمة الغذاء", C["sun"], True)], [("نحافظ عليه ولا نهدره", C["white"], True)]], 2.2, 0.75, 8.95, 2.3, size=46, spacing=1.15, name="عبارة الختام")
c_kids = pic(s, "girl_happy", 0.95, 2.6, h=3.6, alt="طفلة سعيدة"); c_boy = pic(s, "boy_wave", 10.25, 2.6, h=3.6, alt="طفل يلوّح")
c_tab = fit_pic(s, "table", 6.67, 4.15, 3.6, 2.2, alt="مائدة الطعام")
c_who = text(s, TEACHER, 3.9, 5.75, 5.55, 0.65, size=26, color=C["green"], fill=C["white"], radius=.5, name="المعلمة - الختام")
c_home = text(s, "البداية ↻", 5.92, 6.5, 1.5, 0.5, size=16, color=C["green"], fill=C["sun"], radius=.5, name="زر البداية")
NAV.append((c_home, 0))
a.click(("zoom", ov, 0, "tada"), ("zoom", c_t, 400), ("up", c_kids, 600), ("up", c_boy, 700), ("zoom", c_tab, 900, "applause"), ("fade", c_who, 1300), ("fade", c_home, 1500))
a.write()
notes(s, "مع كل نقرة تظهر مفردة مع صورتها، ويرددها الأطفال. النقرة الأخيرة تُظهر عبارة الختام: «الحمد لله على نعمة الغذاء، نحافظ عليه ولا نهدره».")

# ---------------------------------------------------------------- navigation + transitions
for i, sl in enumerate(SLIDES):
    nav(sl, i)
    transition(sl, sl._trans)
sp_tree = SLIDES[14].shapes._spTree
for shp in [ov, c_t, c_kids, c_boy, c_tab, c_who, c_home]:
    sp_tree.remove(shp._element); sp_tree.append(shp._element)
for (shape, target) in NAV:
    shape.click_action.target_slide = SLIDES[target]
assert len(SLIDES) == TOTAL
prs.save(OUT)
print("saved", OUT.name)
