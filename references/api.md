# 图元 API 速查

## handkit.py（7 套手绘风格共用）

画布常量 `W, H = 1080, 1440`。所有线条都带随机抖动，`r` 是抖动随机源。

```python
r = rng(11)        # 固定种子 → 每次出图抖动一致，可复现
```

| 函数 | 作用 | 关键参数 |
|---|---|---|
| `hline(x1,y1,x2,y2,r,amp=2,w=4,c,op,cap)` | 三次贝塞尔抖动直线 | `amp` 2–4 抖动幅度 |
| `hbox(x,y,w,h,r,amp=2.2,sw=4,c,op,over=8)` | 手绘矩形，四边出头 | `over` 出头长度，8–14 |
| `hcircle(cx,cy,rad,r,amp=3,sw=4,c,op,start=-1.9,sweep=6.5)` | 手绘圈（开口不对齐） | `sweep<6.28` 留开口，像一笔没收住 |
| `harrow(x1,y1,x2,y2,r,amp=1.6,w=4,c,op,head=20,bend=0)` | 手绘箭头，两笔不对称 | `bend` 正负控制弯曲方向 |
| `hbracket(x1,y1,x2,y2,r,amp=1.4,w=3,c,op)` | 标注引线（折一次拐出去） | 起点在被标物、终点在编号点 |
| `hunderline(x1,y,x2,r,amp=3,w=5,c,op,sag=4)` | 手写下划线，中间下坠 | `sag` 4–7 |
| `hcheck(x,y,s,r,w=6,c,op)` | 手绘勾 | `s` 尺寸 28–40 |
| `hcross(x,y,s,r,w=6,c,op)` | 手绘叉 | 同上 |
| `dots(x,y,cols,rows,gap,rad=2.4,c,op)` | 网点矩阵 | `op` .18–.45 做背景 |
| `svg(inner,bg="#FFFFFF",extra="")` | 包 1080×1440 的 `<svg class="art">` | |
| `textw(t,size,ls=.02)` | 估算一行字宽度 | CJK 1em / 数字 .55em / ASCII .52em |

### tx() — 所有文字都走它

```python
tx(x, y, s, size=30, fill="#1A1A1A", weight=400, anchor="start", ls=".02em",
   op=1.0, fam="var(--kai)", rot=None, sw=0, sc=None, bold=0, tl=None)
```

| 参数 | 说明 |
|---|---|
| `fam` | **必须**是 `var(--kai)` / `var(--brush)` / `var(--kai2)` / `var(--you)` / `var(--print)` / `var(--mono)` 之一。函数内部写成 `style="font-family:…"`，写 SVG 属性不解析 CSS 变量 |
| `bold` | >0 时用同色描边向外扩，模拟粗笔。细笔画字体做标题专用：1.2（粉笔）– 2.6（马克笔） |
| `sc` + `sw` | 异色描边（卡通描黑边：`sc=INK, sw=16`） |
| `tl` | 强制 `textLength`。荧光块 / 色块要跟文字严丝合缝时必填，值用 `textw()` 算 |
| `rot` | 绕 `(x,y)` 旋转，手写感微倾：−1.5 到 −0.6 |
| `anchor` | `start` / `middle` / `end`。定位靠左用 start，构图居中用 middle |

### 常见组合

```python
# 手写标题 + 下划线
s.append(tx(84, 300, TITLE, 124, INK, 400, "start", ".04em", fam="var(--kai)", rot=-1.4, bold=1.8))
s.append(hunderline(88, 330, 620, r, 4, 7, BLU, .85, 6))

# 荧光高亮（先量宽，再画块，再强制同宽写回）
wA = textw("同事花 ", 46)
s.append(tx(84, y, "同事花 ", 46, ..., tl=wA))
s.append(f'<rect x="{84+wA-5}" y="{y-43}" width="{textw("198",46)+10}" height="55" fill="{HY}" opacity=".8"/>')
s.append(tx(84+wA, y, "198", 46, ..., tl=textw("198",46)))

# 要点 + 手绘勾选框
s.append(hbox(84, y-52, 56, 56, r, 2.6, 5, BLU, 1, over=6))
s.append(hcheck(98, y-40, 32, r, 6, BLU))
```

---

## bauhaus/kit.py

