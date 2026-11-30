# -*- coding: utf-8 -*-
"""风格样张生成器 · 1080x1440 (3:4)

用法: python sampler.py [cartoon whiteboard chalk marker note stick line all]
"""
import os
import sys
import math

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from handkit import *  # noqa

HERE = os.path.dirname(os.path.abspath(__file__))
TITLE = "商人的眼睛"
SUB = "日常里的 10 个赚钱动作"

CSS = """
@font-face{font-family:"LC";src:url("fonts/LongCang-Regular.ttf") format("truetype")}
@font-face{font-family:"MS";src:url("fonts/MaShanZheng-Regular.ttf") format("truetype")}
@font-face{font-family:"ZW";src:url("fonts/ZCOOLXiaoWei-Regular.ttf") format("truetype")}
@font-face{font-family:"KL";src:url("fonts/ZCOOLKuaiLe-Regular.ttf") format("truetype");font-weight:400}
@font-face{font-family:"NS";src:url("fonts/NotoSansSC-VF.ttf") format("truetype");font-weight:100 900}
@font-face{font-family:"IN";src:url("fonts/Inter-Variable.ttf") format("truetype");font-weight:100 900}
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{
 --kai:"LC","Long Cang",serif;
 --brush:"MS","Ma Shan Zheng",serif;
 --kai2:"ZW","ZCOOL XiaoWei",serif;
 --you:"KL","ZCOOL KuaiLe",sans-serif;
 --print:"NS","Noto Sans SC",sans-serif;
 --mono:"IN","Inter",sans-serif;
}
html,body{background:#2b2926}
body{-webkit-font-smoothing:antialiased}
.card{position:relative;width:1080px;height:1440px;overflow:hidden}
.card .art{position:absolute;inset:0;width:1080px;height:1440px;display:block}
.grain{position:absolute;inset:0;background:#8a8a8a;filter:url(#grainF);opacity:.09;
 mix-blend-mode:multiply;pointer-events:none}
"""

DEFS = """<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<filter id="grainF"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="4" stitchTiles="stitch"/>
<feColorMatrix type="saturate" values="0"/></filter>
<filter id="chalkF" x="-10%" y="-10%" width="120%" height="120%">
<feTurbulence type="fractalNoise" baseFrequency=".06" numOctaves="3" seed="7" result="n"/>
<feDisplacementMap in="SourceGraphic" in2="n" scale="3.4" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="roughF" x="-5%" y="-5%" width="110%" height="110%">
<feTurbulence type="fractalNoise" baseFrequency=".02" numOctaves="2" seed="3" result="n"/>
<feDisplacementMap in="SourceGraphic" in2="n" scale="1.8" xChannelSelector="R" yChannelSelector="G"/></filter>
</defs></svg>"""


def wrap(cid, inner, bg="#FFFFFF", grain=True, cls=""):
    return (f'<div class="card {cls}" id="{cid}">{svg(inner, bg)}'
            f'{"" if not grain else "<div class=\'grain\'></div>"}</div>')


