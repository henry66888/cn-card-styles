# -*- coding: utf-8 -*-
"""手绘线条工具箱 · 1080x1440 画布

所有线条都带随机抖动，模拟马克笔/粉笔/铅笔的手感。
"""
import math
import random

W, H = 1080, 1440


def rng(seed):
    return random.Random(seed)


def _c(x, y):
    return f"{x:.1f},{y:.1f}"


def hline(x1, y1, x2, y2, r, amp=2.0, w=4, c="#1A1A1A", op=1.0, cap="round"):
    """一条带抖动的直线（三次贝塞尔，两个控制点各偏移）"""
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    o1, o2 = r.uniform(-amp, amp), r.uniform(-amp, amp)
    d = (f"M{_c(x1, y1)}C{_c(x1 + dx * .34 + nx * o1, y1 + dy * .34 + ny * o1)}"
         f" {_c(x1 + dx * .67 + nx * o2, y1 + dy * .67 + ny * o2)} {_c(x2, y2)}")
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" opacity="{op}" stroke-linecap="{cap}"/>'


def hbox(x, y, w, h, r, amp=2.2, sw=4, c="#1A1A1A", op=1.0, over=8):
    """手绘矩形：四边都略微出头，像一笔画过去"""
    s = []
    s.append(hline(x - over, y, x + w + over * .6, y, r, amp, sw, c, op))
    s.append(hline(x + w, y - over * .6, x + w, y + h + over, r, amp, sw, c, op))
    s.append(hline(x + w + over * .5, y + h, x - over, y + h, r, amp, sw, c, op))
    s.append(hline(x, y + h + over * .5, x, y - over, r, amp, sw, c, op))
    return "".join(s)


def hcircle(cx, cy, rad, r, amp=3.0, sw=4, c="#1A1A1A", op=1.0, start=-1.9, sweep=6.5):
    """手绘圆：开口不对齐的椭圆，两段弧"""
    pts = []
    n = 26
    for i in range(n + 1):
        a = start + sweep * i / n
        rr = rad + r.uniform(-amp, amp) * .5
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    d = f"M{_c(*pts[0])}"
    for i in range(1, len(pts)):
        d += f"L{_c(*pts[i])}"
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}" opacity="{op}" stroke-linecap="round"/>'


def harrow(x1, y1, x2, y2, r, amp=1.6, w=4, c="#1A1A1A", op=1.0, head=20, bend=0):
    """手绘箭头：弯曲的线 + 两笔箭头（不对称）"""
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    nx, ny = -dy / L, dx / L
    mx += nx * bend
    my += ny * bend
    d = f"M{_c(x1, y1)}Q{_c(mx, my)} {_c(x2, y2)}"
    ang = math.atan2(y2 - my, x2 - mx)
    a1 = ang + math.radians(152 + r.uniform(-8, 8))
    a2 = ang - math.radians(152 + r.uniform(-8, 8))
    h1 = f"{x2 + math.cos(a1) * head:.1f},{y2 + math.sin(a1) * head:.1f}"
    h2 = f"{x2 + math.cos(a2) * head:.1f},{y2 + math.sin(a2) * head:.1f}"
    return (f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" opacity="{op}" stroke-linecap="round"/>'
            f'<path d="M{h1}L{_c(x2, y2)}L{h2}" fill="none" stroke="{c}" stroke-width="{w}" '
            f'opacity="{op}" stroke-linecap="round" stroke-linejoin="round"/>')


def hbracket(x1, y1, x2, y2, r, amp=1.4, w=3, c="#1A1A1A", op=1.0):
    """标注引线：折一次再拐出去"""
    mx = x2 - (x2 - x1) * .45
    return (hline(x1, y1, mx, y1, r, amp, w, c, op) +
            hline(mx, y1, x2, y2, r, amp, w, c, op))


def hunderline(x1, y, x2, r, amp=3.0, w=5, c="#1A1A1A", op=1.0, sag=4):
    """手写下划线，中间微微下坠"""
    mx, my = (x1 + x2) / 2, y + sag
    d = f"M{_c(x1, y)}Q{_c(mx, my)} {_c(x2, y - r.uniform(0, 2))}"
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" opacity="{op}" stroke-linecap="round"/>'


def hcross(x, y, s, r, w=6, c="#C0392B", op=1.0):
    return (hline(x, y, x + s, y + s, r, 2, w, c, op) +
            hline(x + s, y, x, y + s, r, 2, w, c, op))


def hcheck(x, y, s, r, w=6, c="#1A1A1A", op=1.0):
    return (hline(x, y + s * .5, x + s * .38, y + s, r, 1.5, w, c, op) +
            hline(x + s * .38, y + s, x + s, y, r, 1.5, w, c, op))


def dots(x, y, cols, rows, gap, rad=2.4, c="#1A1A1A", op=.5):
    s = []
    for i in range(cols):
        for j in range(rows):
            s.append(f'<circle cx="{x + i * gap:.1f}" cy="{y + j * gap:.1f}" r="{rad}" '
                     f'fill="{c}" opacity="{op}"/>')
    return "".join(s)


def tx(x, y, s, size=30, fill="#1A1A1A", weight=400, anchor="start", ls=".02em",
       op=1.0, fam="var(--kai)", rot=None, sw=0, sc=None, bold=0, tl=None):
    """文字：可选描边/加粗/旋转/强制宽度

    bold  >0 时用同色描边向外扩，模拟粗笔（细笔画字体做标题用）
    tl    给定宽度则强制 textLength，用于让底色块与文字严丝合缝
    """
    if bold and not sc:
        sc, sw = fill, bold
    st = f' stroke="{sc}" stroke-width="{sw}" paint-order="stroke" stroke-linejoin="round"' if sc else ""
    tr = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else ""
    tlen = f' textLength="{tl:.1f}" lengthAdjust="spacingAndGlyphs"' if tl else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" style="font-family:{fam}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" fill-opacity="{op}" text-anchor="{anchor}" '
            f'letter-spacing="{ls}"{tr}{st}{tlen}>{s}</text>')


def svg(inner, bg="#FFFFFF", extra=""):
    return (f'<svg class="art" viewBox="0 0 1080 1440" xmlns="http://www.w3.org/2000/svg" '
            f'preserveAspectRatio="xMidYMid slice">'
            f'<rect width="1080" height="1440" fill="{bg}"/>{extra}{inner}</svg>')


def textw(t, size, ls=.02):
    """粗略估算一行字的宽度：CJK 记 1em，ASCII 记 0.55em"""
    w = 0.0
    for ch in t:
        o = ord(ch)
        if o > 0x2E80:
            w += 1.0
        elif ch == " ":
            w += 0.28
        elif ch.isdigit():
            w += 0.55
        else:
            w += 0.52
    return w * size * (1 + ls)
