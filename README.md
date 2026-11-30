# 图卡工厂 · cn-card-styles

把中文长文、观点、清单直接做成**可发布的 3:4 竖版图卡**（1080×1440，2× 导出 2160×2880），也能出 9:16 / 16:9 横版。

原理是「**矢量手绘 + 系统字体 + Chrome 截图**」：不用 AI 生图，所以**文字永远不出错字、版式永远可控**。适合公众号配图、知识卡片、干货拆解、方法论海报。

使用方法：**先出样张选风格，再批量导出**。

---

## 八套风格

下图为同一套内容（《商人的眼睛》）在 8 种风格下的实拍样张，全部由本仓库脚本渲染，无后期修图。

| # | 风格 | 适合内容 | 字体 | 底色 |
|---|---|---|---|---|
| 01 | **包豪斯** bauhaus | 商业 / 方法论，需要「专业感」的干货 | Noto Sans SC + Inter | 米纸 `#EFE8DA` |
| 02 | **卡通动画** cartoon | 通俗科普、要可爱的选题，面向大众 | 站酷快乐（圆胖） | 奶白 `#FFF3D6` |
| 03 | **白板手写** whiteboard | 教学、拆解、要点清单 | 龙藏（铅笔手写） | 白 `#FDFDFB` |
| 04 | **黑板粉笔** chalk | 课堂感、金句、有情怀的选题 | 龙藏 + 粉笔滤镜 | 墨绿 `#22302A` |
| 05 | **马克笔荧光** marker | 划重点、读书笔记、职场方法论 | 龙藏（粗笔） | 米白 `#FCF8F0` |
| 06 | **视觉笔记** note | 结构化知识、2×2 分区、流程图 | 站酷小薇（宋楷） | 米黄 `#F8F1DF` |
| 07 | **火柴人** stick | 对比、场景叙事（左 vs 右） | 马善政（毛笔） | 白 |
| 08 | **线稿图解** line | 原理图解、剖面图、技术说明 | Noto Sans SC | 白 + 细网格 |

### 样张

| 包豪斯 | 卡通动画 |
|---|---|
| ![包豪斯](examples/previews/01-bauhaus.jpg) | ![卡通动画](examples/previews/02-cartoon.jpg) |

| 白板手写 | 黑板粉笔 |
|---|---|
| ![白板手写](examples/previews/03-whiteboard.jpg) | ![黑板粉笔](examples/previews/04-chalk.jpg) |

| 马克笔荧光 | 视觉笔记 |
|---|---|
| ![马克笔荧光](examples/previews/05-marker.jpg) | ![视觉笔记](examples/previews/06-note.jpg) |

| 火柴人 | 线稿图解 |
|---|---|
| ![火柴人](examples/previews/07-stick.jpg) | ![线稿图解](examples/previews/08-line.jpg) |

> 预览为 900px 宽压缩版；实际导出为 1080×1440（`--scale 1`）或 2160×2880（`--scale 2`）PNG。

---

## 选择逻辑

- **要专业不要花** → `bauhaus`
- **要让人想读完** → `cartoon` / `stick`
- **像人写的，不是 AI 写的** → `whiteboard` / `marker` / `chalk`
- **信息密度高、有结构** → `note`
- **讲原理、要有「懂行」感** → `line`

---

## 快速开始

```bash
# 0. 依赖：Python 3（只用标准库）+ Node + playwright-core + Chrome/Edge
npm i playwright-core

# 1. 铺模板到工作目录（会把 styles.py / handkit.py / bauhaus/ 复制过去）
python scripts/render.py --work ./cards --init

# 2. 改 ./cards/styles.py 顶部的 TITLE / SUB，以及各风格函数里的文案
# 3. 先出样张，1× 预览足够快
python scripts/render.py --work ./cards --style all --scale 1

# 4. 定稿批量导出（2× → 2160×2880，公众号正文图甜点尺寸）
python scripts/render.py --work ./cards --style chalk --scale 2
python scripts/render.py --work ./cards --style whiteboard,marker,bauhaus --scale 2
```

产物：`./cards/out/s01.png … s07.png`，包豪斯另出 `./cards/out/bauhaus/c01.png … c14.png`。

---

## 目录结构

```
SKILL.md                 # 技能定义（触发词、流程、硬性约束、自检清单）
scripts/
  render.py              # 唯一入口：铺模板 / 起临时 HTTP 服务 / 生成 HTML / 截图
  handkit.py             # 手绘线条工具箱（抖动直线、手绘框、圈、箭头、下划线、勾、叉）
  shoot.js               # Playwright 逐张截图（.card → PNG）
assets/
  fonts/README.md        # 字体运行时自动下载（不打包，避免体积超限）
  template/
    styles.py            # 7 套手绘风格的函数
    bauhaus/             # 包豪斯三层结构：kit.py 图元 → pages.py 页面 → build.py 拼装
references/
  style-guide.md         # 8 风格详细对照 + 配色快查 + 排版栅格
  api.md                 # handkit / bauhaus kit 函数签名
  pitfalls.md            # 已踩过的坑，照清单自检
examples/previews/       # 8 张风格样张
```

---

## 硬性约束（照做，否则会坏）

- **字体全部 SIL OFL 开源可商用**：龙藏、马善政、站酷小薇、站酷快乐、Noto Sans SC、Inter。
  包内不携带字体文件，首次渲染时 `render.py` 从官方源下载到 `work/fonts/` 并缓存；下载失败可手动放 TTF 进去（文件名须完全一致）。
  **不要引入微软雅黑、苹方、方正、汉仪等商业字体，会侵权。**
- **必须走 HTTP，不能走 `file://`**。Chrome 在 `file://` 下拒绝加载本地字体，`--allow-file-access-from-files` 也救不了。`render.py` 已内置临时 HTTP 服务，别绕过。
- **SVG 里设字体必须用 `style="font-family:var(--kai)"`**。写成属性 `font-family="var(--kai)"` 不解析 CSS 变量，会掉回默认黑体。
- **一张卡只说一件事**。宁可 8 张卡只说 8 句话，也不要 2 张卡塞 20 句。
- 手绘框、圈、箭头一律走 `handkit.py`（带抖动），不要用原生 `<rect>` / `<circle>`。

---

## 交付前自检

1. 逐张看过 1× 预览图了吗？（坐标系错了只有看图才发现）
2. 每张卡的文字有没有出界 / 压图 / 断行难看？
3. 手绘圈是否真圈住了目标词？（先算包围盒：字数 × 字号 × 1.02）
4. 整套卡的字号层级是否稳定：标题 > 副标 > 正文 > 标注？

---

## License

- 代码：MIT
- 字体：各字体遵循 SIL Open Font License 1.1，可商用，详见 `assets/fonts/README.md` 与各字体官方仓库
- 样例文案《商人的眼睛》仅作风格演示