# =====================================================================
# 1. 卡通动画
# =====================================================================
def cartoon():
    r = rng(11)
    YEL, ORA, BLU, INK, SKIN, PAPER = "#FFC93C", "#FF6B4A", "#3D7DF0", "#141414", "#FFD9A8", "#FFF3D6"
    s = []
    # 背景：弧形色带 + 网点
    s.append(f'<path d="M0 0H1080V326Q540 446 0 326Z" fill="{ORA}"/>')
    # 星芒
    for cx, cy, rr in ((112, 566, 30), (966, 640, 38), (168, 1162, 24)):
        s.append(f'<path d="M{cx} {cy - rr}L{cx + rr * .26} {cy - rr * .26}L{cx + rr} {cy}'
                 f'L{cx + rr * .26} {cy + rr * .26}L{cx} {cy + rr}L{cx - rr * .26} {cy + rr * .26}'
                 f'L{cx - rr} {cy}L{cx - rr * .26} {cy - rr * .26}Z" fill="{INK}"/>')
    s.append(dots(60, 1310, 18, 4, 34, 3, INK, .18))
    s.append(dots(760, 120, 8, 3, 30, 3, "#FFFFFF", .45))
    # 装饰
    # 胶囊标签
    s.append(f'<rect x="70" y="86" width="300" height="66" rx="33" fill="{INK}"/>')
    s.append(tx(220, 132, "EP.01 · 搞钱系统", 29, "#FFFFFF", 700, "middle", ".06em", fam="var(--you)"))
    # 标题（描边大字）
    s.append(tx(540, 300, TITLE, 138, YEL, 900, "middle", ".02em", fam="var(--you)", sc=INK, sw=16))
    s.append(tx(540, 436, SUB, 40, INK, 700, "middle", ".04em", fam="var(--you)"))
    # 卡通小人
    s.append(f'<g stroke="{INK}" stroke-width="11" stroke-linejoin="round" stroke-linecap="round">')
    # 腿
    s.append(f'<path d="M498 1010L494 1112" stroke-width="40" stroke="{INK}"/>')
    s.append(f'<path d="M584 1010L590 1112" stroke-width="40" stroke="{INK}"/>')
    s.append(f'<path d="M498 1010L494 1112" stroke-width="22" stroke="{BLU}"/>')
    s.append(f'<path d="M584 1010L590 1112" stroke-width="22" stroke="{BLU}"/>')
    # 鞋
    for x in (478, 574):
        s.append(f'<path d="M{x} 1114q0 26 30 26h22q14 0 14-16v-14z" fill="{INK}"/>')
    # 身体
    s.append(f'<path d="M452 812q0 -34 34 -34h108q34 0 34 34v186q0 26 -26 26H478q-26 0 -26 -26z" fill="{BLU}"/>')
    # 手臂
    s.append(f'<path d="M470 878L400 964" stroke-width="44" stroke="{INK}"/>')
    s.append(f'<path d="M612 872L692 906" stroke-width="44" stroke="{INK}"/>')
    s.append(f'<path d="M470 878L400 964" stroke-width="26" stroke="{BLU}"/>')
    s.append(f'<path d="M612 872L692 906" stroke-width="26" stroke="{BLU}"/>')
    s.append(f'<circle cx="396" cy="972" r="28" fill="{SKIN}"/>')
    s.append(f'<circle cx="700" cy="908" r="28" fill="{SKIN}"/>')
    # 头
    s.append(f'<circle cx="540" cy="690" r="120" fill="{SKIN}"/>')
    # 头发
    s.append(f'<path d="M424 672q6 -122 116 -122t116 122q-30 -30 -74 -30t-84 22z" fill="{INK}"/>')
    # 眼
    s.append(f'<circle cx="498" cy="700" r="30" fill="#FFFFFF" stroke-width="9"/>')
    s.append(f'<circle cx="586" cy="700" r="30" fill="#FFFFFF" stroke-width="9"/>')
    s.append(f'<circle cx="504" cy="706" r="13" fill="{INK}" stroke="none"/>')
    s.append(f'<circle cx="592" cy="706" r="13" fill="{INK}" stroke="none"/>')
    # 嘴
    s.append(f'<path d="M508 762q32 30 64 0" fill="none" stroke-width="10"/>')
    # 手里的金币
    s.append(f'<circle cx="742" cy="874" r="62" fill="{YEL}" stroke-width="11"/>')
    s.append(f'<circle cx="742" cy="874" r="46" fill="none" stroke-width="5" opacity=".45"/>')
    s.append('</g>')
    s.append(tx(742, 902, "¥", 62, INK, 900, "middle", "0", fam="var(--you)"))
    # 对话气泡
    s.append(f'<path d="M656 452H944Q970 452 970 478V576Q970 602 944 602H742L652 662L690 602H656'
             f'Q630 602 630 576V478Q630 452 656 452Z" fill="#FFFFFF" stroke="{INK}" stroke-width="9" '
             f'stroke-linejoin="round"/>')
    s.append(tx(800, 516, "你走在街上", 33, INK, 700, "middle", ".03em", fam="var(--you)"))
    s.append(tx(800, 566, "什么都看不见？", 33, INK, 700, "middle", ".03em", fam="var(--you)"))
    # 底部色块
    s.append(f'<rect x="0" y="1206" width="1080" height="234" fill="{INK}"/>')
    s.append(tx(540, 1298, "差别不在智商", 46, YEL, 900, "middle", ".06em", fam="var(--you)"))
    s.append(tx(540, 1362, "在于你眼睛上戴的滤镜", 40, "#FFFFFF", 700, "middle", ".05em", fam="var(--you)"))
    return wrap("s01", "".join(s), PAPER)


