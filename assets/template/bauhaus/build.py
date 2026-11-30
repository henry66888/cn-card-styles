# -*- coding: utf-8 -*-
"""拼装《商人的眼睛》包豪斯 3:4 图卡"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pages as P

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cards.html")

FONTFACE = '''
@font-face{font-family:"NS";src:url("../fonts/NotoSansSC-VF.ttf") format("truetype");font-weight:100 900}
@font-face{font-family:"IN";src:url("../fonts/Inter-Variable.ttf") format("truetype");font-weight:100 900}
'''

CSS = FONTFACE + '''
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{
 --paper:#EFE8DA; --ink:#15120C; --red:#D8321F; --blue:#1C4C9C; --yel:#F0B429;
 --zh:"NS","Noto Sans SC",sans-serif;
 --disp:"IN","Inter","NS",sans-serif;
 --lab:"IN","Inter",sans-serif;
}
html,body{background:#25221e}
body{-webkit-font-smoothing:antialiased}
.card{position:relative;width:1080px;height:1440px;overflow:hidden;background:var(--paper);
 color:var(--ink);}
.card .art{position:absolute;inset:0;width:1080px;height:1440px;display:block}

.hd{position:absolute;top:52px;left:80px;right:80px;display:flex;justify-content:space-between;
 align-items:baseline;font-family:var(--lab);font-size:13px;font-weight:600;letter-spacing:.24em;
 text-transform:uppercase;color:rgba(21,18,12,.58)}
.hd .nz{font-size:17px;font-weight:700;letter-spacing:.06em;color:var(--ink)}
.hd .nz em{font-style:normal;opacity:.32;padding:0 4px}

.tp{position:absolute;left:80px;right:80px;top:140px}
.kk{font-family:var(--zh);font-size:15px;font-weight:700;letter-spacing:.26em;color:var(--red);
 margin-bottom:22px}
h1{font-family:var(--zh);font-weight:900;line-height:1.14;letter-spacing:-.012em;color:var(--ink)}
h1 .ac{color:var(--red)}
h1 .ab{color:var(--blue)}
.sb{margin-top:24px;font-family:var(--zh);font-size:19px;line-height:1.82;font-weight:400;
 color:rgba(21,18,12,.66);letter-spacing:.01em;max-width:742px}

.qt{position:absolute;left:80px;right:80px;bottom:126px;font-family:var(--zh);font-weight:900;
 font-size:29px;line-height:1.52;color:var(--ink);padding-top:40px;letter-spacing:.005em}
.qt::before{content:"";position:absolute;left:0;top:0;width:68px;height:6px;background:var(--red)}
.qt .ac{color:var(--red)}

.ft{position:absolute;left:80px;bottom:56px;font-family:var(--lab);font-size:11px;font-weight:600;
 letter-spacing:.26em;color:rgba(21,18,12,.36)}

/* 反白卡 */
.card.dk{background:var(--ink);color:var(--paper)}
.card.dk h1{color:var(--paper)}
.card.dk .hd{color:rgba(239,232,218,.56)}
.card.dk .hd .nz{color:var(--paper)}
.card.dk .sb{color:rgba(239,232,218,.62)}
.card.dk .qt{color:var(--paper)}
.card.dk .ft{color:rgba(239,232,218,.34)}
.card.dk h1 .ab{color:var(--yel)}

/* 纸纹 */
.gr{position:absolute;inset:0;background:#8a8a8a;filter:url(#grainF);opacity:.085;
 mix-blend-mode:multiply;pointer-events:none}
.card.dk .gr{mix-blend-mode:screen;opacity:.07}
'''

DEFS = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<filter id="grainF"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="4" stitchTiles="stitch"/>
<feColorMatrix type="saturate" values="0"/></filter>
</defs></svg>'''


def main():
    raw = [fn() for fn in P.PAGES]
    cards = []
    for i, c in enumerate(raw, 1):
        c = re.sub(r'id="c\d\d"', f'id="c{i:02d}"', c, count=1)
        cards.append(c.replace('</svg>', '</svg><div class="gr"></div>', 1))
    html = f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<title>商人的眼睛 · Bauhaus 3:4</title>
<style>{CSS}</style></head><body>
{DEFS}
{"".join(cards)}
</body></html>'''
    open(OUT, "w", encoding="utf-8").write(html)
    print("written:", OUT, len(html), "chars", len(cards), "cards")


main()
