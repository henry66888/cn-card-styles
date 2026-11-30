# -*- coding: utf-8 -*-
"""《商人的眼睛》· 包豪斯 3:4 · 14 页"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

TOTAL = 14


def page(n, kick, title_html, sub, quote, art, dark=False, tfs=84):
    bg = INK if dark else PAPER
    dk = " dk" if dark else ""
    hr = L(ML, 104, W - MR, 104, PAPER if dark else INK, 1.6, .30)
    return (
        f'<div class="card{dk}" id="c{n:02d}">{svg(hr + art, bg)}'
        f'<div class="hd"><span class="nz">{n:02d}<em>/</em>{TOTAL}</span>'
        f'<span>THE MERCHANT&rsquo;S EYE</span></div>'
        f'<div class="tp"><div class="kk">{kick}</div>'
        f'<h1 style="font-size:{tfs}px">{title_html}</h1>'
        f'<div class="sb">{sub}</div></div>'
        f'<div class="qt">{quote}</div>'
        f'<div class="ft">BAUHAUS&nbsp;&nbsp;/&nbsp;&nbsp;10 ACTIONS</div>'
        f'</div>'
    )


# ============ 01 封面 ============
def p01():
    a = []
    # 纸面细网格
    a.append(GRID(ML, 470, W - ML - MR, 690, 46, INK, .075))
    # 黄色太阳 + 地平线
    a.append(C(540, 796, 268, YEL))
    a.append(L(96, 796, 984, 796, INK, 7))
    # 站在地平线上的墨色小人，头顶一枚金币
    a.append(fig(722, 796, 158, INK))
    a.append(coin(722, 556, 42))
    a.append(L(722, 638, 722, 600, INK, 5))
    # 线上另一个灰影（看不见的那类人）
    a.append(fig(356, 796, 138, GREY))
    # 角标几何
    a.append(R(892, 512, 60, 60, RED))
    a.append(T([(96, 1100), (156, 1100), (96, 1040)], BLUE))
    a.append(RING(540, 796, 300, 2, INK, .18, "10 9"))
    return page(
        1, "商业认知 · 观察力 / 拆解力 / 视角",
        '商人的<span class="ac">眼睛</span>',
        '为什么有的人一辈子埋头干活，<br>有的人走在街上就能嗅到「这事儿能赚」。',
        '差别不在智商<br>在于你眼睛上<span class="ac">戴的滤镜</span>',
        "".join(a))


# ============ 02 钩子 ============
def p02():
    a = []
    a.append(RING(540, 800, 318, 2, PAPER, .16, "8 8"))
    # 左右半圆（被黑线一分为二，各自错开）
    a.append(SEMI(512, 800, 286, YEL, rot=-90))      # 左半
    a.append(SEMI(568, 800, 286, PAPER, rot=90))     # 右半
    a.append(L(540, 486, 540, 1114, INK, 8))
    # 左：低头推磨的打工人 + 磨盘
    a.append(fig(410, 1030, 152, INK))
    a.append(R(322, 946, 176, 15, INK))
    a.append(C(470, 984, 32, INK))
    a.append(RING(470, 984, 39, 3, INK, .45))
    # 右：商人 —— 钱币眼 + 头顶红灯
    a.append(fig(700, 1030, 158, INK))
    a.append(coin(700, 1030 - 158 + 21, 21, YEL, INK, "¥", 17))
    a.append(bulb(700, 786, 26, RED, 6))
    a.append(L(700, 812, 700, 870, INK, 4))
    # 标签
    a.append(tx(312, 1128, "WORKER", 22, PAPER, 700, "middle", ".16em"))
    a.append(tx(700, 1128, "MERCHANT", 22, PAPER, 700, "middle", ".16em"))
    return page(
        2, "前 10 秒 · 同一个世界，两套系统",
        '同样一条街<br>两种<span class="ab">眼睛</span>',
        '左边的人只看得见「活儿」，<br>右边的人看见的是「谁愿意为它掏钱」。',
        '不是天赋的差距<br>是<span class="ac">滤镜</span>的差距',
        "".join(a), dark=True, tfs=92)


# ============ 03 动作① ============
def p03():
    a = []
    # 探照灯光锥
    a.append(T([(266, 850), (742, 798), (742, 1006)], YEL, .58))
    # 商人（左）：头部探照灯
    a.append(fig(230, 1088, 236, INK))
    a.append(coin(230, 1088 - 236 + 32, 26, YEL, INK, "¥", 22))
    a.append(R(198, 836, 36, 28, INK))
    a.append(C(268, 850, 13, YEL))
    # 普通人（右）：灰衣，手拿红钞 + 蓝杯
    a.append(fig(760, 1088, 214, GREY))
    a.append(R(660, 918, 76, 44, RED, rot=-14))
    a.append(tx(698, 947, "¥", 26, PAPER, 700, "middle", "0"))
    a.append(cup(838, 968, 104, 122, BLUE))
    a.append(tx(890, 1040, "情绪", 20, PAPER, 700, "middle", ".02em"))
    # 气泡
    a.append(bubble(540, 596, 440, 184))
    a.append(T([(700, 778), (772, 778), (756, 872)], PAPER, 1, INK, 3))
    a.append(R(702, 774, 68, 7, PAPER))
    a.append(tx(570, 646, "198 块", 30, RED, 700, "start", ".02em"))
    a.append(zh(570, 696, "买一次「周五的松弛」", 26, INK, 700))
    a.append(zh(570, 740, "缓解焦虑，不是买杯子", 22, INK, 500))
    return page(
        3, "动作 01 · 观察力",
        '别人<span class="ac">花钱</span>的动作',
        '同事花 198 买了个写作营，你别光看热闹。<br>要问：他为什么愿意掏钱？',
        '看懂别人的欲望<br>你就能<span class="ac">复刻</span>他们的需求',
        "".join(a))


# ============ 04 动作② ============
def p04():
    a = []
    # 长队
    a.append(tx(96, 690, "QUEUE · 40 MIN", 21, INK, 700, "start", ".18em"))
    for i in range(11):
        x = 96 + i * 48
        a.append(C(x + 16, 760, 15, GREY))
        a.append(R(x, 780, 32, 140, GREY))
    a.append(L(96, 936, 624, 936, INK, 4, .5))
    # 绕行路径
    a.append(P("M96 1150C280 1150 360 992 486 988", "none", RED, 6, 1, "round"))
    a.append(arrow(486, 988, 604, 988, 9, RED))
    a.append(arrow(742, 1000, 776, 1000, 10, RED))
    # 蓝衣快递员
    a.append(fig(690, 1148, 236, BLUE))
    a.append(R(622, 1004, 60, 42, BLUE, rot=-18))
    # 目标：10 秒出餐
    a.append(R(778, 914, 190, 106, INK))
    a.append(tx(873, 962, "10 SEC", 33, YEL, 700, "middle", ".06em"))
    a.append(zh(873, 998, "拿了就走", 21, PAPER, 700, "middle"))
    a.append(RING(873, 967, 140, 5, RED, 1, "14 10"))
    return page(
        4, "动作 02 · 观察力",
        '留意<span class="ac">特殊场景</span>',
        '快递员、外卖小哥吃饭从不排队，<br>只选拿了就走的。',
        '谁最缺时间<br>谁的钱<span class="ac">最好赚</span>',
        "".join(a))


# ============ 05 动作③ ============
def p05():
    def dryer(x, y, c):
        s = [R(x, y, 148, 100, c),                      # 筒身
             R(x + 148, y + 20, 54, 60, c),             # 出风口
             RING(x + 176, y + 50, 23, 8, INK, .55),    # 风口网罩
             R(x + 34, y + 100, 50, 92, c),             # 手柄
             R(x + 44, y + 192, 10, 28, INK),           # 电源线
             R(x + 14, y + 28, 30, 14, PAPER, .45),     # 开关
             L(x + 20, y + 68, x + 128, y + 68, INK, 3, .18)]
        return "".join(s)

    a = []
    # 左：1688
    a.append(zh(176, 536, "1688", 26, BLUE, 700, "middle"))
    a.append(dryer(102, 560, BLUE))
    a.append(R(102, 812, 140, 62, BLUE))
    a.append(tx(172, 857, "¥18", 38, PAPER, 700, "middle", "0"))
    # 右：抖音
    a.append(zh(808, 536, "抖音", 26, RED, 700, "middle"))
    a.append(dryer(734, 560, RED))
    a.append(R(734, 812, 140, 62, RED))
    a.append(tx(804, 857, "¥69", 38, PAPER, 700, "middle", "0"))
    # 搬运箭头 + 凭空多出的金币
    a.append(arrow(348, 652, 700, 652, 12, INK))
    a.append(coin(524, 652, 58))
    # 差价标签
    a.append(R(430, 902, 188, 60, RED))
    a.append(zh(524, 946, "差价 ¥51", 28, PAPER, 900, "middle"))
    # 主角站在中间
    a.append(fig(524, 1150, 176, INK))
    return page(
        5, "动作 03 · 观察力",
        '学会<span class="ac">倒卖信息差</span>',
        '你在 1688 看到 18 元的吹风机，<br>抖音上卖 69。',
        '信息差，永远是普通人<br>最容易<span class="ac">拿捏</span>的财富密码',
        "".join(a))


# ============ 06 动作④ ============
def p06():
    a = []
    # 手机
    a.append(R(104, 512, 328, 566, INK))
    a.append(R(120, 528, 296, 534, PAPER))
    a.append(R(120, 528, 296, 168, BLUE))
    a.append(T([(168, 640), (248, 596), (248, 686)], YEL))
    a.append(fig(330, 694, 108, YEL))
    # 评论弹幕
    for i in range(5):
        y = 722 + i * 62
        a.append(R(136, y, 240 - i * 12, 34, INK, .82))
        a.append(tx(150, y + 25, "求推荐品牌？", 19, PAPER, 500, "start", ".02em"))
    # 通缉令
    a.append(R(560, 588, 348, 430, PAPER, 1, 0, RED, 8))
    a.append(tx(734, 636, "WANTED", 30, RED, 700, "middle", ".22em"))
    a.append(qmark(694, 664, 88, RED))
    a.append(zh(734, 872, "缺位需求", 40, INK, 900, "middle"))
    a.append(L(600, 906, 868, 906, INK, 3))
    a.append(zh(734, 956, "观众把钱送到门口了", 22, INK, 500, "middle"))
    a.append(zh(734, 990, "博主没接", 22, RED, 700, "middle"))
    a.append(arrow(470, 800, 548, 800, 9, RED))
    return page(
        6, "动作 04 · 观察力",
        '培养<span class="ac">商业嗅觉</span>',
        '一个教避坑的账号，评论全在求推荐品牌，<br>但博主没接。',
        '别人没解决的问题<br>就是你的<span class="ac">商机</span>',
        "".join(a))


# ============ 07 动作⑤ ============
def p07():
    a = []
    # 钟表 15:00
    a.append(C(300, 806, 196, PAPER, 1, INK, 7))
    for k in range(12):
        ang = math.radians(k * 30 - 90)
        r0, r1 = (150, 172) if k % 3 == 0 else (160, 172)
        a.append(L(300 + math.cos(ang) * r0, 806 + math.sin(ang) * r0,
                   300 + math.cos(ang) * r1, 806 + math.sin(ang) * r1, INK, 4))
    a.append(C(300, 806, 12, RED))
    a.append(tx(300, 1082, "15:00", 44, INK, 700, "middle", ".04em"))
    # 短针指向 3 点（右），长针指向 12
    a.append(L(300, 806, 372, 806, INK, 12, 1, "round"))
    a.append(L(300, 806, 300, 690, INK, 6, 1, "round"))
    # 超市色块
    a.append(R(620, 906, 168, 168, RED))
    a.append(R(788, 906, 168, 168, YEL))
    a.append(R(620, 738, 336, 168, BLUE))
    a.append(R(620, 738, 336, 22, INK))
    a.append(zh(872, 1004, "特价", 34, INK, 900, "middle", ".10em"))
    # 涌入的灰小人
    for i, x in enumerate((640, 726, 812, 898)):
        a.append(fig(x, 1150, 78, INK))
    # 三个问号
    for i, x in enumerate((660, 770, 880)):
        a.append(qmark(x, 530 + (i % 2) * 16, 76, RED))
    return page(
        7, "动作 05 · 观察力",
        '让大脑习惯<br><span class="ac">多问一句</span>',
        '超市为什么每天下午 3 点搞特价？<br>为了错峰？为了迎合老年人？',
        '不懂思考的人看热闹<br>懂思考的人<span class="ac">看模型</span>',
        "".join(a))


# ============ 08 动作⑥ ============
def p08():
    a = []
    # 原物：一杯奶茶
    a.append(cup(340, 508, 184, 110, INK))
    a.append(zh(432, 654, "一杯奶茶", 21, INK, 700, "middle", op=.55))
    # 拆解：三层爆炸图
    lv = [(672, RED, "引流款", "低价把人拉进来", "¥9.9"),
          (846, YEL, "加价款", "加 2 元得 2 杯", "+¥2"),
          (1020, BLUE, "裂变款", "拼团、自动分销", "×3 人")]
    a.append(L(432, 670, 432, 1130, INK, 3, .5, "butt", "12 10"))
    for i, (y, c, t1, t2, t3) in enumerate(lv):
        a.append(R(300, y, 264, 108, c))
        a.append(tx(596, y + 44, t3, 32, INK, 700, "start", ".02em"))
        a.append(zh(596, y + 88, t1, 26, INK, 900))
        a.append(zh(596, y + 118, t2, 21, INK, 500, op=.66))
        a.append(C(432, y + 54, 12, PAPER))
    return page(
        8, "动作 06 · 拆解力",
        '拆任何你<br><span class="ac">买过的服务</span>',
        '买完别急着走，拆它是怎么卖出去的：<br>低价引流 · 加价推荐 · 自动分销 · 拼团。',
        '你吃的是奶茶<br>人家赚的是<span class="ac">策略</span>',
        "".join(a))


# ============ 09 动作⑦ ============
def p09():
    a = []
    # 闲置打印机
    a.append(R(104, 862, 232, 152, INK))
    a.append(R(126, 832, 188, 34, INK))
    a.append(R(130, 900, 180, 46, PAPER))
    a.append(R(152, 966, 136, 22, GREY))
    a.append(tx(220, 1038, "IDLE", 24, GREY, 700, "middle", ".22em"))
    # 沉睡 Zzz（机器左上方，避开右侧集群）
    a.append(tx(140, 822, "Z", 30, GREY, 700, "start", "0"))
    a.append(tx(184, 784, "Z", 40, GREY, 700, "start", "0"))
    a.append(tx(238, 740, "Z", 54, GREY, 700, "start", "0"))
    # 集群连线
    hub = (220, 938)
    nodes = [(560, 556, RED), (838, 640, BLUE), (894, 856, YEL),
             (836, 1064, RED), (566, 1140, BLUE)]
    for nx, ny, c in nodes:
        a.append(L(hub[0] + 116, hub[1] + (ny - hub[1]) * .30, nx, ny, INK, 3, .55, "butt", "10 9"))
        a.append(R(nx - 34, ny - 34, 68, 68, c))
    # 变现
    a.append(arrow(470, 1046, 470, 736, 10, RED))
    a.append(R(392, 600, 160, 136, YEL))
    a.append(tx(472, 676, "¥", 48, INK, 700, "middle", "0"))
    a.append(zh(472, 708, "包月", 24, INK, 900, "middle"))
    return page(
        9, "动作 07 · 拆解力",
        '关注那些<br><span class="ac">多余的资源</span>',
        '公司打印机长期闲置，<br>有人拉个群搞「高效打印包月」。',
        '别人不用的，你能整合<br>它就能<span class="ac">变现</span>',
        "".join(a))


# ============ 10 动作⑧ ============
def p10():
    a = []
    # 领奖台
    a.append(R(120, 1040, 140, 96, INK))
    a.append(R(260, 962, 140, 174, INK))
    a.append(R(400, 884, 132, 252, INK))
    a.append(fig(466, 884, 156, YEL))
    a.append(R(376, 646, 180, 66, RED))
    a.append(zh(466, 692, "月入十万", 30, PAPER, 900, "middle"))
    # 透明尺子
    a.append(R(596, 500, 62, 636, "none", 0, 0, INK, 4))
    a.append(L(596, 500, 658, 500, INK, 4))
    a.append(L(596, 1136, 658, 1136, INK, 4))
    for k in range(1, 16):
        y = 500 + k * 40
        a.append(L(596, y, 620 if k % 3 else 634, y, INK, 2.4, .8))
    # 四站
    st = [(596, "起步点", "第一单是怎么来的"),
          (756, "素材来源", "内容从哪儿抄改"),
          (916, "定价策略", "为什么敢卖这个价"),
          (1076, "流量渠道", "人从哪个入口进来")]
    for y, t1, t2 in st:
        a.append(L(658, y, 690, y, INK, 3, .8))
        a.append(C(700, y, 9, RED))
        a.append(zh(722, y - 4, t1, 27, INK, 900))
        a.append(zh(722, y + 32, t2, 20, INK, 500, op=.7))
    return page(
        10, "动作 08 · 拆解力",
        '训练「<span class="ac">倒推模型</span>」',
        '看到别人赚钱，别光听故事，要拆动作：<br>他怎么做起来的？素材从哪来？',
        '不要只嫉妒结果<br>要去<span class="ac">复原</span>他的路径',
        "".join(a))


# ============ 11 动作⑨ ============
def p11():
    a = []
    # 左：好人卡 → 垃圾桶
    a.append(fig(172, 1000, 156, GREY))
    a.append(R(206, 700, 156, 100, PAPER, 1, 0, INK, 5, rot=-13))
    a.append(zh(288, 762, "好人卡", 25, INK, 900, "middle"))
    # 垃圾桶
    a.append(R(196, 1024, 206, 20, INK))
    a.append(T([(212, 1044), (386, 1044), (362, 1150), (236, 1150)], INK))
    a.append(L(240, 1070, 246, 1126, PAPER, 5, .35))
    a.append(L(300, 1070, 300, 1126, PAPER, 5, .35))
    a.append(L(358, 1070, 352, 1126, PAPER, 5, .35))
    # 掉落箭头
    a.append(arrow(372, 812, 320, 1004, 7, RED))
    a.append(cross(140, 668, 92, RED, 13))
    # 右：等价交换
    a.append(fig(662, 1150, 150, INK))
    a.append(fig(898, 1150, 150, INK))
    a.append(coin(662, 812, 42))
    a.append(coin(898, 812, 42))
    a.append(zh(780, 908, "等 价 交 换", 25, INK, 900, "middle"))
    a.append(arrow(706, 1092, 854, 1092, 7, RED))
    a.append(arrow(854, 1092, 706, 1092, 7, RED))
    return page(
        11, "动作 09 · 思维升华",
        '别用<span class="ac">免费劳动</span><br>去换人情',
        '免费的往往最贵。<br>人情债的利息，比你想象的高得多。',
        '交易就是交易<br>纯粹的交易才<span class="ac">长久</span>',
        "".join(a))


# ============ 12 动作⑩ ============
def p12():
    a = []
    # 红眼镜
    a.append(RING(408, 640, 92, 14, RED))
    a.append(RING(672, 640, 92, 14, RED))
    a.append(L(500, 640, 580, 640, RED, 14))
    a.append(L(316, 632, 250, 596, RED, 14, 1, "round"))
    a.append(L(764, 632, 830, 596, RED, 14, 1, "round"))
    # 三个视窗
    ww = 250
    xs = (130, 415, 700)
    lab = [("情绪爽点", "看电影"), ("广告投放", "走街上"), ("翻台率", "吃饭时")]
    for i, x in enumerate(xs):
        a.append(R(x, 800, ww, 268, PAPER, 1, 0, INK, 5))
        a.append(R(x, 800, ww, 44, INK))
        a.append(zh(x + ww / 2, 832, lab[i][1], 22, PAPER, 700, "middle"))
        a.append(R(x, 1010, ww, 58, YEL))
        a.append(zh(x + ww / 2, 1050, lab[i][0], 26, INK, 900, "middle"))
    # 视窗内的符号
    a.append(T([(140, 930), (232, 884), (232, 976)], INK))         # 放映光束
    a.append(R(240, 860, 76, 116, INK))                            # 银幕
    a.append(R(452, 890, 46, 86, BLUE))
    a.append(R(506, 848, 46, 128, INK))
    a.append(R(560, 912, 46, 64, RED))
    a.append(C(858, 934, 60, "none", 0, INK, 6))
    a.append(C(858, 934, 26, INK))
    a.append(L(858, 856, 858, 876, INK, 5))
    a.append(L(858, 992, 858, 1012, INK, 5))
    return page(
        12, "动作 10 · 思维升华",
        '从消费者<br>切换到<span class="ac">生产者</span>',
        '普通人看视频是在消费时间；<br>你看视频要看到文案结构、镜头语言、变现逻辑。',
        '戴上这副眼镜<br>满大街都是<span class="ac">黄金</span>',
        "".join(a))


# ============ 13 网格重组 ============
def p13():
    a = []
    # 背后的世界网格
    a.append(GRID(ML, 470, W - ML - MR, 682, 52, PAPER, .07))
    # 10 个动作 → 围成一圈「商业雷达」
    cx, cy, RR = 540, 762, 250
    a.append(P(f"M{cx} {cy}L{cx - RR} {cy}A{RR} {RR} 0 0 1 {cx} {cy - RR}Z", RED, "none", 0, .09))
    for rr, op in ((RR, .55), (186, .26), (122, .20), (58, .16)):
        a.append(RING(cx, cy, rr, 2.4, PAPER, op))
    a.append(L(cx - RR - 34, cy, cx + RR + 34, cy, PAPER, 1.6, .18))
    a.append(L(cx, cy - RR - 34, cx, cy + RR + 34, PAPER, 1.6, .18))
    pal = [RED, YEL, BLUE, GREY, PAPER]
    for k in range(10):
        ang = -72 + k * 36
        bx = cx + math.cos(math.radians(ang)) * RR
        by = cy + math.sin(math.radians(ang)) * RR
        c = pal[k % 5]
        a.append(R(bx - 26, by - 26, 52, 52, c, .96, 0, None, 0, rot=ang))
        a.append(L(cx + math.cos(math.radians(ang)) * 58,
                   cy + math.sin(math.radians(ang)) * 58,
                   cx + math.cos(math.radians(ang)) * (RR - 40),
                   cy + math.sin(math.radians(ang)) * (RR - 40), PAPER, 2, .22))
    a.append(R(cx - 24, cy - 24, 48, 48, RED, 1, 0, None, 0, rot=45))
    # 脚下：世界地图网格
    for j in range(3):
        a.append(L(120, 1082 + j * 26, 960, 1082 + j * 26, PAPER, 2, .30))
    for i in range(18):
        a.append(L(120 + i * 49, 1082, 120 + i * 49, 1134, PAPER, 2, .30))
    a.append(fig(540, 1084, 112, PAPER))
    return page(
        13, "第四幕 · 网格重组",
        '商业不是天赋<br>是<span class="ac">肌肉记忆</span>',
        '把前十个动作，变成你的商业雷达。<br>它们不是知识，是反应。',
        '当你带着「赚钱脑子」看世界<br>满世界都是<span class="ac">机会</span>',
        "".join(a), dark=True, tfs=88)


# ============ 14 落版 ============
def p14():
    a = []
    # 收缩的红圆 → 心
    for i, rr in enumerate((300, 244, 190)):
        a.append(RING(540, 822, rr, 2, RED, .16 - i * .04, "10 12"))
    a.append(C(454, 786, 86, RED))
    a.append(C(626, 786, 86, RED))
    a.append(T([(540, 786), (626, 872), (540, 958), (454, 872)], RED))
    return page(
        14, "落版 · 明天早上就去做",
        '去观察<br>去拆解<br>去<span class="ac">试</span>',
        '财富藏在那些<br>你视而不见的生活细节里。',
        '收起抱怨和迷茫<br>用这十个动作，<span class="ac">重新看一遍</span>世界',
        "".join(a), dark=True, tfs=90)


PAGES = [p01, p02, p03, p04, p05, p06, p07, p08, p09, p10, p11, p12, p13, p14]