常量：`PAPER #EFE8DA` `INK #15120C` `RED #D8321F` `BLUE #1C4C9C` `YEL #F0B429` `GREY #C4BCAC` `WHITE #FBF8F1`
栅格：`ML,MR=80,80` `ART_Y0,ART_Y1=468,1152`

| 函数 | 作用 |
|---|---|
| `C(cx,cy,r,fill,op,stroke,sw)` | 圆 |
| `R(x,y,w,h,fill,op,rx,stroke,sw,rot)` | 矩形（`rot` 绕中心转） |
| `T(pts,fill,op,stroke,sw)` | 多边形，`pts=[(x,y),…]` |
| `L(x1,y1,x2,y2,c,w,op,cap,dash)` | 直线（`dash="6 8"` 虚线） |
| `P(d,fill,stroke,w,op,cap)` | 任意 path |
| `RING(cx,cy,r,sw,c,op,dash)` | 空心圆环 |
| `SEMI(cx,cy,r,fill,rot)` | 半圆 |
| `ARC(cx,cy,r,a0,a1,sw,c,op)` | 圆弧（弧度制） |
| `DOTS(x,y,cols,rows,gap,r,c,op)` | 点阵 |
| `GRID(x,y,w,h,step,c,op,sw)` | 网格 |
| `STRIPE(x,y,w,h,gap,c,sw,op,ang)` | 斜纹填充 |
| `tx(x,y,s,size,fill,weight,anchor,ls,op,fam)` | 拉丁/数字文字（默认 `--lab` = Inter） |
| `zh(x,y,s,size,fill,weight,anchor,ls,op)` | 中文文字（`--zh` = Noto Sans SC） |
| `fig(cx,base,h,body,head,legs,arms,headr=.135)` | 极简人形：圆头 + 梯形身 + 方腿 |
| `coin(cx,cy,r,fill,ring,lab,tfs)` | 金币（带 ¥ 和同心环） |
| `bulb(cx,cy,r,c,rays)` | 灯泡（带光芒） |
| `bubble(x,y,w,h,tail,fill,stroke,sw)` | 对话气泡，`tail="bl"/"br"/…` |
| `arrow(x1,y1,x2,y2,w,c,head)` | 直箭头 |
| `qmark(x,y,s,c,sw)` | 问号 |
| `cross(x,y,s,c,w)` | 叉号 |
| `cup(x,y,w,h,fill,inner)` | 杯子/容器 |

### 页面函数

```python
# bauhaus/pages.py
def page(n, kick, title_html, sub, quote, art, dark=False, tfs=84):
    """n=页码, kick=kicker, title_html 可含 <span class="ac">, art=图区 SVG, tfs=标题字号"""
```

`PAGES = [p01, p02, …]` 的顺序决定出图编号，`build.py` 用 `re.sub` 把 `id="cNN"` 重写成顺序号。

### 改配色

`bauhaus/build.py` 的 `:root`：
```css
--paper:#EFE8DA; --ink:#15120C; --red:#D8321F; --blue:#1C4C9C; --yel:#F0B429;
--zh:"NS","Noto Sans SC",sans-serif; --disp:"IN","Inter","NS",sans-serif; --lab:"IN","Inter",sans-serif;
```

---

## render.py / shoot.js

```bash
python scripts/render.py --work <dir> --style <key[,key…]|all> --scale <1|2> [--out <dir>] [--init]
```

`shoot.js` 单独用：

```bash
node shoot.js <http-url> <outDir> <scale> <ids|all> [nameMapJson]
# nameMapJson: '{"c01":"01-封面","c02":"02-看见钱"}'
```

输出命名：手绘风格 `s01…s07`，包豪斯 `c01…c14`。要中文文件名，就在 `render.py` 之后批量改名，
或直接给 `shoot.js` 传 nameMap。

## shoot.js 环境探测顺序

- `playwright-core` → `playwright` → `D:/tmp/pw2/node_modules/playwright-core` → `$PW_PATH`
- Chrome：`$CHROME` → Program Files 下的 chrome.exe → Edge（x86 / x64 各两个位置）
- 截图前 `await document.fonts.ready` + 等 900ms，字体没加载完就截会掉回默认黑体
- 结尾 `process.exit(0)` 强制退出 —— Playwright 在 Windows 上 `browser.close()` 有概率永久挂起