# =====================================================================
# 2. 白板（白底 + 马克笔手写）
# =====================================================================
def whiteboard():
    r = rng(22)
    INK, BLU, RED = "#23262B", "#1F5FBF", "#D0342C"
    s = []
    # 淡网格
    for i in range(19):
        s.append(f'<line x1="{i * 60}" y1="0" x2="{i * 60}" y2="1440" stroke="#DDE6EE" stroke-width="1"/>')
    for j in range(25):
        s.append(f'<line x1="0" y1="{j * 60}" x2="1080" y2="{j * 60}" stroke="#DDE6EE" stroke-width="1"/>')
    # 顶部标签
    s.append(tx(74, 96, "WHITEBOARD / 01", 22, "#9AA6B2", 600, "start", ".24em", fam="var(--mono)"))
    s.append(hline(74, 118, 1006, 118, r, 1.2, 2, "#C3CEDA", 1))
    # 标题
    s.append(tx(84, 300, TITLE, 124, INK, 400, "start", ".04em", fam="var(--kai)", rot=-1.4, bold=1.8))
    s.append(hunderline(88, 330, 620, r, 4, 7, BLU, .85, 6))
    # 红笔圈住"眼睛"
    s.append(hcircle(602, 252, 152, r, 4, 5, RED, .9, start=-2.7, sweep=6.3))
    # 副标
    s.append(tx(88, 410, SUB, 44, BLU, 400, "start", ".06em", fam="var(--kai)", rot=-.6))
    # 三条要点 + 手绘勾选框
    items = [
        ("01", "同事花 198 买了个写作营", "他为什么愿意掏钱？"),
        ("02", "产品卖的不是功能", "是周五晚上的那口松弛"),
        ("03", "看懂别人的欲望", "你就能复刻他们的需求"),
    ]
    y0 = 560
    for i, (no, l1, l2) in enumerate(items):
        y = y0 + i * 208
        s.append(hbox(84, y - 52, 56, 56, r, 2.6, 5, BLU, 1, over=6))
        if i < 2:
            s.append(hcheck(98, y - 40, 32, r, 6, BLU))
        s.append(tx(180, y - 4, l1, 46, INK, 400, "start", ".03em", fam="var(--kai)"))
        s.append(tx(180, y + 56, l2, 40, "#6C7783", 400, "start", ".03em", fam="var(--kai)"))
    # 红笔圈住关键词
    s.append(hcircle(512, 790, 96, r, 4, 5, RED, .85, start=-2.2, sweep=6.0))
    # 底部箭头 + 结论
    s.append(harrow(150, 1230, 470, 1230, r, 2, 6, INK, 1, 26, 10))
    s.append(hbox(500, 1168, 500, 128, r, 3, 6, INK, 1, over=10))
    s.append(tx(750, 1256, "看懂欲望 = 复刻需求", 40, INK, 400, "middle", ".03em", fam="var(--kai)"))
    return wrap("s02", "".join(s), "#FDFDFB")


