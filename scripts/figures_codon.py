# -*- coding: utf-8 -*-
"""Concept figures for the Codon article.

Run: python scripts/figures_codon.py
Output: public/images/codon/fig-*.png (1400 px wide, 2x supersampled)
"""
from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent / "public" / "images" / "codon"
OUT.mkdir(parents=True, exist_ok=True)
W, S = 1400, 2

INK = "#1d3027"
MUTED = "#6f8078"
FAINT = "#95a49b"
LINE = "#d9e3db"
PALE = "#f6f9f7"
GREEN, GREEN_DARK, GREEN_PALE, GREEN_MID = "#287b55", "#1b5a3d", "#eaf3ed", "#b9d6c4"
AMBER, AMBER_DARK, AMBER_PALE, AMBER_MID = "#9b6a18", "#7d5310", "#f8efdc", "#e5c98f"
BLUE, BLUE_DARK, BLUE_PALE, BLUE_MID = "#2f6f9f", "#24567b", "#e8f1f7", "#b9d0e2"
RED, RED_DARK, RED_PALE, RED_MID = "#c04a43", "#8f312c", "#fbeceb", "#e8b4b0"
PURPLE, PURPLE_DARK, PURPLE_PALE, PURPLE_MID = "#66588f", "#4d4171", "#efecf6", "#cfc6e0"
GRAY_PALE, GRAY_MID = "#eef1ef", "#cbd4ce"

F_REG, F_BOLD = "C:/Windows/Fonts/msyh.ttc", "C:/Windows/Fonts/msyhbd.ttc"
F_MONO, F_MONO_B = "C:/Windows/Fonts/consola.ttf", "C:/Windows/Fonts/consolab.ttf"
_cache: dict[tuple[int, bool, bool], ImageFont.FreeTypeFont] = {}


def font(size, bold=False, mono=False):
    key = (size, bold, mono)
    if key not in _cache:
        path = (F_MONO_B if bold else F_MONO) if mono else (F_BOLD if bold else F_REG)
        _cache[key] = ImageFont.truetype(path, size * S)
    return _cache[key]


def P(x, y):
    return (x * S, y * S)


def canvas(h):
    img = Image.new("RGB", (W * S, h * S), "#ffffff")
    return img, ImageDraw.Draw(img)


def text(d, xy, s, size=21, color=INK, bold=False, mono=False, anchor="la"):
    d.text(P(xy[0], xy[1]), s, font=font(size, bold, mono), fill=color, anchor=anchor)


def tw(d, s, size=21, bold=False, mono=False):
    return d.textlength(s, font=font(size, bold, mono)) / S


def wrap(d, s, maxw, size=21, bold=False):
    f, lines, cur = font(size, bold), [], ""
    for ch in s:
        if d.textlength(cur + ch, font=f) / S <= maxw:
            cur += ch
        else:
            lines.append(cur)
            cur = ch
    return lines + ([cur] if cur else [])


def paragraph(d, xy, s, maxw, size=18, color=MUTED, bold=False, leading=8):
    x, y = xy
    lines = wrap(d, s, maxw, size, bold)
    for i, line in enumerate(lines):
        text(d, (x, y + i * (size + leading)), line, size, color, bold)
    return y + len(lines) * (size + leading)


def card(d, box, fill="#ffffff", outline=LINE, width=2, radius=16):
    x1, y1, x2, y2 = box
    d.rounded_rectangle([x1 * S, y1 * S, x2 * S, y2 * S], radius=radius * S,
                        fill=fill, outline=outline, width=width)


def arrow(d, x1, y1, x2, y2, color=MUTED, width=4, head=11):
    ang = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - math.cos(ang) * head * 0.85, y2 - math.sin(ang) * head * 0.85
    d.line([P(x1, y1), P(bx, by)], fill=color, width=width * S)
    left = (x2 - math.cos(ang - 0.48) * head, y2 - math.sin(ang - 0.48) * head)
    right = (x2 - math.cos(ang + 0.48) * head, y2 - math.sin(ang + 0.48) * head)
    d.polygon([P(x2, y2), P(*left), P(*right)], fill=color)


