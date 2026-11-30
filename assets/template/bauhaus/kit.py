# -*- coding: utf-8 -*-
"""Bauhaus kit · 1080x1440 (3:4)"""
import math

PAPER = "#EFE8DA"
INK = "#15120C"
RED = "#D8321F"
BLUE = "#1C4C9C"
YEL = "#F0B429"
GREY = "#C4BCAC"
WHITE = "#FBF8F1"
W, H = 1080, 1440

# 版面栅格
ML, MR = 80, 80
ART_Y0, ART_Y1 = 468, 1152


def svg(inner, bg=PAPER):
    return (f'<svg class="art" viewBox="0 0 1080 1440" xmlns="http://www.w3.org/2000/svg" '
            f'preserveAspectRatio="xMidYMid slice">'
            f'<rect width="1080" height="1440" fill="{bg}"/>{inner}</svg>')


# ---------- 基本形 ----------
def C(cx, cy, r, fill=INK, op=1.0, stroke=None, sw=0):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" '
            f'fill-opacity="{op}"{st}/>')


def R(x, y, w, h, fill=INK, op=1.0, rx=0, stroke=None, sw=0, rot=None):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    tr = f' transform="rotate({rot} {x + w / 2:.1f} {y + h / 2:.1f})"' if rot else ''
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" '
            f'fill="{fill}" fill-opacity="{op}"{st}{tr}/>')


def T(pts, fill=INK, op=1.0, stroke=None, sw=0):
    st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="miter"' if stroke else ''
    return (f'<path d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) +
            f'Z" fill="{fill}" fill-opacity="{op}"{st}/>')


def L(x1, y1, x2, y2, c=INK, w=4, op=1.0, cap="butt", dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{c}" stroke-width="{w}" '
            f'opacity="{op}" stroke-linecap="{cap}"{d}/>')


def P(d, fill="none", stroke=INK, w=4, op=1.0, cap="butt"):
    return (f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" opacity="{op}" '
            f'stroke-linecap="{cap}" stroke-linejoin="round"/>')


def RING(cx, cy, r, sw, c=INK, op=1.0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="{c}" '
            f'stroke-width="{sw}" opacity="{op}"{d}/>')


def SEMI(cx, cy, r, fill=RED, rot=0):
    return (f'<g transform="rotate({rot} {cx} {cy})">'
            f'<path d="M{cx - r} {cy}A{r} {r} 0 0 1 {cx + r} {cy}Z" fill="{fill}"/></g>')


def ARC(cx, cy, r, a0, a1, sw=6, c=INK, op=1.0):
    x0, y0 = cx + math.cos(math.radians(a0)) * r, cy + math.sin(math.radians(a0)) * r
    x1, y1 = cx + math.cos(math.radians(a1)) * r, cy + math.sin(math.radians(a1)) * r
    large = 1 if abs(a1 - a0) > 180 else 0
    return (f'<path d="M{x0:.1f} {y0:.1f}A{r} {r} 0 {large} 1 {x1:.1f} {y1:.1f}" fill="none" '
            f'stroke="{c}" stroke-width="{sw}" opacity="{op}" stroke-linecap="butt"/>')


def DOTS(x, y, cols, rows, gap, r=3, c=INK, op=.35):
    s = []
    for i in range(cols):
        for j in range(rows):
            s.append(f'<circle cx="{x + i * gap:.1f}" cy="{y + j * gap:.1f}" r="{r}" '
                     f'fill="{c}" opacity="{op}"/>')
    return "".join(s)


