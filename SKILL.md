---
name: cn-card-styles
description: "把中文长文/观点/清单做成 3:4 竖版图卡 PNG（1080×1440，2× 导出 2160×2880），直接发微信公众号。8 套视觉风格：卡通动画、包豪斯、白板手写、黑板粉笔、马克笔荧光、视觉笔记、火柴人、线稿图解。字体全部 SIL OFL 开源（龙藏/马善政/站酷小薇/站酷快乐/Noto Sans SC/Inter），可商用不侵权。触发词：3:4 图卡、公众号配图、做几张图、手绘风图卡、包豪斯风、白板板书、黑板粉笔、马克笔重点、视觉笔记、sketchnote、火柴人图解、线稿图解、把文章做成图。"
metadata:
  version: "1.1.0"
  fonts_license: "SIL OFL 1.1"
  note: "Fonts are downloaded on first use, not bundled."
agent_created: true
---

# 中文 3:4 图卡工厂

把一段中文内容做成**可直接发布的竖版图卡**。核心是「矢量手绘 + 系统字体 + Chrome 截图」，
不用 AI 生图，所以**文字永远不出错字、版式永远可控**。

## 何时用

- 用户要「3:4 图」「公众号配图」「把这篇做成图」「做几张卡」
- 用户点名某种视觉风格（包豪斯 / 白板 / 粉笔 / 马克笔 / 视觉笔记 / 火柴人 / 线稿 / 卡通）
- 用户给一篇文章、一个清单、10 条观点，需要拆成一套图

**不适用**：需要写实照片、真实人物肖像、复杂插画质感 —— 那要走 AI 生图（即梦/Midjourney）。

## 第一步：先出样张让用户挑（默认动作）

用户没指定风格时，**不要猜**。先用同一段内容把 8 种风格各出一张，让用户选。
挑完再批量做整套 —— 这是最省返工的顺序。

```bash
# 1. 铺模板（把 styles.py / handkit.py / bauhaus/ 复制到工作目录）
python scripts/render.py --work ./cards --init

# 2. 改 ./cards/styles.py 顶部的 TITLE / SUB（及每个风格函数里的文案）
# 3. 出一套样张（1× 预览足够，快）
python scripts/render.py --work ./cards --style all --scale 1
```

产物：`./cards/out/s01.png … s07.png` + `./cards/out/bauhaus/c01.png … c14.png`。

## 第二步：定稿导出

```bash
python scripts/render.py --work ./cards --style chalk --scale 2
# 或指定多套
python scripts/render.py --work ./cards --style whiteboard,marker,bauhaus --scale 2
```

`--scale 2` → 2160×2880，是公众号正文图的甜点尺寸（单张 1.5–5MB，微信不压缩）。

## 八套风格一览

| key | 风格 | 适合内容 | 字体 | 底色 |
|---|---|---|---|---|
| `cartoon` | 卡通动画 | 通俗科普、要可爱的选题、面向大众 | 站酷快乐（圆胖） | 奶白 `#FFF3D6` |
| `bauhaus` | 包豪斯 | 商业/方法论、需要「专业感」的干货 | Noto Sans SC + Inter | 米纸 `#EFE8DA` |
| `whiteboard` | 白板手写 | 教学、拆解、要点清单 | 龙藏（铅笔手写） | 白 `#FDFDFB` |
| `chalk` | 黑板粉笔 | 课堂感、金句、有情怀的选题 | 龙藏 + 粉笔滤镜 | 墨绿 `#22302A` |
| `marker` | 马克笔荧光 | 划重点、读书笔记、职场方法论 | 龙藏（粗笔） | 米白 `#FCF8F0` |
| `note` | 视觉笔记 | 结构化知识、2×2 分区、流程图 | 站酷小薇（宋楷） | 米黄 `#F8F1DF` |
| `stick` | 火柴人 | 对比、场景叙事（左 vs 右） | 马善政（毛笔） | 白 |
| `line` | 线稿图解 | 原理图解、剖面图、技术说明 | Noto Sans SC | 白 + 细网格 |