def codon_box(d, x, y, w, h, codon, aa, fill, outline, fg, codon_size=16, aa_size=12,
              start=False, stop=False):
    d.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S], radius=7 * S,
                        fill=fill, outline=outline, width=2)
    if stop:
        text(d, (x + w / 2, y + 7), codon, codon_size, fg, True, True, "ma")
        text(d, (x + w / 2, y + h - 18), "Stop", aa_size, fg, True, False, "ma")
        return
    text(d, (x + 6, y + 5), codon, codon_size, fg, True, True)
    text(d, (x + w - 6, y + h - 17), aa, aa_size, fg, False, False, "ra")
    if start:
        d.ellipse([(x + w - 11) * S, (y + 5) * S, (x + w - 5) * S, (y + 11) * S], fill=GREEN)


def save(img, h, name):
    img = img.resize((W, h), Image.LANCZOS)
    img.save(OUT / name, optimize=True)
    print("saved", OUT / name)


# ------------------------------------------------------------------ fig 01
def fig01():
    H = 760
    img, d = canvas(H)
    text(d, (64, 38), "一个密码子，是三个碱基组成的一次选择", 34, INK, True)
    text(d, (64, 92), "DNA 上的三联体被抄成 mRNA；核糖体每次读三个碱基，tRNA 把对应的氨基酸送进来。", 19, MUTED)

    for box, fill, outline in [
        ((60, 150, 390, 482), BLUE_PALE, BLUE_MID),
        ((420, 150, 750, 482), GREEN_PALE, GREEN_MID),
        ((780, 150, 1110, 482), AMBER_PALE, AMBER_MID),
        ((1140, 150, 1342, 482), PURPLE_PALE, PURPLE_MID),
    ]:
        card(d, box, fill, outline)

    for x, s, c in [(78, "01 / 存档", BLUE), (438, "02 / 转录", GREEN),
                    (798, "03 / 配对", AMBER), (1158, "04 / 成链", PURPLE)]:
        text(d, (x, 166), s, 15, c, True)

    # DNA
    text(d, (78, 205), "DNA", 29, BLUE_DARK, True)
    text(d, (78, 244), "编码链", 15, MUTED)
    text(d, (78, 273), "5′-ATG GGT CCA-3′", 20, INK, True, True)
    text(d, (78, 310), "模板链", 15, MUTED)
    text(d, (78, 338), "3′-TAC CCA GGT-5′", 17, MUTED, False, True)
    text(d, (78, 398), "A 配 T，C 配 G。", 16, MUTED)
    text(d, (78, 423), "DNA 用 T，RNA 用 U。", 16, MUTED)

    # mRNA
    text(d, (438, 205), "mRNA", 29, GREEN_DARK, True)
    text(d, (438, 244), "5′ → 3′", 15, MUTED)
    text(d, (438, 274), "5′-AUG GGU CCA-3′", 20, INK, True, True)
    for x0, codon, aa, col in [(440, "AUG", "Met", GREEN), (518, "GGU", "Gly", AMBER), (596, "CCA", "Pro", BLUE)]:
        d.line([P(x0, 312), P(x0, 320), P(x0 + 64, 320), P(x0 + 64, 312)], fill=col, width=4)
        text(d, (x0 + 32, 327), codon, 14, col, True, True, "ma")
        text(d, (x0 + 32, 349), aa, 14, MUTED, True, False, "ma")
    text(d, (438, 405), "三联体就是“词”；", 16, MUTED)
    text(d, (438, 430), "词与词之间没有空格。", 16, MUTED)

    # tRNA
    text(d, (798, 205), "tRNA", 29, AMBER_DARK, True)
    text(d, (798, 244), "反密码子与密码子配对", 15, MUTED)
    cx = 942
    d.rounded_rectangle([(cx - 33) * S, 292 * S, (cx + 33) * S, 357 * S], radius=15 * S,
                        fill="#ffffff", outline=AMBER_MID, width=2)
    d.ellipse([(cx - 27) * S, 300 * S, (cx + 27) * S, 322 * S], outline=AMBER, width=2)
    text(d, (cx, 304), "tRNA", 12, AMBER_DARK, True, False, "ma")
    text(d, (cx, 332), "CCA", 17, AMBER_DARK, True, True, "ma")
    text(d, (cx, 363), "反密码子 3′→5′", 12, MUTED, False, False, "ma")
    d.line([P(cx - 42, 388), P(cx + 42, 388)], fill=AMBER, width=3)
    text(d, (cx, 400), "密码子  GGU", 17, INK, True, True, "ma")
    d.ellipse([(cx - 22) * S, 262 * S, (cx + 22) * S, 284 * S], fill=AMBER, outline=AMBER_DARK, width=1)
    text(d, (cx, 265), "Gly", 11, "#ffffff", True, False, "ma")
    text(d, (798, 430), "反密码子读密码子；", 16, MUTED)
    text(d, (798, 455), "配对不上，tRNA 就换一个。", 16, MUTED)

    # protein
    text(d, (1158, 205), "蛋白质", 27, PURPLE_DARK, True)
    text(d, (1158, 244), "氨基酸按顺序连成链", 14, MUTED)
    for i, (name, col) in enumerate([("Met", GREEN), ("Gly", AMBER), ("Pro", BLUE)]):
        y = 278 + i * 50
        d.ellipse([1158 * S, y * S, 1196 * S, (y + 30) * S], fill=col)
        text(d, (1163, y + 5), name[0], 14, "#ffffff", True)
        text(d, (1206, y + 3), name, 15, INK, True)
        if i < 2:
            d.line([P(1177, y + 32), P(1177, y + 46)], fill=FAINT, width=2)
    text(d, (1158, 430), "…再折叠成有功能的蛋白质", 14, MUTED)

    for x in (398, 758, 1118):
        arrow(d, x, 316, x + 16, 316, FAINT, 3, 9)

    card(d, (60, 510, 1340, 706), fill=PALE, outline=LINE)
    text(d, (84, 528), "核糖体的一轮循环：识别 → 成键 → 移位", 22, INK, True)
    steps = [
        ("识别", "A 位点接收氨基酰-tRNA；反密码子与密码子配对。"),
        ("成键", "P 位点上的肽链转到新氨基酸，链延长一个残基。"),
        ("移位", "核糖体前进三个碱基，空出 A 位点。"),
    ]
    for i, (head, body) in enumerate(steps):
        x = 84 + i * 420
        text(d, (x, 580), f"0{i + 1}", 15, GREEN, True)
        text(d, (x + 34, 576), head, 19, GREEN_DARK, True)
        paragraph(d, (x, 612), body, 356, 15, MUTED, leading=7)
        if i < 2:
            arrow(d, x + 388, 610, x + 404, 610, FAINT, 3, 8)
    text(d, (84, 676), "方向固定：mRNA 5′→3′，新肽链从 N 端加到 C 端。", 15, MUTED)
    save(img, H, "fig-01-codon-flow.png")