# =====================================================================
# 3. 黑板粉笔
# =====================================================================
def chalkboard():
    r = rng(33)
    W_ = "#F4F1E8"
    YEL, PNK = "#F7DE7A", "#F0A6A0"
    s = []
    # 擦痕
    s.append('<ellipse cx="300" cy="1150" rx="420" ry="160" fill="#FFFFFF" opacity=".035"/>')
    s.append('<ellipse cx="820" cy="420" rx="330" ry="120" fill="#FFFFFF" opacity=".03"/>')
    s.append('<ellipse cx="560" cy="760" rx="500" ry="200" fill="#FFFFFF" opacity=".022"/>')
    # 外框（木框感）
    s.append(f'<rect x="34" y="34" width="1012" height="1372" fill="none" stroke="#5A4A38" stroke-width="14"/>')
    s.append(f'<rect x="56" y="56" width="968" height="1328" fill="none" stroke="#8B7355" stroke-width="3" opacity=".8"/>')
    s.append('<g filter="url(#chalkF)">')
    # 标签
    s.append(tx(96, 132, "CHALK TALK · NO.01", 22, "#C9C4B4", 400, "start", ".26em", fam="var(--mono)"))
    # 标题
    s.append(tx(96, 320, TITLE, 130, W_, 400, "start", ".05em", fam="var(--kai)", rot=-1.2, bold=1.2))
    s.append(hunderline(100, 352, 700, r, 5, 8, YEL, .9, 7))
    # 副标
    s.append(tx(100, 440, SUB, 46, YEL, 400, "start", ".06em", fam="var(--kai)"))
    # 手绘框 + 要点
    s.append(hbox(88, 530, 904, 330, r, 4, 6, W_, .9, over=14))
    s.append(tx(140, 610, "两种眼睛", 52, PNK, 400, "start", ".05em", fam="var(--kai)"))
    s.append(tx(140, 692, "左边：只看得见「活儿」", 44, W_, 400, "start", ".03em", fam="var(--kai)"))
    s.append(tx(140, 760, "右边：看见「谁愿意为它掏钱」", 44, W_, 400, "start", ".03em", fam="var(--kai)"))
    s.append(tx(140, 828, "同一块招牌，两个世界", 40, "#B9B3A3", 400, "start", ".03em", fam="var(--kai)"))
    # 箭头
    s.append(harrow(540, 892, 540, 1002, r, 2, 7, YEL, .95, 30, -12))
    # 结论
    s.append(tx(540, 1128, "不是天赋的差距", 52, W_, 400, "middle", ".05em", fam="var(--kai)"))
    s.append(tx(540, 1206, "是滤镜的差距", 64, YEL, 400, "middle", ".08em", fam="var(--kai)"))

    # 粉笔圈
    s.append(hcircle(540, 1172, 152, r, 5, 6, PNK, .72, start=-2.2, sweep=5.9))
    s.append('</g>')
    # 粉笔灰
    s.append(dots(96, 1290, 26, 3, 34, 2.2, "#FFFFFF", .10))
    return wrap("s03", "".join(s), "#22302A")



# =====================================================================
# 4. 马克笔（荧光高亮 + 手写粗体）
# =====================================================================
def marker():
    r = rng(44)
    INK, HY, HC, RED = "#1C1A17", "#FFE24A", "#8EE3D2", "#D8452F"
    s = []
    s.append(tx(74, 92, "MARKER NOTE / 01", 22, "#A2988A", 600, "start", ".24em", fam="var(--mono)"))
    # 荧光划痕（歪的四边形，像一次刷过）
    s.append(f'<path d="M66 214L742 198L748 340L72 356Z" fill="{HY}" opacity=".75"/>')
    s.append(tx(84, 316, TITLE, 126, INK, 400, "start", ".04em", fam="var(--kai)", rot=-1.1, bold=2.6))
    s.append(tx(92, 428, SUB, 48, RED, 400, "start", ".06em", fam="var(--kai)"))
    # 正文三行，关键词加荧光
    lines = [("同事花 ", "198", " 买了个写作营", 0),
             ("你别光看热闹，要问 ", "为什么", " 掏钱", 0),
             ("产品卖的其实是 ", "情绪价值", "", 0)]
    y0 = 560
    for i, (a, b, c_, _x) in enumerate(lines):
        y = y0 + i * 118
        wA = textw(a, 46)
        wB = textw(b, 46)
        s.append(tx(84, y, a, 46, INK, 400, "start", ".02em", fam="var(--kai)", tl=wA))
        s.append(f'<rect x="{84 + wA - 5}" y="{y - 43}" width="{wB + 10}" height="55" fill="{HY}" opacity=".8" '
                 f'transform="rotate(-.6 {84 + wA:.1f} {y:.1f})"/>')
        s.append(tx(84 + wA, y, b, 46, INK, 400, "start", ".02em", fam="var(--kai)", tl=wB))
        if c_:
            s.append(tx(84 + wA + wB, y, c_, 46, INK, 400, "start", ".02em", fam="var(--kai)", tl=textw(c_, 46)))
    # 手绘框 + 圈
    s.append(hbox(70, 468, 940, 460, r, 3.5, 5, INK, .85, over=10))
    s.append(hcircle(505, 556, 100, r, 4, 5, RED, .85, start=-2.4, sweep=6.2))
    # 结论
    s.append(harrow(540, 990, 540, 1092, r, 2, 7, INK, 1, 28, 8))
    s.append(f'<path d="M84 1128L960 1116L964 1246L88 1258Z" fill="{HC}" opacity=".85"/>')
    s.append(tx(96, 1216, "看懂欲望 = 复刻需求", 62, INK, 400, "start", ".04em", fam="var(--kai)"))
    s.append(tx(96, 1330, "把生活变成你的实验室", 40, "#6E6559", 400, "start", ".05em", fam="var(--kai)"))
    return wrap("s04", "".join(s), "#FCF8F0")