选择逻辑（详细对照见 `references/style-guide.md`）：

- **要专业不要花** → `bauhaus`
- **要让人想读完** → `cartoon` / `stick`
- **像人写的，不是AI写的** → `whiteboard` / `marker` / `chalk`
- **信息密度高、有结构** → `note`
- **讲原理、要有「懂行」感** → `line`

## 内容怎么改

`styles.py` 里每套风格是一个函数，文案都写死在函数体里。改三处即可：

1. 顶部 `TITLE` / `SUB`（大多数风格共用）
2. 每个函数里的 `tx(...)` 文字参数
3. 配色常量（函数开头的 `INK, RED, BLU = ...`）

```python
# 一个 tx() 调用就是一行字
tx(x, y, "文字内容", size=46, fill=INK, weight=400, anchor="start",
   ls=".03em", fam="var(--kai)", rot=-1.1, bold=2.4)
```

**坐标是 1080×1440 画布**：左右边距 80，标题基线 y≈300，正文区 460–1150，页脚 y≈1330。
手绘元素（框、圈、箭头、下划线）全部来自 `handkit.py`，带抖动，不要用原生 `<rect>`/`<circle>`。

包豪斯是独立的三层结构（`bauhaus/kit.py` 图元 → `bauhaus/pages.py` 页面 → `bauhaus/build.py` 拼装），
改内容改 `pages.py`，改配色改 `build.py` 的 `:root`。

## 硬性约束

- **字体全部 SIL OFL 开源可商用**（龙藏 / 马善政 / 站酷小薇 / 站酷快乐 / Noto Sans SC / Inter）。  
  **包内不携带大字体文件**（避免超过上传体积限制）。首次渲染时 `render.py` 会自动从官方 GitHub 源下载到工作目录的 `fonts/` 下并缓存。  
  如果下载失败，可手动把对应 TTF 放到 `work/fonts/`（文件名必须完全一致）。  
  **不要引入微软雅黑、苹方、方正、汉仪等商业字体**，会侵权。
- **必须走 HTTP 不能走 `file://`**。Chrome 在 `file://` 下拒绝加载本地字体（`Not allowed to load local resource`），
  `--allow-file-access-from-files` 也救不了。`render.py` 已经内置临时 HTTP 服务，别绕过它。
- **SVG 里设字体必须用 `style="font-family:var(--kai)"`**，写成属性 `font-family="var(--kai)"` 不解析 CSS 变量，会掉回默认黑体。
- 一张卡只说一件事。**宁可 8 张卡只说 8 句话，也不要 2 张卡塞 20 句**。

## 文件结构

```
scripts/
  render.py     # 唯一入口：铺模板 / 起服务 / 生成 HTML / 截图
  handkit.py    # 手绘线条工具箱（抖动直线、手绘框、圈、箭头、下划线、勾、叉）
  shoot.js      # Playwright 逐张截图（.card → PNG）
assets/
  fonts/        # 运行时自动下载（不打包进 skill，避免体积超限）
  template/
    styles.py   # 7 套手绘风格
    bauhaus/    # 包豪斯三层结构
references/
  style-guide.md  # 8 风格详细对照 + 配色快查 + 排版栅格
  api.md          # handkit / bauhaus kit 函数签名
  pitfalls.md     # 已踩过的坑（照这份清单自检）
```

## 环境依赖

- Python 3（只用标准库）
- Node + `playwright-core`（`npm i playwright-core`，或复用已有的）
- Chrome 或 Edge（`shoot.js` 会自动探测常见安装路径，也可用 `CHROME` 环境变量指定）

## 交付前自检

1. 逐张看过 1× 预览图了吗？（**不要跳过**，坐标系错了只有看图才发现）
2. 每张卡的文字有没有出界 / 压图 / 断行难看？
3. 手绘圈是否真圈住了目标词？（先算包围盒：字数 × 字号 × 1.02）
4. 整套卡的字号层级是否稳定：标题 > 副标 > 正文 > 标注？
5. 出图后给用户：**文件清单 + 一句标题 + ≤300 字正文**。