# ------------------------------------------------------------------ fig 02
TABLE = {
    "U": {
        "U": [("UUU", "Phe"), ("UUC", "Phe"), ("UUA", "Leu"), ("UUG", "Leu")],
        "C": [("UCU", "Ser"), ("UCC", "Ser"), ("UCA", "Ser"), ("UCG", "Ser")],
        "A": [("UAU", "Tyr"), ("UAC", "Tyr"), ("UAA", "Stop"), ("UAG", "Stop")],
        "G": [("UGU", "Cys"), ("UGC", "Cys"), ("UGA", "Stop"), ("UGG", "Trp")],
    },
    "C": {
        "U": [("CUU", "Leu"), ("CUC", "Leu"), ("CUA", "Leu"), ("CUG", "Leu")],
        "C": [("CCU", "Pro"), ("CCC", "Pro"), ("CCA", "Pro"), ("CCG", "Pro")],
        "A": [("CAU", "His"), ("CAC", "His"), ("CAA", "Gln"), ("CAG", "Gln")],
        "G": [("CGU", "Arg"), ("CGC", "Arg"), ("CGA", "Arg"), ("CGG", "Arg")],
    },
    "A": {
        "U": [("AUU", "Ile"), ("AUC", "Ile"), ("AUA", "Ile"), ("AUG", "Met")],
        "C": [("ACU", "Thr"), ("ACC", "Thr"), ("ACA", "Thr"), ("ACG", "Thr")],
        "A": [("AAU", "Asn"), ("AAC", "Asn"), ("AAA", "Lys"), ("AAG", "Lys")],
        "G": [("AGU", "Ser"), ("AGC", "Ser"), ("AGA", "Arg"), ("AGG", "Arg")],
    },
    "G": {
        "U": [("GUU", "Val"), ("GUC", "Val"), ("GUA", "Val"), ("GUG", "Val")],
        "C": [("GCU", "Ala"), ("GCC", "Ala"), ("GCA", "Ala"), ("GCG", "Ala")],
        "A": [("GAU", "Asp"), ("GAC", "Asp"), ("GAA", "Glu"), ("GAG", "Glu")],
        "G": [("GGU", "Gly"), ("GGC", "Gly"), ("GGA", "Gly"), ("GGG", "Gly")],
    },
}
CLASS = {
    "Ala": "np", "Val": "np", "Leu": "np", "Ile": "np", "Met": "np", "Phe": "np",
    "Trp": "np", "Pro": "np", "Gly": "np",
    "Ser": "p", "Thr": "p", "Cys": "p", "Tyr": "p", "Asn": "p", "Gln": "p",
    "Asp": "a", "Glu": "a", "Lys": "b", "Arg": "b", "His": "b",
}
STYLE = {
    "np": (AMBER_PALE, AMBER_MID, AMBER_DARK),
    "p": (GREEN_PALE, GREEN_MID, GREEN_DARK),
    "a": (RED_PALE, RED_MID, RED_DARK),
    "b": (BLUE_PALE, BLUE_MID, BLUE_DARK),
    "stop": (GRAY_PALE, GRAY_MID, "#5f6d65"),
}