# =====================================================================
# 5. 视觉笔记（sketchnote：图标 + 分区 + 箭头）
# =====================================================================
def note():
    r = rng(55)
    INK, RED, BLU, GRN = "#211E1A", "#C93F2B", "#2C5FA8", "#3F7A55"
    s = []
    s.append(dots(52, 64, 30, 40, 34, 1.8, "#C9BFA8", .8))
    # 顶部手绘横幅
    s.append(f'<path d="M96 96H984L1000 168H80Z" fill="{INK}"/>')
    s.append(tx(540, 152, "商人的眼睛 · 10 个动作", 44, "#F8F1DF", 400, "middle", ".08em", fam="var(--kai)"))
    # 中心句
    s.append(tx(540, 268, "看见别人看不见的", 74, INK, 400, "middle", ".06em", fam="var(--kai2)"))
    s.append(hunderline(220, 296, 860, r, 5, 6, RED, .85, 6))
    # 2x2 卡片
    cards = [
        (78, 372, "钱", "别人花钱的动作", "他为什么愿意掏钱？", RED),
        (566, 372, "眼", "特殊场景", "谁最缺时间", BLU),
        (78, 800, "拆", "拆解服务", "你吃的是奶茶", GRN),
        (566, 800, "看", "倒推模型", "复刻他的路径", RED),
    ]
    for x, y, ic, t1, t2, c in cards:
        s.append(hbox(x, y, 436, 380, r, 4, 5, INK, 1, over=12))
        s.append(hcircle(x + 92, y + 100, 62, r, 3, 5, c, 1, start=-2.1, sweep=6.0))
        s.append(tx(x + 92, y + 122, ic, 58, c, 400, "middle", ".02em", fam="var(--kai)"))
        s.append(tx(x + 186, y + 108, t1, 35, INK, 400, "start", ".02em", fam="var(--kai)"))
        s.append(tx(x + 40, y + 240, t2, 38, "#6E6559", 400, "start", ".03em", fam="var(--kai)"))
    # 连接箭头
    s.append(harrow(300, 762, 300, 792, r, 1.4, 4, INK, .6, 14))
    s.append(harrow(786, 762, 786, 792, r, 1.4, 4, INK, .6, 14))
    s.append(harrow(524, 560, 556, 560, r, 1.4, 4, INK, .55, 14))
    s.append(harrow(524, 990, 556, 990, r, 1.4, 4, INK, .55, 14))
    # 底部
    s.append(tx(540, 1290, "满大街都是黄金", 66, INK, 400, "middle", ".09em", fam="var(--kai)"))
    s.append(hunderline(360, 1316, 730, r, 5, 5, RED, .8, 6))
    return wrap("s05", "".join(s), "#F8F1DF")


