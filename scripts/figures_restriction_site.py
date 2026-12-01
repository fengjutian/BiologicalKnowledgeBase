# -*- coding: utf-8 -*-
"""生成《限制性内切酶与酶切位点》一文的插图。

依赖 Pillow（不使用 matplotlib）。输出到 public/images/restriction-enzyme/。
所有酶学数据以 REBASE 条目为准（识别序列 + 切口位置）。

python scripts/figures_restriction_site.py
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(__file__), "..", "public", "images", "restriction-enzyme")
W = 1400

INK = "#1d3027"
MUTED = "#6f8078"
FAINT = "#8d9c93"
LINE = "#d9e3db"
GREEN = "#287b55"
GREEN_PALE = "#eaf3ed"
GREEN_MID = "#b9d6c4"
CUT = "#bf4f3a"
AMBER = "#a9741f"
AMBER_PALE = "#f8efdc"
BG = "#ffffff"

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


def letters(d, x0, cy, seq, cw, size=40, color=INK, start=0, bold=True):
    for i, ch in enumerate(seq):
        x = x0 + (start + i) * cw + cw / 2
        txt(d, (x, cy), ch, size=size, color=color, bold=bold, mono=True, anchor="mm")


def cut_bar(d, x, cy, half=26, color=CUT, width=5):
    d.rounded_rectangle([x - width / 2, cy - half, x + width / 2, cy + half], radius=2, fill=color)


def arrow_head(d, x, y, direction, size=9, color=MUTED):
    """direction=+1：箭头指向右（尖端在 x）；-1：指向左。"""
    d.polygon([(x, y), (x - direction * size, y - size * 0.62),
               (x - direction * size, y + size * 0.62)], fill=color)


def dim(d, x1, x2, y, label, color=CUT, size=19, above=True):
    d.line([(x1, y), (x2, y)], fill=color, width=2)
    arrow_head(d, x1, y, -1, color=color)
    arrow_head(d, x2, y, 1, color=color)
    ty = y - 14 if above else y + 14
    txt(d, ((x1 + x2) / 2, ty), label, size=size, color=color, bold=True,
        anchor="ms" if above else "mt")


def save(img, name):
    path = os.path.join(OUT, name)
    img.save(path, "PNG", optimize=True)
    print("wrote", os.path.abspath(path), img.size)


# ---------------------------------------------------------------- fig 01
def fig01():
    img, d = canvas(800)
    txt(d, (80, 46), "EcoRI：认 6 个碱基，两条链错开 4 nt 才切开", size=33, bold=True)
    txt(d, (80, 98), "识别序列决定「在哪认」，切口位置决定「留下什么末端」——两者是两件事。",
        size=21, color=MUTED)
    txt(d, (80, 140), "红色竖线 = 切口（Cleavage site）；浅黄色 = 切完后暴露的单链碱基",
        size=19, color=FAINT)

    x0, cw = 250, 66
    top_cy, bot_cy = 316, 402
    top = "GAATTC"
    bot = "CTTAAG"

    d.rounded_rectangle([x0 - 22, top_cy - 52, x0 + 6 * cw + 22, bot_cy + 52],
                        radius=14, fill=GREEN_PALE, outline=GREEN_MID, width=2)
    txt(d, (x0 - 22, top_cy - 66), "识别序列 Restriction Site · 6 bp", size=21,
        color=GREEN, bold=True, anchor="ls")

    # 突出端（下链第 2–5 位）
    d.rounded_rectangle([x0 + cw + 4, bot_cy - 30, x0 + 5 * cw - 4, bot_cy + 30],
                        radius=8, fill=AMBER_PALE)

    letters(d, x0, top_cy, top, cw, size=44)
    letters(d, x0, bot_cy, bot, cw, size=44)
    txt(d, (x0 - 42, top_cy), "5′", size=24, color=MUTED, bold=True, anchor="rm")
    txt(d, (x0 + 6 * cw + 42, top_cy), "3′", size=24, color=MUTED, bold=True, anchor="lm")
    txt(d, (x0 - 42, bot_cy), "3′", size=24, color=MUTED, bold=True, anchor="rm")
    txt(d, (x0 + 6 * cw + 42, bot_cy), "5′", size=24, color=MUTED, bold=True, anchor="lm")

    cut_top_x = x0 + cw
    cut_bot_x = x0 + 5 * cw
    cut_bar(d, cut_top_x, top_cy)
    cut_bar(d, cut_bot_x, bot_cy)

    dim(d, cut_top_x, cut_bot_x, bot_cy + 132, "两条链的切口错开 4 nt = 突出端长度",
        color=CUT, size=20, above=False)

    txt(d, (x0 + 6 * cw + 100, bot_cy - 34), "切完，左侧片段留下 5′-AATT 突出端", size=22,
        color=AMBER, bold=True, anchor="lm")
    txt(d, (x0 + 6 * cw + 100, bot_cy + 2), "这 4 个碱基按 5′→3′ 读正是 AATT", size=19,
        color=MUTED, anchor="lm")
    txt(d, (x0 + 6 * cw + 100, bot_cy + 34), "它们没有配对伙伴，可被互补链「认领」", size=19,
        color=MUTED, anchor="lm")

    y = 680
    d.line([(120, y - 46), (1280, y - 46)], fill=LINE, width=2)
    steps = [("识别", "序列决定特异性", "认的是 4–8 bp 的组合"),
             ("切割", "位置决定边界", "在两条链上各断一处"),
             ("末端", "形状决定能否连", "突出端或平端")]
    for i, (name, claim, note) in enumerate(steps):
        cx = 250 + i * 450
        d.ellipse([cx - 46, y - 4, cx - 18, y + 24], fill=GREEN)
        txt(d, (cx - 32, y + 10), str(i + 1), size=16, color="#ffffff", bold=True, anchor="mm")
        txt(d, (cx + 2, y - 2), name, size=24, color=INK, bold=True, anchor="lm")
        txt(d, (cx + 2, y + 26), claim, size=19, color=GREEN, anchor="lm")
        txt(d, (cx + 2, y + 52), note, size=18, color=MUTED, anchor="lm")
        if i < 2:
            d.line([(cx + 280, y + 10), (cx + 366, y + 10)], fill=GREEN_MID, width=2)
            arrow_head(d, cx + 370, y + 10, 1, size=9, color=GREEN_MID)
    save(img, "fig-01-ecori-anatomy.png")


# ---------------------------------------------------------------- fig 02
def fig02():
    img, d = canvas(780)
    txt(d, (80, 46), "同一种「切」，三种末端：5′ 突出、3′ 突出、平端", size=33, bold=True)
    txt(d, (80, 98), "末端形状决定两段 DNA 能不能直接拼上——这是克隆设计的第一个约束。",
        size=21, color=MUTED)

    panels = [
        # name, 简写, 上链, 下链, 上链切口位置, 下链切口位置, 末端名, 说明, 颜色
        ("EcoRI", "G^AATTC", "GAATTC", "CTTAAG", 1, 5,
         "5′ 突出端 · AATT", ["左片段下链多出 4 nt", "读作 5′-AATT，可与同序列互补"], GREEN),
        ("PstI", "CTGCA^G", "CTGCAG", "GACGTC", 5, 1,
         "3′ 突出端 · TGCA", ["左片段上链多出 4 nt", "读作 3′-TGCA，方向与 5′ 突出相反"], GREEN),
        ("SmaI", "CCC^GGG", "CCCGGG", "GGGCCC", 3, 3,
         "平端 · 无突出", ["两条链在同一位置断开", "没有单链碱基可以配对"], AMBER),
    ]

    cw, shift = 42, 94
    for i, (name, pat, top, bot, ct, cb, end_label, notes, col) in enumerate(panels):
        px = 64 + i * 448
        pw = 408
        d.rounded_rectangle([px, 168, px + pw, 588], radius=16, outline=LINE, width=2, fill="#fcfdfc")
        txt(d, (px + 26, 194), name, size=26, bold=True)
        txt(d, (px + pw - 26, 196), pat, size=17, color=FAINT, mono=True, anchor="ra")

        sx = px + 34
        top_cy, bot_cy = 306, 372

        def x_of(idx, right):
            return sx + idx * cw + cw / 2 + (shift if right else 0)

        # 突出端底色（先画，避免盖住字母）
        if name == "EcoRI":
            d.rounded_rectangle([x_of(ct, False) - 18, bot_cy - 24,
                                 x_of(cb - 1, False) + 18, bot_cy + 24], radius=8, fill=AMBER_PALE)
        if name == "PstI":
            d.rounded_rectangle([x_of(ct - 4, False) - 18, top_cy - 24,
                                 x_of(ct - 1, False) + 18, top_cy + 24], radius=8, fill=AMBER_PALE)

        # 左片段
        letters(d, sx, top_cy, top[:ct], cw, size=34)
        letters(d, sx, bot_cy, bot[:cb], cw, size=34)
        # 右片段
        for j, ch in enumerate(top[ct:]):
            txt(d, (x_of(ct + j, True), top_cy), ch, size=34, bold=True, mono=True, anchor="mm")
        for j, ch in enumerate(bot[cb:]):
            txt(d, (x_of(cb + j, True), bot_cy), ch, size=34, bold=True, mono=True, anchor="mm")

        # 两处切口的短线
        d.line([(sx + ct * cw, top_cy - 26), (sx + ct * cw, top_cy + 26)], fill=CUT, width=4)
        d.line([(sx + cb * cw, bot_cy - 26), (sx + cb * cw, bot_cy + 26)], fill=CUT, width=4)

        txt(d, (sx - 4, 250), "左片段", size=17, color=FAINT, anchor="ls")
        txt(d, (sx + shift, 250), "右片段", size=17, color=FAINT, anchor="ls")

        txt(d, ((px + pw / 2), 470), end_label, size=25, color=col, bold=True, anchor="ms")
        txt(d, ((px + pw / 2), 508), notes[0], size=19, color=MUTED, anchor="ms")
        txt(d, ((px + pw / 2), 538), notes[1], size=19, color=MUTED, anchor="ms")

    txt(d, (80, 630), "只有互补的突出端才能按碱基配对拼回去；平末端必须靠连接酶硬接，效率明显更低。",
        size=21, color=INK)
    txt(d, (80, 674), "同一组突出端序列（例如 BamHI、BglII、Sau3AI 都留下 5′-GATC）称为同尾端，可以互相连接，",
        size=19, color=MUTED)
    txt(d, (80, 706), "但接合处的序列往往不再是任何一把酶的识别位点，因此不能再用同一把酶切开。",
        size=19, color=MUTED)
    save(img, "fig-02-three-ends.png")


# ---------------------------------------------------------------- fig 03
def fig03():
    img, d = canvas(780)
    txt(d, (80, 46), "环状质粒：切几刀，就得到几段", size=33, bold=True)
    txt(d, (80, 98), "同一个 5 000 bp 的质粒，位点数不同，电泳看到的条带数就不同。",
        size=21, color=MUTED)

    rows = [
        (1, [5000], "1 个位点 → 1 条 5 000 bp 线性 DNA", "环被打开，长度不变"),
        (2, [3000, 2000], "2 个位点 → 2 个片段", "3 000 bp + 2 000 bp"),
        (3, [1200, 1800, 2000], "3 个位点 → 3 个片段", "1 200 + 1 800 + 2 000 bp"),
    ]
    total = 5000
    bar_w = 640

    for i, (n, sizes, claim, note) in enumerate(rows):
        y = 196 + i * 182
        cx, cy, r = 150, y + 44, 52
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GREEN, width=3)
        for k in range(n):
            ang = -math.pi / 2 + k * 2 * math.pi / n
            d.line([(cx + (r - 13) * math.cos(ang), cy + (r - 13) * math.sin(ang)),
                    (cx + (r + 13) * math.cos(ang), cy + (r + 13) * math.sin(ang))],
                   fill=CUT, width=4)

        bx = 300
        txt(d, (bx, y - 4), claim, size=24, bold=True)
        txt(d, (bx, y + 32), note, size=20, color=MUTED)

        x = bx
        for j, s in enumerate(sizes):
            w = bar_w * s / total
            fill = GREEN if j % 2 == 0 else GREEN_MID
            d.rounded_rectangle([x, y + 64, x + w - 6, y + 98], radius=6, fill=fill)
            txt(d, (x + (w - 6) / 2, y + 81), f"{s:,}".replace(",", " "), size=20,
                color="#ffffff" if j % 2 == 0 else INK, bold=True, anchor="mm")
            x += w

    txt(d, (80, 720), "推论：线性 DNA 上有 n 个位点，完全酶切得到 n+1 个片段；环状 DNA 上则是 n 个片段。",
        size=20, color=INK)
    save(img, "fig-03-plasmid-fragments.png")


# ---------------------------------------------------------------- fig 04
def fig04():
    img, d = canvas(720)
    txt(d, (80, 46), "BsaI（Type IIS）：识别框在切口上游，切完位点就离开了", size=33, bold=True)
    txt(d, (80, 98), "识别与切割分离，因此能切出任意 4 nt 的黏性末端——Golden Gate 组装的基础。",
        size=21, color=MUTED)

    x0, cw = 180, 56
    top = "GGTCTCNNNNNN"
    bot = "CCAGAGNNNNNN"
    top_cy, bot_cy = 320, 386

    txt(d, (x0 - 18, top_cy - 62), "识别序列 GGTCTC", size=20, color=GREEN, bold=True, anchor="ls")
    txt(d, (x0 + 9 * cw, top_cy - 62), "间隔（spacer）", size=20, color=FAINT, anchor="ms")

    # spacer 区域
    d.rectangle([x0 + 6 * cw + 10, top_cy - 34, x0 + 12 * cw + 6, bot_cy + 34], outline=LINE, width=2)
    # 识别框
    d.rounded_rectangle([x0 - 20, top_cy - 50, x0 + 6 * cw + 6, bot_cy + 50],
                        radius=14, fill=GREEN_PALE, outline=GREEN_MID, width=2)

    # 突出端（下链第 8–11 位）
    d.rounded_rectangle([x0 + 7 * cw + 4, bot_cy - 28, x0 + 11 * cw - 4, bot_cy + 28],
                        radius=8, fill=AMBER_PALE)

    letters(d, x0, top_cy, top, cw, size=38)
    letters(d, x0, bot_cy, bot, cw, size=38)

    cut_top_x = x0 + 7 * cw
    cut_bot_x = x0 + 11 * cw
    cut_bar(d, cut_top_x, top_cy)
    cut_bar(d, cut_bot_x, bot_cy)

    txt(d, (x0, bot_cy + 84),
        "红色竖线是切口：上链在识别框外第 1 个碱基之后，下链在第 5 个碱基之后", size=19,
        color=CUT, anchor="ls")
    dim(d, cut_top_x, cut_bot_x, bot_cy + 118, "4 nt 突出端：序列由设计者决定", color=CUT,
        size=19, above=False)

    bx = 1000
    d.rounded_rectangle([bx - 30, 210, 1340, 470], radius=14, fill="#fbfcfb", outline=LINE, width=2)
    txt(d, (bx, 236), "为什么它重要", size=22, bold=True)
    lines = ["识别框在切割后随小片段离开，接合处",
             "不再含 BsaI 位点；于是同一管反应里",
             "可以反复切、一次性拼装多个片段。"]
    for i, s in enumerate(lines):
        txt(d, (bx, 280 + i * 34), s, size=18, color="#43554b")
    txt(d, (bx, 396), "局限：接头序列需专门设计，", size=18, color=AMBER, bold=True)
    txt(d, (bx, 426), "否则不会按预期顺序拼接。", size=18, color=AMBER, bold=True)

    txt(d, (80, 606), "对照图 1：EcoRI 的切口落在识别序列内部，切完位点就被一分为二；BsaI 的切口在序列之外，",
        size=19, color=MUTED)
    txt(d, (80, 638), "识别框完整保留在切下来的小片段上，所以接合处是「干净」的。",
        size=19, color=MUTED)
    save(img, "fig-04-bsai-type-iis.png")


# ---------------------------------------------------------------- fig 05
def fig05():
    img, d = canvas(900)
    txt(d, (80, 46), "从切到验：构建与验证", size=33, bold=True)
    txt(d, (80, 98), "切开 → 拼上 → 转化 → 用酶切和测序证明接对了。",
        size=21, color=MUTED)

    cx1, cy1, r = 230, 330, 104
    d.ellipse([cx1 - r, cy1 - r, cx1 + r, cy1 + r], outline=GREEN, width=4)
    d.arc([cx1 - r, cy1 - r, cx1 + r, cy1 + r], start=-64, end=8, fill=CUT, width=7)
    txt(d, (cx1, cy1 - 14), "载体", size=24, bold=True, anchor="mm")
    txt(d, (cx1, cy1 + 22), "多克隆位点", size=18, color=MUTED, anchor="mm")
    txt(d, (cx1, cy1 + r + 36), "切开位点", size=19, color=CUT, bold=True, anchor="ms")

    ix = 476
    txt(d, (ix, 232), "插入片段", size=24, bold=True, anchor="ms")
    d.rounded_rectangle([ix - 118, 280, ix + 118, 336], radius=10, fill=GREEN_MID)
    txt(d, (ix, 308), "目的基因", size=19, color=INK, bold=True, anchor="mm")
    d.rounded_rectangle([ix - 140, 288, ix - 120, 328], radius=6, fill=AMBER_PALE)
    d.rounded_rectangle([ix + 120, 288, ix + 140, 328], radius=6, fill=AMBER_PALE)
    txt(d, (ix, 370), "两端带互补突出端", size=18, color=AMBER, anchor="ms")

    d.line([(636, 308), (716, 308)], fill=GREEN, width=3)
    arrow_head(d, 720, 308, 1, size=12, color=GREEN)
    txt(d, (676, 286), "连接酶", size=17, color=GREEN, anchor="ms")

    cx2, cy2 = 900, 330
    d.ellipse([cx2 - r, cy2 - r, cx2 + r, cy2 + r], outline=GREEN, width=4)
    d.arc([cx2 - r, cy2 - r, cx2 + r, cy2 + r], start=-28, end=44, fill=AMBER, width=9)
    txt(d, (cx2, cy2 - 10), "重组质粒", size=23, bold=True, anchor="mm")
    txt(d, (cx2, cy2 + 24), "目的基因已插入", size=18, color=MUTED, anchor="mm")
    txt(d, (cx2, cy2 + r + 36), "接合处序列改变", size=19, color=AMBER, bold=True, anchor="ms")

    d.line([(80, 540), (1320, 540)], fill=LINE, width=2)
    txt(d, (80, 572), "验证：酶切看大小，测序看接合处", size=24, bold=True)

    gx, gy = 110, 668
    lane_w, lane_h = 118, 176
    d.rounded_rectangle([gx, gy, gx + lane_w * 3, gy + lane_h], radius=8, fill="#f3f6f3",
                        outline=LINE, width=2)
    lanes = [("Marker", [(0.10, "5.0"), (0.45, "2.0"), (0.72, "1.0")], True),
             ("空载体", [(0.42, "4.6")], False),
             ("重组质粒", [(0.18, "5.4"), (0.70, "0.8")], False)]
    for i, (name, bands, is_marker) in enumerate(lanes):
        lx = gx + i * lane_w
        if i:
            d.line([(lx, gy), (lx, gy + lane_h)], fill=LINE, width=1)
        txt(d, (lx + lane_w / 2, gy - 14), name, size=18, color=MUTED, anchor="ms")
        for pos, label in bands:
            y = gy + 22 + pos * (lane_h - 46)
            d.rounded_rectangle([lx + 18, y, lx + 70, y + 9], radius=4,
                                fill="#8a9a90" if is_marker else INK)
            if not is_marker:
                txt(d, (lx + 78, y + 4), label, size=17, color=MUTED, anchor="lm")

    txt(d, (630, 620), "判读逻辑", size=21, bold=True)
    checks = ["空载体被切开后只有一条 4.6 kb 带；",
              "重组质粒多出一条约 5.4 kb 带，",
              "外加一条 0.8 kb 的插入片段带，",
              "说明片段确实进去了。",
              "方向不确定时，补一个不对称双酶切，",
              "或直接用测序读一遍接合处。"]
    for i, s in enumerate(checks):
        txt(d, (630, 656 + i * 32), s, size=19, color="#43554b")

    save(img, "fig-05-cloning-and-check.png")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    fig01()
    fig02()
    fig03()
    fig04()
    fig05()