def fig02():
    H = 780
    img, d = canvas(H)
    text(d, (64, 36), "64 个格子，一张遗传密码表", 34, INK, True)
    text(d, (64, 90), "先看第一碱基所在分区，再按第二碱基找行、第三碱基找列。每格是一个密码子及其氨基酸。", 18, MUTED)

    for first, bx, accent in [("U", 64, BLUE), ("C", 392, GREEN), ("A", 720, AMBER), ("G", 1048, PURPLE)]:
        d.rounded_rectangle([bx * S, 148 * S, (bx + 288) * S, 184 * S], radius=10 * S, fill=accent)
        text(d, (bx + 14, 156), f"第一碱基  {first}", 18, "#ffffff", True)
        text(d, (bx + 54, 196), "第三碱基 →", 12, MUTED, True)
        for j, third in enumerate("UCAG"):
            text(d, (bx + 83 + j * 61, 213), third, 14, accent, True, True, "ma")
        for i, second in enumerate("UCAG"):
            y = 232 + i * 57
            text(d, (bx + 12, y + 16), second, 15, accent, True, True)
            for j, (codon, aa) in enumerate(TABLE[first][second]):
                fill, outline, fg = STYLE["stop" if aa == "Stop" else CLASS[aa]]
                codon_box(d, bx + 38 + j * 61, y, 58, 51, codon, aa, fill, outline, fg,
                          start=(codon == "AUG"), stop=(aa == "Stop"))

    y = 490
    text(d, (64, y), "按侧链性质粗略着色：", 15, MUTED)
    lx = 238
    for label, key in [("非极性 / 疏水", "np"), ("极性 / 不带电", "p"), ("酸性", "a"),
                       ("碱性", "b"), ("终止", "stop")]:
        fill, outline, _ = STYLE[key]
        d.rounded_rectangle([lx * S, (y - 2) * S, (lx + 20) * S, (y + 14) * S],
                            radius=4 * S, fill=fill, outline=outline, width=2)
        text(d, (lx + 28, y - 4), label, 14, MUTED)
        lx += tw(d, label, 14) + 62
    d.ellipse([1262 * S, (y + 1) * S, 1272 * S, (y + 11) * S], fill=GREEN)
    text(d, (1278, y - 4), "起始", 14, MUTED)

    points = [
        ("4 × 4 × 4 = 64", "四种碱基、三位排列，共 64 种组合；没有重复的格子，也没有空格子。"),
        ("61 + 3", "61 个有义密码子编码 20 种标准氨基酸；UAA、UAG、UGA 是终止信号。"),
        ("反过来的账不成立", "一个密码子只对应一种氨基酸；一种氨基酸却可以由多个密码子编码。"),
    ]
    for i, (head, body) in enumerate(points):
        x = 64 + i * 430
        card(d, (x, 550, x + 404, 704), "#ffffff", LINE)
        text(d, (x + 20, 568), head, 21, INK, True)
        paragraph(d, (x + 20, 606), body, 360, 15, MUTED, leading=7)

    text(d, (64, 728), "标准遗传密码（NCBI 表 1）。线粒体、部分纤毛虫和少数细菌使用变体密码表；图中不展开。", 14, FAINT)
    save(img, H, "fig-02-codon-table.png")