def GRID(x, y, w, h, step=40, c=INK, op=.10, sw=1):
    s = []
    n = int(w // step)
    for i in range(n + 1):
        s.append(L(x + i * step, y, x + i * step, y + h, c, sw, op))
    m = int(h // step)
    for j in range(m + 1):
        s.append(L(x, y + j * step, x + w, y + j * step, c, sw, op))
    return "".join(s)


def STRIPE(x, y, w, h, gap, c=INK, sw=3, op=.25, ang=-45):
    cid = f"sp{abs(hash((x, y, w, h, gap, sw, ang))) % 99999}"
    return (f'<defs><pattern id="{cid}" width="{gap}" height="{gap}" patternUnits="userSpaceOnUse" '
            f'patternTransform="rotate({ang})"><path d="M0 0V{gap}" stroke="{c}" stroke-width="{sw}" '
            f'opacity="{op}"/></pattern></defs>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{cid})"/>')


def tx(x, y, s, size=12, fill=INK, weight=700, anchor="start", ls=".04em", op=1.0, fam="var(--lab)"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" fill-opacity="{op}" text-anchor="{anchor}" '
            f'letter-spacing="{ls}">{s}</text>')


def zh(x, y, s, size=26, fill=INK, weight=900, anchor="start", ls=".02em", op=1.0):
    return tx(x, y, s, size, fill, weight, anchor, ls, op, fam="var(--zh)")


# ---------- 描边大字（包豪斯海报常用空心数字） ----------
def num(s, x, y, size=200, c=INK, op=.13, sw=3, anchor="start"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="var(--disp)" font-size="{size}" '
            f'font-weight="700" fill="none" stroke="{c}" stroke-width="{sw}" opacity="{op}" '
            f'text-anchor="{anchor}" letter-spacing="-.02em">{s}</text>')


# ---------- 几何小人 ----------
def fig(cx, base, h, body=INK, head=None, legs=True, arms=True, headr=.135):
    """圆柱/方块拼成的抽象人：圆头 + 梯形身 + 两条方腿"""
    head = body if head is None else head
    hr = h * headr
    hy = base - h + hr
    y1 = base - h + hr * 2 + h * .015
    y2 = base - h * .40
    tw, bw = h * .150, h * .112
    s = [C(cx, hy, hr, head),
         T([(cx - tw, y1), (cx + tw, y1), (cx + bw, y2), (cx - bw, y2)], body)]
    if legs:
        s.append(R(cx - bw * 1.02, y2, bw * .58, base - y2, body))
        s.append(R(cx + bw * .44, y2, bw * .58, base - y2, body))
    if arms:
        s.append(R(cx - tw - h * .032, y1 + h * .012, h * .032, h * .30, body))
        s.append(R(cx + tw, y1 + h * .012, h * .032, h * .30, body))
    return "".join(s)


def coin(cx, cy, r, fill=YEL, ring=INK, lab="¥", tfs=None):
    s = [C(cx, cy, r, fill), RING(cx, cy, r, max(2.2, r * .085), ring)]
    if lab:
        s.append(tx(cx, cy + (tfs or r * .44), lab, tfs or r * .88, ring, 700, "middle", "0"))
    return "".join(s)


def bulb(cx, cy, r, c=YEL, rays=7):
    s = [C(cx, cy, r, c)]
    for k in range(rays):
        a = math.radians(-90 + k * (360 / rays))
        s.append(L(cx + math.cos(a) * r * 1.30, cy + math.sin(a) * r * 1.30,
                   cx + math.cos(a) * r * 1.72, cy + math.sin(a) * r * 1.72, c, max(3, r * .17)))
    s.append(R(cx - r * .42, cy + r * .88, r * .84, r * .62, c))
    return "".join(s)


def bubble(x, y, w, h, tail="bl", fill=PAPER, stroke=INK, sw=3):
    """方角对话气泡，tail 指向 bl/br/tl/tr"""
    s = [R(x, y, w, h, fill, 1, 0, stroke, sw)]
    t = 18
    if tail == "bl":
        s.append(T([(x + 26, y + h), (x + 26 + t * 2, y + h), (x + 26, y + h + t * 2)],
                   fill, 1, stroke, sw))
        s.append(R(x + 27, y + h - sw, t * 2 - 3, sw * 1.4, fill))
    elif tail == "br":
        s.append(T([(x + w - 26, y + h), (x + w - 26 - t * 2, y + h),
                    (x + w - 26, y + h + t * 2)], fill, 1, stroke, sw))
        s.append(R(x + w - 26 - t * 2 + 3, y + h - sw, t * 2 - 3, sw * 1.4, fill))
    elif tail == "tl":
        s.append(T([(x + 26, y), (x + 26 + t * 2, y), (x + 26, y - t * 2)],
                   fill, 1, stroke, sw))
        s.append(R(x + 27, y - sw * .4, t * 2 - 3, sw * 1.4, fill))
    return "".join(s)


def arrow(x1, y1, x2, y2, w=9, c=INK, head=True):
    a = math.atan2(y2 - y1, x2 - x1)
    hl = max(20, w * 3.0)
    hw = w * 1.85
    s = []
    if head:
        bx, by = x2 - math.cos(a) * hl, y2 - math.sin(a) * hl
        s.append(T([(x2, y2),
                    (bx - math.sin(a) * hw, by + math.cos(a) * hw),
                    (bx + math.sin(a) * hw, by - math.cos(a) * hw)], c))
        s.append(L(x1, y1, bx + math.cos(a) * 1.5, by + math.sin(a) * 1.5, c, w))
    else:
        s.append(L(x1, y1, x2, y2, c, w))
    return "".join(s)


def qmark(x, y, s=90, c=RED, sw=None):
    """方块系问号：半圆 + 竖点"""
    sw = sw or s * .17
    r = s * .30
    s0 = [ARC(x + r, y + r, r, 180, 15, sw, c),
          L(x + r * 2, y + r * 1.02, x + r * 1.03, y + r * 2.0, c, sw),
          R(x + r * .92, y + r * 2.62, sw, s * .18, c)]
    return "".join(s0)


def cross(x, y, s, c=RED, w=None):
    w = w or s * .22
    return (L(x, y + w / 2, x + s, y + s - w / 2, c, w) +
            L(x + s, y + w / 2, x, y + s - w / 2, c, w))


def cup(x, y, w, h, fill=BLUE, inner=None):
    """梯形杯"""
    s = [T([(x, y), (x + w, y), (x + w * .82, y + h), (x + w * .18, y + h)], fill)]
    if inner:
        s.append(T([(x + w * .12, y + h * .30), (x + w * .88, y + h * .30),
                    (x + w * .76, y + h * .92), (x + w * .24, y + h * .92)], inner))
    s.append(R(x - w * .03, y - h * .09, w * 1.06, h * .10, INK))
    return "".join(s)