# =====================================================================
# 6. 火柴人
# =====================================================================
def stickman():
    r = rng(66)
    INK, RED, YEL = "#171717", "#D8452F", "#F2C230"

    def stick(cx, base, h, col=INK, pose="up", w=9):
        hr = h * .125
        o = []
        o.append(f'<circle cx="{cx}" cy="{base - h + hr:.1f}" r="{hr:.1f}" fill="none" stroke="{col}" stroke-width="{w}"/>')
        neck = base - h + hr * 2
        hip = base - h * .44
        o.append(f'<path d="M{cx} {neck:.1f}L{cx} {hip:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
        o.append(f'<path d="M{cx} {hip:.1f}L{cx - h * .17:.1f} {base}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
        o.append(f'<path d="M{cx} {hip:.1f}L{cx + h * .17:.1f} {base}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
        sy = neck + h * .10
        if pose == "up":
            o.append(f'<path d="M{cx} {sy:.1f}L{cx - h * .30:.1f} {sy - h * .20:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
            o.append(f'<path d="M{cx} {sy:.1f}L{cx + h * .26:.1f} {sy - h * .34:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
        elif pose == "push":
            o.append(f'<path d="M{cx} {sy:.1f}L{cx + h * .30:.1f} {sy + h * .02:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
            o.append(f'<path d="M{cx} {sy:.1f}L{cx - h * .26:.1f} {sy + h * .10:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
        return "".join(o)

    s = []
    s.append(tx(74, 96, "STICK FIGURE / 01", 22, "#9E9E9E", 600, "start", ".24em", fam="var(--mono)"))
    s.append(tx(84, 300, TITLE, 126, INK, 400, "start", ".04em", fam="var(--brush)", bold=1.4))
    s.append(tx(88, 392, SUB, 44, "#6E6E6E", 400, "start", ".06em", fam="var(--kai)"))
    s.append(hunderline(88, 316, 700, r, 4, 6, INK, .9, 5))
    # 竖分隔
    s.append(f'<line x1="540" y1="470" x2="540" y2="1120" stroke="{INK}" stroke-width="2" stroke-dasharray="10 12" opacity=".35"/>')
    # 左：低头推磨
    s.append(stick(300, 1040, 380, INK, "push", 10))
    s.append(f'<rect x="392" y="936" width="86" height="86" fill="none" stroke="{INK}" stroke-width="9"/>')
    s.append(tx(300, 1112, "打工人", 40, INK, 400, "middle", ".10em", fam="var(--kai)"))
    s.append(tx(300, 1166, "只看得见「活儿」", 34, "#6E6E6E", 400, "middle", ".04em", fam="var(--kai)"))
    # 右：举手举金币
    s.append(stick(790, 1040, 380, INK, "up", 10))
    s.append(f'<circle cx="889" cy="664" r="46" fill="{YEL}" stroke="{INK}" stroke-width="9"/>')
    s.append(tx(889, 682, "¥", 44, INK, 400, "middle", "0", fam="var(--kai)"))
    s.append(tx(790, 1112, "商人", 40, INK, 400, "middle", ".10em", fam="var(--kai)"))
    s.append(tx(790, 1166, "看见「谁愿意掏钱」", 34, "#6E6E6E", 400, "middle", ".04em", fam="var(--kai)"))
    # 中间大字
    s.append(tx(540, 640, "同", 56, "#C9C9C9", 400, "middle", "0", fam="var(--kai)"))
    s.append(tx(540, 720, "一", 56, "#C9C9C9", 400, "middle", "0", fam="var(--kai)"))
    s.append(tx(540, 800, "条", 56, "#C9C9C9", 400, "middle", "0", fam="var(--kai)"))
    s.append(tx(540, 880, "街", 56, "#C9C9C9", 400, "middle", "0", fam="var(--kai)"))
    # 底部
    s.append(f'<line x1="84" y1="1240" x2="996" y2="1240" stroke="{INK}" stroke-width="3"/>')
    s.append(tx(540, 1322, "差别不在智商，在于滤镜", 48, INK, 400, "middle", ".06em", fam="var(--kai)"))
    return wrap("s06", "".join(s), "#FFFFFF")


# =====================================================================
# 7. 线稿图解（技术图纸感）
# =====================================================================
def lineart():
    r = rng(77)
    INK, BLU, RED = "#1B1B1B", "#2F5FA0", "#C0392B"
    s = []
    # 细网格
    for i in range(28):
        s.append(f'<line x1="{i * 40}" y1="0" x2="{i * 40}" y2="1440" stroke="#E8E8E8" stroke-width="1"/>')
    for j in range(37):
        s.append(f'<line x1="0" y1="{j * 40}" x2="1080" y2="{j * 40}" stroke="#E8E8E8" stroke-width="1"/>')
    # 标题区
    s.append(tx(60, 86, "FIG. 01 — THE MERCHANT'S EYE", 20, INK, 600, "start", ".22em", fam="var(--mono)"))
    s.append(f'<line x1="60" y1="106" x2="1020" y2="106" stroke="{INK}" stroke-width="1.6"/>')
    s.append(tx(60, 176, TITLE, 62, INK, 500, "start", ".02em", fam="var(--print)"))
    s.append(tx(60, 214, SUB, 24, "#6E6E6E", 400, "start", ".04em", fam="var(--print)"))
    # 眼球剖面（almond）
    s.append(f'<path d="M140 700Q540 470 940 700Q540 930 140 700Z" fill="none" stroke="{INK}" stroke-width="3.4"/>')
    s.append(f'<circle cx="540" cy="700" r="132" fill="none" stroke="{INK}" stroke-width="3.4"/>')
    s.append(f'<circle cx="540" cy="700" r="58" fill="{INK}"/>')
    s.append(f'<circle cx="540" cy="700" r="132" fill="none" stroke="{BLU}" stroke-width="1.2" stroke-dasharray="6 8"/>')
    # 光路（三条平行线，在角膜折射后汇聚到视网膜点）
    for dy in (-84, 0, 84):
        y0 = 700 + dy
        if dy == 0:
            s.append(f'<path d="M60 700H806" fill="none" stroke="{BLU}" stroke-width="2.2"/>')
        else:
            s.append(f'<path d="M60 {y0}H286L806 700" fill="none" stroke="{BLU}" stroke-width="2.2"/>')
    s.append(hline(806, 660, 806, 740, r, 1, 2.4, RED, 1))
    s.append(f'<circle cx="286" cy="700" r="7" fill="{RED}"/>')
    # 标注
    marks = [(286, 616, 300, 500, "①", "入射光，在角膜第一次折射"),
             (540, 568, 760, 470, "②", "虹膜控制进光量——光圈"),
             (806, 700, 880, 900, "③", "成像点：视网膜上的倒像"),
             (300, 700, 300, 960, "④", "同样的光，不同的人看见不同的东西")]
    for x1, y1, x2, y2, no, txt in marks:
        s.append(hbracket(x1, y1, x2, y2, r, 1, 1.6, INK, .85))
        s.append(f'<circle cx="{x2}" cy="{y2}" r="15" fill="{INK}"/>')
        s.append(tx(x2, y2 + 6, no[0], 16, "#FFFFFF", 600, "middle", "0", fam="var(--mono)"))
        ax = "start" if x2 < 700 else "middle"
        s.append(tx(x2 + (14 if x2 < 700 else 0), y2 - 26, txt, 19, INK, 400, ax, ".02em", fam="var(--print)"))
    # 底部图注
    s.append(f'<line x1="60" y1="1226" x2="1020" y2="1226" stroke="{INK}" stroke-width="1.6"/>')
    s.append(tx(60, 1268, "说明", 17, INK, 700, "start", ".2em", fam="var(--mono)"))
    s.append(tx(60, 1312, "差的不是眼睛，是注意力分配的方式：有人只看物体，有人看物体背后的交易。", 23, "#3A3A3A", 400, "start", ".01em", fam="var(--print)"))
    s.append(tx(60, 1352, "图 01 / 商人的眼睛 / 10 ACTIONS", 16, "#9A9A9A", 400, "start", ".12em", fam="var(--mono)"))
    return wrap("s07", "".join(s), "#FFFFFF", grain=False)


STYLES = {"cartoon": cartoon, "whiteboard": whiteboard, "chalk": chalkboard,
           "marker": marker, "note": note, "stick": stickman, "line": lineart}

if __name__ == "__main__":
    want = sys.argv[1:] or ["all"]
    if want == ["all"]:
        want = list(STYLES)
    cards = [STYLES[k]() for k in want if k in STYLES]
    html = (f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
            f'<title>style sampler</title><style>{CSS}</style></head><body>{DEFS}'
            + "".join(cards) + '</body></html>')
    p = os.path.join(HERE, "_sampler.html")
    open(p, "w", encoding="utf-8").write(html)
    print("written", p, len(cards), "cards")