# ------------------------------------------------------------------ fig 03
def fig03():
    H = 780
    img, d = canvas(H)
    text(d, (64, 38), "61 个有义密码子，如何分给 20 种氨基酸", 34, INK, True)
    text(d, (64, 92), "简并性（degeneracy）：不同的密码子可以指定同一个氨基酸。密码子数不是平均分配的。", 18, MUTED)

    rows = [
        ("6 个", 6, "Leu · Ser · Arg", "3 种", AMBER, AMBER_PALE, AMBER_MID),
        ("4 个", 4, "Val · Pro · Thr · Ala · Gly", "5 种", GREEN, GREEN_PALE, GREEN_MID),
        ("3 个", 3, "Ile", "1 种", BLUE, BLUE_PALE, BLUE_MID),
        ("2 个", 2, "Phe · Tyr · His · Gln · Asn · Lys · Asp · Glu · Cys", "9 种", PURPLE, PURPLE_PALE, PURPLE_MID),
        ("1 个", 1, "Met · Trp", "2 种", RED, RED_PALE, RED_MID),
    ]
    y = 160
    for count_label, n, members, kinds, accent, pale, mid in rows:
        card(d, (60, y, 738, y + 78), "#ffffff", LINE)
        text(d, (80, y + 13), count_label, 19, accent, True)
        text(d, (80, y + 43), "密码子", 12, MUTED)
        for k in range(6):
            sx = 176 + k * 26
            fill = pale if k < n else "#ffffff"
            outline = mid if k < n else "#edf1ee"
            d.rounded_rectangle([sx * S, (y + 24) * S, (sx + 18) * S, (y + 50) * S],
                                radius=4 * S, fill=fill, outline=outline, width=2)
        text(d, (346, y + 20), members, 14, INK, True)
        text(d, (346, y + 45), f"{kinds}氨基酸", 13, MUTED)
        y += 86

    card(d, (60, 606, 738, 690), PALE, LINE)
    text(d, (80, 620), "3×6 + 5×4 + 1×3 + 9×2 + 2×1 = 61", 18, INK, True, True)
    text(d, (80, 654), "三组六重、五组四重、一组三重、九组二重、两组一重。", 14, MUTED)

    card(d, (766, 150, 1340, 730), GREEN_PALE, GREEN_MID)
    text(d, (792, 170), "第三位为什么常常“不算数”", 24, GREEN_DARK, True)
    text(d, (792, 206), "密码子与反密码子反向平行配对；摆动发生在第三位。", 14, MUTED)

    text(d, (792, 250), "mRNA 密码子  5′ → 3′", 13, MUTED, True)
    for i, b in enumerate("GGU"):
        x = 820 + i * 74
        d.rounded_rectangle([x * S, 274 * S, (x + 58) * S, 318 * S], radius=8 * S,
                            fill="#ffffff", outline=GREEN_MID, width=3)
        text(d, (x + 29, 283), b, 20, INK, True, True, "ma")
        text(d, (x + 29, 326), str(i + 1), 12, MUTED, False, False, "ma")

    text(d, (792, 374), "tRNA 反密码子  3′ → 5′", 13, MUTED, True)
    for i, b in enumerate("CCG"):
        x = 820 + i * 74
        fill, outline, color = (AMBER_PALE, AMBER, AMBER_DARK) if i == 2 else ("#ffffff", GREEN_MID, INK)
        d.rounded_rectangle([x * S, 398 * S, (x + 58) * S, 442 * S], radius=8 * S,
                            fill=fill, outline=outline, width=4 if i == 2 else 3)
        text(d, (x + 29, 407), b, 20, color, True, True, "ma")

    for i in range(3):
        x = 849 + i * 74
        d.line([P(x, 320), P(x, 396)], fill=AMBER if i == 2 else GREEN_MID, width=3)
        text(d, (x + 8, 350), "摆动" if i == 2 else "严格", 12, AMBER if i == 2 else GREEN, True)

    text(d, (820, 456), "密码子第 1 位  对应  反密码子第 3 位", 12, MUTED)
    text(d, (820, 476), "密码子第 3 位  对应  反密码子第 1 位（5′ 端）", 12, MUTED)

    bullets = [
        ("前两位通常严格配对", "决定“这是不是同一个氨基酸”的主要信息在这里。"),
        ("第三位可以摆动", "G·U、I·U/C/A 等非标准配对，让一把 tRNA 读多个同义密码子。"),
        ("简并 ≠ 歧义", "一个密码子仍只对应一种氨基酸；变的是反密码子，不是密码子的含义。"),
    ]
    y = 514
    for head, body in bullets:
        d.ellipse([792 * S, (y + 4) * S, 800 * S, (y + 12) * S], fill=GREEN)
        text(d, (812, y), head, 16, GREEN_DARK, True)
        paragraph(d, (812, y + 25), body, 480, 13, MUTED, leading=6)
        y += 64

    text(d, (64, 720), "注：密码子计数按标准遗传密码；终止密码子不编码氨基酸，因此不进入上面的 61 个。", 13, FAINT)
    save(img, H, "fig-03-degeneracy-wobble.png")


