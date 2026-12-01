# -*- coding: utf-8 -*-
"""生成《5′ RE 与 3′ RE：定向克隆》一文的插图。

依赖 Pillow。输出到 public/images/directional-cloning/。
序列与切割位点以 REBASE 条目为准（NotI: GC^GGCCGC，SalI: G^TCGAC）。
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(__file__), "..", "public", "images", "directional-cloning")
W = 1400

INK = "#1d3027"
MUTED = "#6f8078"
FAINT = "#8d9c93"
LINE = "#d9e3db"
GREEN = "#287b55"
GREEN_PALE = "#eaf3ed"
AMBER = "#a9741f"
AMBER_PALE = "#f8efdc"
RED = "#bf4f3a"
BG = "#ffffff"

BAR_MRNA = "#e5b45f"
BAR_CDNA = "#93bcd6"
BAR_PRIMER = "#cdd3cd"
BAR_NOTI = "#5a9e6f"
BAR_SALI = "#d9843a"
BAR_VEC = "#9a8fc2"
BAR_GENE = "#8fbf9b"

F_REG = "C:/Windows/Fonts/msyh.ttc"
F_BOLD = "C:/Windows/Fonts/msyhbd.ttc"
M_REG = "C:/Windows/Fonts/consola.ttf"
M_BOLD = "C:/Windows/Fonts/consolab.ttf"


def font(size, bold=False, mono=False):
    path = (M_BOLD if bold else M_REG) if mono else (F_BOLD if bold else F_REG)
    return ImageFont.truetype(path, size)


def txt(d, xy, s, size=22, color=INK, bold=False, mono=False, anchor="la"):
    d.text(xy, s, font=font(size, bold, mono), fill=color, anchor=anchor)


def canvas(h):
    img = Image.new("RGB", (W, h), BG)
    return img, ImageDraw.Draw(img)


def arrow_head(d, x, y, direction, size=9, color=MUTED):
    d.polygon([(x, y), (x - direction * size, y - size * 0.62),
               (x - direction * size, y + size * 0.62)], fill=color)


def down_arrow(d, x, y1, y2, color="#b9c6bd"):
    d.line([(x, y1), (x, y2)], fill=color, width=2)
    arrow_head(d, x, y2 + 1, 1, size=7, color=color)


def bar(d, x, y, w, h, fill, label=None, size=17, color=INK, bold=True):
    d.rounded_rectangle([x, y, x + w, y + h], radius=5, fill=fill)
    if label:
        txt(d, (x + w / 2, y + h / 2), label, size=size, color=color, bold=bold, anchor="mm")


def cap(d, x, y, w, h, fill, label=None, size=13):
    d.rounded_rectangle([x, y, x + w, y + h], radius=4, fill=fill)
    if label:
        txt(d, (x + w / 2, y + h / 2), label, size=size, color="#ffffff", bold=True, anchor="mm")


def pill(d, x, y, s, color, size=17):
    w = d.textlength(s, font=font(size, True)) + 28
    d.rounded_rectangle([x, y - 15, x + w, y + 15], radius=15, fill=color)
    txt(d, (x + w / 2, y), s, size=size, color="#ffffff", bold=True, anchor="mm")
    return w


def save(img, name):
    path = os.path.join(OUT, name)
    img.save(path, "PNG", optimize=True)
    print("wrote", os.path.abspath(path), img.size)


# ---------------------------------------------------------------- fig 01
def fig01():
    img, d = canvas(740)
    txt(d, (80, 46), "两端放什么位点，决定插入能不能定向", size=33, bold=True)
    txt(d, (80, 98), "5′ RE 与 3′ RE 说的是「片段两个末端各有什么位点」，不是两种酶的分类。",
        size=21, color=MUTED)

    def row(y, left_c, left_t, right_c, right_t, verdict, vcolor, sub, two_way):
        txt(d, (100, y - 40), "插入片段", size=17, color=FAINT, anchor="ls")
        bar(d, 150, y, 320, 40, BAR_GENE, "目的基因")
        cap(d, 90, y, 60, 40, left_c, left_t, size=12)
        cap(d, 470, y, 60, 40, right_c, right_t, size=12)
        txt(d, (86, y + 20), "5′", size=17, color=MUTED, bold=True, anchor="rm")
        txt(d, (544, y + 20), "3′", size=16, color=MUTED, bold=True, anchor="lm")

        # 载体：缺口朝左
        cx, cy, r = 880, y + 22, 62
        d.arc([cx - r, cy - r, cx + r, cy + r], start=214, end=146, fill=INK, width=4)
        txt(d, (cx + 2, cy), "载体", size=19, bold=True, anchor="mm")
        for ang, c_ in ((146, right_c), (214, left_c)):
            ax = cx + r * math.cos(math.radians(ang))
            ay = cy + r * math.sin(math.radians(ang))
            d.ellipse([ax - 12, ay - 12, ax + 12, ay + 12], fill=c_, outline="#ffffff", width=2)

        d.line([(560, y + 20), (772, y + 20)], fill="#b9c6bd", width=2)
        arrow_head(d, 774, y + 20, 1, size=9, color="#b9c6bd")
        txt(d, (666, y - 2), "连接", size=17, color=MUTED, anchor="ms")

        pill(d, 990, y + 4, verdict, vcolor)
        txt(d, (990, y + 32), sub, size=18, color=MUTED)
        if two_way:
            # 反向插入的示意箭头
            d.line([(cx - 90, cy + 96), (cx + 60, cy + 96)], fill="#c9d3cc", width=2)
            arrow_head(d, cx - 92, cy + 96, -1, size=8, color="#c9d3cc")
            txt(d, (cx - 20, cy + 116), "反方向同样能接上", size=16, color=FAINT, anchor="mt")

    row(230, BAR_SALI, "EcoRI", BAR_NOTI, "XhoI",
        "定向", GREEN, "反方向接不上，产物只有一种", False)
    d.line([(80, 380), (1320, 380)], fill=LINE, width=2)
    row(500, BAR_SALI, "EcoRI", BAR_SALI, "EcoRI",
        "非定向", RED, "两个方向都能接上，各约一半", True)
    txt(d, (990, 616), "两端同酶时，必须另外鉴定方向", size=18, color=RED, bold=True)

    txt(d, (80, 692), "「定向克隆」的实质不是挑两把好用的酶，而是让片段两端的末端互不兼容。",
        size=20, color=INK)
    save(img, "fig-01-orientation.png")


# ---------------------------------------------------------------- fig 02
def fig02():
    img, d = canvas(940)
    txt(d, (80, 46), "cDNA 文库的两条路线：平末端随机插入 vs 酶切定向插入", size=31, bold=True)
    txt(d, (80, 96), "同样的 mRNA，换一套引物与接头，方向性完全不同。",
        size=21, color=MUTED)

    bw = 360
    step = 165

    def head(x, title, sub, color):
        txt(d, (x, 158), title, size=24, bold=True, color=color)
        txt(d, (x, 190), sub, size=15, color=FAINT)

    def label(x, y, s):
        txt(d, (x, y - 22), s, size=16, color=MUTED)

    def product_circle(cx, cy, r, caps, two_way, color):
        d.arc([cx - r, cy - r, cx + r, cy + r], start=300, end=240, fill=BAR_VEC, width=9)
        d.arc([cx - r, cy - r, cx + r, cy + r], start=-60, end=60, fill=BAR_GENE, width=9)
        for ang, c_ in ((300, caps[0]), (60, caps[1])):
            ax = cx + r * math.cos(math.radians(ang))
            ay = cy + r * math.sin(math.radians(ang))
            d.ellipse([ax - 9, ay - 9, ax + 9, ay + 9], fill=c_, outline="#ffffff", width=2)
        txt(d, (cx, cy - 6), "重组", size=15, bold=True, anchor="mm")
        txt(d, (cx, cy + 16), "质粒", size=15, bold=True, anchor="mm")
        if two_way:
            d.line([(cx - 22, cy + 40), (cx + 22, cy + 40)], fill=color, width=2)
            arrow_head(d, cx - 24, cy + 40, -1, size=7, color=color)
            arrow_head(d, cx + 24, cy + 40, 1, size=7, color=color)

    # ---------------- 左列
    lx = 96
    head(lx, "随机克隆（平末端）", "Random (blunt-end) cloning", RED)

    y = 250
    label(lx, y, "mRNA")
    bar(d, lx, y, bw, 24, BAR_MRNA, "")
    txt(d, (lx + bw + 10, y + 12), "AAAAAA", size=15, color=MUTED, anchor="lm")
    down_arrow(d, lx + 34, y + 28, y + step - 46)

    y += step
    label(lx, y, "Oligo dT 引物")
    bar(d, lx, y, bw, 24, BAR_MRNA, "")
    txt(d, (lx + bw + 10, y + 12), "AAAAAA", size=15, color=MUTED, anchor="lm")
    bar(d, lx + 40, y + 26, 200, 26, BAR_PRIMER, "TTTTTT", size=12)
    down_arrow(d, lx + 34, y + 50, y + step - 34)

    y += step
    label(lx, y, "合成双链 cDNA")
    bar(d, lx, y, bw, 20, BAR_MRNA, "")
    bar(d, lx, y + 22, bw, 20, BAR_CDNA, "")
    txt(d, (lx + 30, y + 64), "两端都是平末端", size=15, color=FAINT)
    down_arrow(d, lx + 34, y + 50, y + step - 34)

    y += step
    label(lx, y - 6, "平末端直接连载体")
    product_circle(lx + 54, y + 36, 42, (BAR_VEC, BAR_VEC), False, RED)
    txt(d, (lx + 118, y + 18), "方向随机", size=19, color=RED, bold=True)
    txt(d, (lx + 118, y + 46), "正向、反向各约一半，", size=16, color=MUTED)
    txt(d, (lx + 118, y + 70), "每个克隆都要单独鉴定", size=16, color=MUTED)

    # ---------------- 右列
    rx = 740
    head(rx, "定向克隆（限制酶）", "Directional (restriction enzyme) cloning", GREEN)

    y = 250
    label(rx, y, "mRNA")
    bar(d, rx, y, bw, 24, BAR_MRNA, "")
    txt(d, (rx + bw + 10, y + 12), "AAAAAA", size=15, color=MUTED, anchor="lm")
    down_arrow(d, rx + 34, y + 28, y + step - 46)

    y += step
    label(rx, y, "带 NotI 位点的 oligo dT 引物")
    bar(d, rx, y, bw, 24, BAR_MRNA, "")
    txt(d, (rx + bw + 10, y + 12), "AAAAAA", size=15, color=MUTED, anchor="lm")
    bar(d, rx + 40, y + 26, 170, 26, BAR_PRIMER, "TTTTTT", size=12)
    cap(d, rx + 214, y + 26, 60, 26, BAR_NOTI, "NotI", size=12)
    down_arrow(d, rx + 34, y + 50, y + step - 34)

    y += step
    label(rx, y, "合成双链 cDNA，另一端接 SalI 接头")
    bar(d, rx, y, bw, 20, BAR_MRNA, "")
    bar(d, rx, y + 22, bw, 20, BAR_CDNA, "")
    cap(d, rx - 58, y, 56, 42, BAR_SALI, "SalI", size=12)
    cap(d, rx + bw, y, 56, 42, BAR_NOTI, "NotI", size=12)
    down_arrow(d, rx + 34, y + 50, y + step - 34)

    y += step
    label(rx, y - 6, "NotI / SalI 双酶切载体，定向连接")
    product_circle(rx + 54, y + 36, 42, (BAR_SALI, BAR_NOTI), False, GREEN)
    txt(d, (rx + 118, y + 18), "方向固定", size=19, color=GREEN, bold=True)
    txt(d, (rx + 118, y + 46), "两端末端不同，只有一种产物，", size=16, color=MUTED)
    txt(d, (rx + 118, y + 70), "表达文库可以直接用", size=16, color=MUTED)

    txt(d, (80, 866), "定向路线多两步（加接头、切位点），换来的是每个克隆方向都确定——做表达文库时这一步省不掉。",
        size=19, color=INK)
    txt(d, (80, 900), "图中 SalI / NotI 只是经典组合；任何一对产生互不兼容末端的酶都能达到同样效果。",
        size=17, color=MUTED)
    save(img, "fig-02-cdna-routes.png")


# ---------------------------------------------------------------- fig 03
def fig03():
    img, d = canvas(780)
    txt(d, (80, 46), "判断方向：一个位点在插入片段内，一个在载体上", size=32, bold=True)
    txt(d, (80, 98), "同一次双酶切，正向与反向给出不同的片段长度组合。",
        size=21, color=MUTED)

    total = 5.5
    bx, bw = 220, 760

    def maps(y, pst_kb, title, note):
        txt(d, (80, y + 14), title, size=21, bold=True)
        vec_w = bw * 4.0 / total
        bar(d, bx, y, vec_w, 28, BAR_VEC, "载体 4.0 kb", size=15, color="#ffffff")
        bar(d, bx + vec_w, y, bw - vec_w, 28, BAR_GENE, "插入 1.5 kb", size=15)
        for kb, name, col in ((0.3, "BamHI", RED), (pst_kb, "PstI", GREEN)):
            x = bx + bw * kb / total
            d.line([(x, y - 24), (x, y + 52)], fill=col, width=3)
            txt(d, (x, y - 30), name, size=15, color=col, bold=True, anchor="ms")
        txt(d, (bx + bw + 16, y + 14), note, size=16, color=MUTED, anchor="lm")

    maps(190, 4.4, "正向插入", "切点：0.3 与 4.4 kb")
    maps(300, 5.1, "反向插入", "切点：0.3 与 5.1 kb")

    # 凝胶
    gx, gy, gh = 220, 420, 190
    lane_w = 150
    d.rounded_rectangle([gx - 10, gy - 10, gx + lane_w * 3 + 10, gy + gh + 10], radius=10,
                        outline=LINE, width=2, fill="#f6f8f5")

    def ypos(kb):
        top, bot = gy + 14, gy + gh - 14
        lo, hi = math.log10(0.6), math.log10(6.0)
        return bot - (math.log10(kb) - lo) / (hi - lo) * (bot - top)

    lanes = [("Marker", [(5.0, "5.0"), (2.0, "2.0"), (1.0, "1.0")], True),
             ("正向", [(4.1, "4.1"), (1.4, "1.4")], False),
             ("反向", [(4.8, "4.8"), (0.7, "0.7")], False)]
    for i, (name, bands, is_marker) in enumerate(lanes):
        lx = gx + i * lane_w
        if i:
            d.line([(lx, gy), (lx, gy + gh)], fill=LINE, width=1)
        txt(d, (lx + lane_w / 2, gy - 26), name, size=19, color=INK, bold=True, anchor="ms")
        for kb, lab in bands:
            y = ypos(kb)
            d.rounded_rectangle([lx + 18, y - 5, lx + 96, y + 5], radius=4,
                                fill="#9aa8a0" if is_marker else INK)
            txt(d, (lx + lane_w - 14, y), lab, size=16, color=MUTED, anchor="rm")

    txt(d, (740, 430), "读法", size=21, bold=True)
    for i, s in enumerate(["正向：4.1 + 1.4 kb",
                           "反向：4.8 + 0.7 kb",
                           "",
                           "两种方向的条带组合不同，",
                           "一次酶切就能分辨；",
                           "再用测序确认接缝序列。"]):
        txt(d, (740, 466 + i * 32), s, size=18, color="#43554b")

    txt(d, (80, 700), "插入片段内的 PstI 位点离两端不对称：正向距 5′ 端 0.4 kb，反向时变成 1.1 kb，片段长度随之改变。",
        size=18, color=MUTED)
    txt(d, (80, 734), "若两个切点离得太近、条带差异小于凝胶分辨率，就换更靠近插入片段两端的位点，或直接测序。",
        size=18, color=MUTED)
    save(img, "fig-03-orientation-check.png")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    fig01()
    fig02()
    fig03()