# ------------------------------------------------------------------ fig 04
def fig04():
    H = 820
    img, d = canvas(H)
    text(d, (64, 36), "同一串碱基，三种读法", 34, INK, True)
    text(d, (64, 90), "读框（reading frame）由起点决定。核糖体从起始密码子开始，每次移动三个碱基，不重叠。", 18, MUTED)

    seq = "AUGGCAUUCGGUACCUAA"
    x0, bw = 190, 62
    text(d, (64, 144), "mRNA  5′ → 3′", 13, MUTED, True)
    for i, b in enumerate(seq):
        x = x0 + i * bw
        d.rectangle([x * S, 174 * S, (x + bw - 3) * S, 216 * S], fill="#ffffff", outline=LINE, width=2)
        text(d, (x + (bw - 3) / 2, 183), b, 17, INK, True, True, "ma")
        text(d, (x + (bw - 3) / 2, 222), str(i + 1), 10, FAINT, False, False, "ma")

    rows = [
        (1, "读框 +1", GREEN, GREEN_PALE, GREEN_MID,
         [("AUG", "Met"), ("GCA", "Ala"), ("UUC", "Phe"), ("GGU", "Gly"), ("ACC", "Thr"), ("UAA", "Stop")],
         "从第 1 位开始：AUG 是起始密码子；UAA 终止"),
        (2, "读框 +2", MUTED, "#ffffff", LINE,
         [("UGG", "Trp"), ("CAU", "His"), ("UCG", "Ser"), ("GUA", "Val"), ("CCU", "Pro"), ("AA", "—")],
         "从第 2 位开始；末尾不足三个碱基"),
        (3, "读框 +3", MUTED, "#ffffff", LINE,
         [("GGC", "Gly"), ("AUU", "Ile"), ("CGG", "Arg"), ("UAC", "Tyr"), ("CUA", "Leu"), ("A", "—")],
         "从第 3 位开始；末尾不足三个碱基"),
    ]
    for ri, (offset, label, accent, pale, mid, codons, note) in enumerate(rows):
        y = 286 + ri * 112
        hi = ri == 0
        if hi:
            card(d, (60, y - 18, 1340, y + 78), GREEN_PALE, GREEN_MID)
        text(d, (78, y - 2), label, 15, accent, True)
        text(d, (78, y + 21), f"起点 {offset}", 12, MUTED)
        for ci, (codon, aa) in enumerate(codons):
            x = x0 + (offset - 1) * bw + ci * bw * 3
            if len(codon) == 3:
                codon_box(d, x, y - 6, bw * 3 - 6, 54, codon, aa, pale, mid,
                          accent if hi else MUTED, start=False, stop=(aa == "Stop"))
            else:
                w = len(codon) * bw - 3
                d.rounded_rectangle([x * S, (y - 6) * S, (x + w) * S, (y + 48) * S],
                                    radius=7 * S, fill="#ffffff", outline=LINE, width=2)
                text(d, (x + 6, y + 1), codon, 15, FAINT, True, True)
                text(d, (x + w - 6, y + 27), "—", 13, FAINT, False, False, "ra")
        text(d, (78, y + 51), note, 12, accent if hi else MUTED)

    card(d, (60, 650, 1340, 780), PALE, LINE)
    text(d, (84, 666), "插入一个碱基，读框就变了", 20, INK, True)
    text(d, (84, 700), "原序列", 13, MUTED, True)
    text(d, (150, 695), "AUG  GCA  UUC", 18, GREEN_DARK, True, True)
    text(d, (332, 699), "→  Met–Ala–Phe", 14, MUTED)
    text(d, (84, 736), "插入 A", 13, RED, True)
    text(d, (150, 731), "AUG  AGC  AUU", 18, RED_DARK, True, True)
    text(d, (332, 735), "→  Met–Ser–Ile …", 14, MUTED)
    text(d, (560, 706), "从插入点之后，所有三联体都换了。", 16, INK, True)
    text(d, (560, 738), "插入或缺失不是 3 的倍数 → 移码；下游常提前遇到终止密码子。", 13, MUTED)
    save(img, H, "fig-04-reading-frame.png")


# ------------------------------------------------------------------ fig 05
def fig05():
    H = 840
    img, d = canvas(H)
    text(d, (64, 36), "密码子优化：改 DNA，不改蛋白质", 34, INK, True)
    text(d, (64, 90), "把同义密码子换成宿主更常用的版本，氨基酸序列不变；但表达量不是优化器能保证的结果。", 18, MUTED)

    card(d, (60, 148, 690, 390), GREEN_PALE, GREEN_MID)
    text(d, (84, 166), "同一段蛋白质：Ala–Ala–Gly–Leu", 21, GREEN_DARK, True)
    text(d, (84, 204), "原始编码序列", 12, MUTED, True)
    text(d, (84, 226), "GCC  GCC  GGC  CTG", 20, INK, True, True)
    text(d, (84, 258), "优化后的序列", 12, MUTED, True)
    text(d, (84, 280), "GCG  GCG  GGT  CTG", 20, AMBER_DARK, True, True)
    for x, w in [(84, 52), (154, 52), (224, 52)]:
        d.line([P(x, 306), P(x + w, 306)], fill=AMBER, width=3)
    text(d, (84, 326), "4 个密码子换了 3 个，氨基酸仍是 Ala–Ala–Gly–Leu。", 13, MUTED)
    text(d, (84, 352), "同义替换：蛋白质层面“静默”，核酸层面未必。", 13, GREEN_DARK)

    card(d, (720, 148, 1340, 390), BLUE_PALE, BLUE_MID)
    text(d, (744, 166), "优化器通常同时看", 21, BLUE_DARK, True)
    items = [
        ("宿主 tRNA 池", "常用密码子对应更多 tRNA，翻译更快。"),
        ("GC 含量", "过高或过低都影响合成、转录与二级结构。"),
        ("mRNA 结构", "5′ 端裹得太紧，会妨碍起始与核糖体扫描。"),
        ("重复与元件", "串联重复、隐蔽剪接位点、意外调控序列。"),
    ]
    for i, (head, body) in enumerate(items):
        y = 206 + i * 44
        text(d, (744, y), "·", 19, BLUE, True)
        text(d, (760, y - 1), head, 15, BLUE_DARK, True)
        text(d, (908, y), body, 13, MUTED)

    text(d, (64, 418), "被换掉的只是字母，可能被改变的是：", 20, INK, True)
    bottoms = [
        ("翻译速度", "密码子与 tRNA 丰度不匹配，核糖体会在局部减速或停顿。", AMBER, AMBER_PALE, AMBER_MID),
        ("mRNA 稳定性", "序列改变二级结构，可能改变半衰期。", GREEN, GREEN_PALE, GREEN_MID),
        ("折叠路径", "翻译速度会影响新生肽链的共翻译折叠，活性未必随产量上升。", PURPLE, PURPLE_PALE, PURPLE_MID),
        ("合成与克隆", "GC、重复和限制位点会改变基因合成、PCR 与克隆的难度。", BLUE, BLUE_PALE, BLUE_MID),
    ]
    for i, (head, body, accent, pale, mid) in enumerate(bottoms):
        x = 64 + i * 320
        card(d, (x, 456, x + 298, 620), pale, mid)
        text(d, (x + 18, 472), f"0{i + 1}", 12, accent, True)
        text(d, (x + 42, 468), head, 18, accent, True)
        paragraph(d, (x + 18, 510), body, 260, 13, MUTED, leading=7)

    card(d, (60, 650, 1340, 790), "#ffffff", GREEN_MID, 3)
    text(d, (84, 668), "密码子优化是假设生成器，不是结论。", 24, GREEN_DARK, True)
    text(d, (84, 708), "CAI 上升 ≠ 表达量上升；序列变“好看” ≠ 蛋白质一定折叠正确。", 15, MUTED)
    text(d, (84, 740), "验证仍然靠：测序确认构建 → SDS-PAGE / Western blot 看产量 → 活性测定看功能。", 15, MUTED)
    save(img, H, "fig-05-codon-optimization.png")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
    fig04()
    fig05()
