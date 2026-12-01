# -*- coding: utf-8 -*-
"""Generate conceptual figures for the Insert article.

Run: python scripts/figures_insert.py
Output: public/images/insert/fig-*.png (1400 px wide, 2x supersampled)
"""
from __future__ import annotations

import math
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent / "public" / "images" / "insert"
OUT.mkdir(parents=True, exist_ok=True)

W = 1400
S = 2  # supersampling factor
BG = "#ffffff"

INK = "#1d3027"
MUTED = "#6f8078"
FAINT = "#8d9c93"
LINE = "#d9e3db"
GREEN = "#287b55"
GREEN_DARK = "#1b5a3d"
GREEN_PALE = "#eaf3ed"
GREEN_MID = "#b9d6c4"
RED = "#c94b44"
RED_PALE = "#fbeceb"
RED_MID = "#e8b4b0"
AMBER = "#a9741f"
AMBER_PALE = "#f8efdc"
AMBER_MID = "#e5c98f"
BLUE = "#2f6f9f"
BLUE_PALE = "#e8f1f7"
PURPLE = "#6b5b95"
PURPLE_PALE = "#efecf6"

F_REG = "C:/Windows/Fonts/msyh.ttc"
F_BOLD = "C:/Windows/Fonts/msyhbd.ttc"
F_MONO = "C:/Windows/Fonts/consola.ttf"
F_MONO_B = "C:/Windows/Fonts/consolab.ttf"

_font_cache: dict[tuple[int, bool, bool], ImageFont.FreeTypeFont] = {}


def font(size: int, bold: bool = False, mono: bool = False):
    key = (size, bold, mono)
    if key not in _font_cache:
        path = (F_MONO_B if bold else F_MONO) if mono else (F_BOLD if bold else F_REG)
        _font_cache[key] = ImageFont.truetype(path, size * S)
    return _font_cache[key]


def P(x, y):
    return (x * S, y * S)


def canvas(h: int):
    img = Image.new("RGB", (W * S, h * S), BG)
    return img, ImageDraw.Draw(img)


def text(d, xy, s, size=21, color=INK, bold=False, mono=False, anchor="la", spacing=4):
    """Draw one line (or explicit newline-separated lines) at design coordinates."""
    f = font(size, bold, mono)
    x, y = xy
    if "\n" in s:
        for i, line in enumerate(s.split("\n")):
            text(d, (x, y + i * (size + spacing)), line, size, color, bold, mono, anchor, spacing)
        return
    d.text(P(x, y), s, font=f, fill=color, anchor=anchor)


def tw(d, s, size=21, bold=False, mono=False):
    return d.textlength(s, font=font(size, bold, mono)) / S


def wrap(d, s, maxw, size=21, bold=False, mono=False):
    f = font(size, bold, mono)
    lines, cur = [], ""
    for ch in s:
        if ch == "\n":
            lines.append(cur)
            cur = ""
            continue
        if d.textlength(cur + ch, font=f) / S <= maxw:
            cur += ch
        else:
            lines.append(cur)
            cur = ch
    if cur:
        lines.append(cur)
    return lines


def paragraph(d, xy, s, maxw, size=19, color=MUTED, bold=False, leading=8, anchor="la"):
    x, y = xy
    lines = wrap(d, s, maxw, size, bold)
    for i, line in enumerate(lines):
        text(d, (x, y + i * (size + leading)), line, size, color, bold, anchor=anchor)
    return y + len(lines) * (size + leading)


def card(d, box, fill="#ffffff", outline=LINE, width=2, radius=16):
    x1, y1, x2, y2 = box
    d.rounded_rectangle([x1 * S, y1 * S, x2 * S, y2 * S], radius=radius * S,
                        fill=fill, outline=outline, width=width * S)


def pill(d, xy, s, size=17, fg=GREEN, bg=GREEN_PALE, bold=True, padx=12, pady=6):
    x, y = xy
    w = tw(d, s, size, bold) + padx * 2
    h = size + pady * 2
    d.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S], radius=h * S / 2,
                        fill=bg, outline=None)
    text(d, (x + padx, y + pady - 1), s, size, fg, bold=bold)
    return w, h


def arrow(d, x1, y1, x2, y2, color=MUTED, width=4, head=11):
    ang = math.atan2(y2 - y1, x2 - x1)
    # shorten line so the head is not overrun
    bx, by = x2 - math.cos(ang) * head * 0.85, y2 - math.sin(ang) * head * 0.85
    d.line([P(x1, y1), P(bx, by)], fill=color, width=width * S)
    left = (x2 - math.cos(ang - 0.48) * head, y2 - math.sin(ang - 0.48) * head)
    right = (x2 - math.cos(ang + 0.48) * head, y2 - math.sin(ang + 0.48) * head)
    d.polygon([P(x2, y2), P(*left), P(*right)], fill=color)


def arc_arrow(d, cx, cy, r, start, end, color, width=8, head=10):
    """Draw an arc from start to end (degrees, 0=east) with a direction arrowhead."""
    n = max(8, int(abs(end - start) / 4))
    pts = []
    for i in range(n + 1):
        a = math.radians(start + (end - start) * i / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.line([P(x, y) for x, y in pts], fill=color, width=width * S, joint="curve")
    a = math.radians(end)
    tip = (cx + r * math.cos(a), cy + r * math.sin(a))
    tang = a + (math.pi / 2 if end > start else -math.pi / 2)
    left = (tip[0] - math.cos(tang - 0.5) * head, tip[1] - math.sin(tang - 0.5) * head)
    right = (tip[0] - math.cos(tang + 0.5) * head, tip[1] - math.sin(tang + 0.5) * head)
    d.polygon([P(*tip), P(*left), P(*right)], fill=color)


def plasmid(d, cx, cy, r, ring=RED, width=14, gap=None,
            insert_arc=None, insert_color=GREEN, insert_width=None, insert_arrow=False):
    """Draw a circular plasmid. gap=(start,end) leaves a white opening.

    insert_arc=(start,end) paints a segment over the backbone.
    """
    if gap is None:
        d.arc([ (cx-r)*S, (cy-r)*S, (cx+r)*S, (cy+r)*S ], 0, 360, fill=ring, width=width*S)
    else:
        d.arc([ (cx-r)*S, (cy-r)*S, (cx+r)*S, (cy+r)*S ], gap[1], gap[0], fill=ring, width=width*S)
    if insert_arc is not None:
        iw = insert_width or width
        if insert_arrow:
            arc_arrow(d, cx, cy, r, insert_arc[0], insert_arc[1], insert_color, width=iw, head=11)
        else:
            d.arc([ (cx-r)*S, (cy-r)*S, (cx+r)*S, (cy+r)*S ],
                  insert_arc[0], insert_arc[1], fill=insert_color, width=iw*S)


def dna_bar(d, x1, x2, cy, color=GREEN, h=14, radius=7, labels=True,
            left="5′", right="3′", label_color=MUTED):
    d.rounded_rectangle([x1 * S, (cy - h / 2) * S, x2 * S, (cy + h / 2) * S],
                        radius=radius * S, fill=color)
    if labels:
        text(d, (x1 - 6, cy), left, 18, label_color, bold=True, anchor="rm")
        text(d, (x2 + 6, cy), right, 18, label_color, bold=True, anchor="lm")


# ------------------------------------------------------------------ fig 01
def fig01():
    H = 790
    img, d = canvas(H)
    text(d, (66, 44), "Insert 不是一种 DNA，而是 DNA 在克隆中的角色", 33, bold=True)
    text(d, (66, 96),
         "同一段 GFP 序列，在客户文件里是目标基因，在反应管里是插入片段。",
         21, MUTED)

    # Insert card
    card(d, (58, 168, 432, 548), fill=GREEN_PALE, outline=GREEN_MID)
    text(d, (82, 190), "Insert", 27, GREEN_DARK, bold=True)
    text(d, (82, 228), "要被送进载体的那一段", 17, MUTED)
    pill(d, (318, 188), "角色", 15, GREEN, "#ffffff")

    dna_bar(d, 104, 386, 330, GREEN, h=16)
    # restriction site blocks
    d.rounded_rectangle([104 * S, 312 * S, 144 * S, 348 * S], radius=5 * S,
                        fill=AMBER_PALE, outline=AMBER_MID, width=1 * S)
    d.rounded_rectangle([346 * S, 312 * S, 386 * S, 348 * S], radius=5 * S,
                        fill=AMBER_PALE, outline=AMBER_MID, width=1 * S)
    text(d, (124, 292), "EcoRI", 14, AMBER, bold=True, anchor="ma")
    text(d, (366, 292), "HindIII", 14, AMBER, bold=True, anchor="ma")
    text(d, (245, 330), "GFP ORF", 17, "#ffffff", bold=True, anchor="mm")
    text(d, (245, 384), "约 720 bp", 18, GREEN_DARK, bold=True, anchor="ma")
    text(d, (82, 430), "来源可以是 PCR 产物、", 17, MUTED)
    text(d, (82, 456), "人工合成片段、cDNA 或", 17, MUTED)
    text(d, (82, 482), "已经切好的基因片段。", 17, MUTED)

    text(d, (458, 330), "+", 45, FAINT, bold=True, anchor="mm")

    # Vector card
    card(d, (500, 168, 862, 548), fill=RED_PALE, outline=RED_MID)
    text(d, (524, 190), "Vector", 27, "#8f312c", bold=True)
    text(d, (524, 228), "负责承载、复制和筛选", 17, MUTED)
    plasmid(d, 681, 374, 78, ring=RED, width=14, gap=(255, 285))
    # MCS opening
    d.line([P(681 + 78 * math.cos(math.radians(255)), 374 + 78 * math.sin(math.radians(255))),
            P(681 + 78 * math.cos(math.radians(285)), 374 + 78 * math.sin(math.radians(285)))],
           fill="#ffffff", width=18 * S)
    text(d, (681, 285), "MCS", 16, AMBER, bold=True, anchor="ma")
    arrow(d, 681, 300, 681, 328, AMBER, width=2, head=7)
    text(d, (575, 370), "ori", 16, "#8f312c", bold=True, anchor="rm")
    text(d, (681, 470), "AmpR", 16, "#8f312c", bold=True, anchor="ma")
    text(d, (681, 508), "pUC19 · 2 686 bp", 17, MUTED, anchor="ma")

    arrow(d, 886, 358, 934, 358, INK, width=4, head=12)

    # Product card
    card(d, (958, 168, 1342, 548), fill="#ffffff", outline=GREEN)
    text(d, (982, 190), "Recombinant plasmid", 25, GREEN_DARK, bold=True)
    text(d, (982, 228), "连接后的新分子", 17, MUTED)
    plasmid(d, 1150, 374, 78, ring=RED, width=14, insert_arc=(205, 335),
            insert_color=GREEN, insert_width=14)
    text(d, (1150, 330), "GFP", 16, GREEN_DARK, bold=True, anchor="mm")
    text(d, (1150, 468), "AmpR", 15, "#8f312c", bold=True, anchor="ma")
    text(d, (1150, 508), "pUC19-GFP · 约 3.3 kb", 17, MUTED, anchor="ma")

    # bottom role ladder
    d.line([P(66, 596), P(1334, 596)], fill=LINE, width=2)
    text(d, (66, 612), "同一段 DNA 的三层身份", 18, INK, bold=True)
    cols = [
        ("GOI", "目标基因", "生物学问题：研究什么", BLUE, BLUE_PALE),
        ("Insert", "插入片段", "构建问题：放哪一段", GREEN, GREEN_PALE),
        ("Clone", "克隆", "实验问题：拿到哪一个", AMBER, AMBER_PALE),
    ]
    for i, (en, cn, note, col, pale) in enumerate(cols):
        x = 66 + i * 432
        d.rounded_rectangle([x * S, 650 * S, (x + 388) * S, 742 * S], radius=10 * S,
                            fill=pale, outline=None)
        text(d, (x + 18, 662), en, 21, col, bold=True)
        text(d, (x + 94, 665), cn, 18, INK, bold=True)
        text(d, (x + 18, 704), note, 16, MUTED)
    text(d, (66, 758), "判断 Insert 只看一件事：它是不是这次构建中，被设计来插入载体的那一段 DNA。",
         17, GREEN_DARK)

    img = img.resize((W, H), Image.LANCZOS)
    img.save(OUT / "fig-01-role-of-insert.png", "PNG", optimize=True)
    print("wrote fig-01", img.size)


# ------------------------------------------------------------------ fig 02
def fig02():
    H = 900
    img, d = canvas(H)
    text(d, (66, 40), "同一个 Insert，两种进法：方向由末端决定", 33, bold=True)
    text(d, (66, 92),
         "单酶切留下两个相同的末端，插入可以正着进，也可以反着进；双酶切用两个不同的末端把方向锁死。",
         20, MUTED)

    # panels
    card(d, (40, 140, 690, 806), fill="#fcfdfc", outline=LINE, radius=18)
    card(d, (710, 140, 1360, 806), fill="#fcfdfc", outline=LINE, radius=18)

    # ---------------- left: single digest
    pill(d, (66, 162), "① 单酶切", 17, GREEN, GREEN_PALE)
    text(d, (66, 202), "两端相同 → 两种方向", 24, INK, bold=True)
    text(d, (66, 238), "EcoRI 切开载体和 Insert，两端都是 AATT 突出端。", 17, MUTED)

    # open vector
    plasmid(d, 162, 358, 62, ring=RED, width=13, gap=(252, 288))
    text(d, (162, 282), "EcoRI", 15, AMBER, bold=True, anchor="ma")
    text(d, (162, 448), "载体", 16, MUTED, anchor="ma")
    text(d, (162, 470), "一个切口", 15, FAINT, anchor="ma")

    # insert
    dna_bar(d, 250, 568, 358, GREEN, h=15)
    d.rounded_rectangle([250 * S, 340 * S, 286 * S, 376 * S], radius=4 * S,
                        fill=AMBER_PALE, outline=AMBER_MID, width=1 * S)
    d.rounded_rectangle([532 * S, 340 * S, 568 * S, 376 * S], radius=4 * S,
                        fill=AMBER_PALE, outline=AMBER_MID, width=1 * S)
    text(d, (250, 318), "EcoRI", 14, AMBER, bold=True, anchor="ma")
    text(d, (568, 318), "EcoRI", 14, AMBER, bold=True, anchor="ma")
    text(d, (409, 358), "GFP 5′→3′", 15, "#ffffff", bold=True, anchor="mm")
    text(d, (409, 448), "同一段 Insert", 16, MUTED, anchor="ma")

    # connector arrows to products
    d.line([P(409, 466), P(409, 512)], fill=LINE, width=2)
    text(d, (424, 480), "两种连接产物", 15, FAINT, anchor="lm")
    d.line([P(250, 512), P(570, 512)], fill=LINE, width=2)
    arrow(d, 250, 512, 250, 534, MUTED, width=3, head=9)
    arrow(d, 570, 512, 570, 534, MUTED, width=3, head=9)

    # two products
    for cx, direction, title, note, col in [
        (250, (215, 325), "正向", "GFP 的 5′→3′ 与载体一致", GREEN),
        (570, (325, 215), "反向", "GFP 的 5′→3′ 与载体相反", AMBER),
    ]:
        plasmid(d, cx, 610, 72, ring=RED, width=13,
                insert_arc=direction, insert_color=col, insert_width=13)
        arc_arrow(d, cx, 610, 38, direction[0], direction[1], col, width=5, head=12)
        text(d, (cx, 704), title, 21, col, bold=True, anchor="ma")
        text(d, (cx, 734), note, 15, MUTED, anchor="ma")

    text(d, (66, 770), "蓝白斑只能告诉你「有插入」，不能告诉你「方向对」。", 16, GREEN_DARK)

    # ---------------- right: double digest
    pill(d, (736, 162), "② 双酶切", 17, GREEN, GREEN_PALE)
    text(d, (736, 202), "两端不同 → 一种方向", 24, INK, bold=True)
    text(d, (736, 238), "EcoRI 与 HindIII 各切一端，末端不再互补。", 17, MUTED)

    plasmid(d, 832, 358, 62, ring=RED, width=13, gap=(195, 215))
    # second gap, drawn as a white patch over the ring
    ang1, ang2 = math.radians(335), math.radians(355)
    d.line([P(832 + 62 * math.cos(ang1), 358 + 62 * math.sin(ang1)),
            P(832 + 62 * math.cos(ang2), 358 + 62 * math.sin(ang2))],
           fill="#ffffff", width=19 * S)
    text(d, (832, 282), "EcoRI", 15, AMBER, bold=True, anchor="ma")
    text(d, (926, 404), "HindIII", 15, BLUE, bold=True, anchor="lm")
    d.line([P(922, 400), P(896, 374)], fill=BLUE, width=3)
    text(d, (832, 448), "载体", 16, MUTED, anchor="ma")
    text(d, (832, 470), "两个不同切口", 15, FAINT, anchor="ma")

    dna_bar(d, 926, 1244, 358, GREEN, h=15)
    d.rounded_rectangle([926 * S, 340 * S, 962 * S, 376 * S], radius=4 * S,
                        fill=AMBER_PALE, outline=AMBER_MID, width=1 * S)
    d.rounded_rectangle([1208 * S, 340 * S, 1244 * S, 376 * S], radius=4 * S,
                        fill=BLUE_PALE, outline="#a9c6d8", width=1 * S)
    text(d, (926, 318), "EcoRI", 14, AMBER, bold=True, anchor="ma")
    text(d, (1244, 318), "HindIII", 14, BLUE, bold=True, anchor="ma")
    text(d, (1085, 358), "GFP 5′→3′", 15, "#ffffff", bold=True, anchor="mm")
    text(d, (1085, 448), "方向已经写在末端里", 16, MUTED, anchor="ma")

    arrow(d, 1085, 466, 1085, 510, MUTED, width=3, head=9)

    plasmid(d, 1085, 610, 78, ring=RED, width=13,
            insert_arc=(208, 332), insert_color=GREEN, insert_width=13)
    arc_arrow(d, 1085, 610, 41, 208, 332, GREEN, width=5, head=12)
    text(d, (1085, 708), "只有一种方向", 21, GREEN, bold=True, anchor="ma")
    text(d, (1085, 738), "EcoRI 端只能接 EcoRI 端", 15, MUTED, anchor="ma")
    text(d, (1085, 770), "方向由末端锁定", 16, GREEN_DARK, anchor="ma")

    # bottom takeaway
    d.line([P(66, 816), P(1334, 816)], fill=LINE, width=2)
    text(d, (66, 832),
         "蓝白斑只回答「有没有插入」；方向、读框和序列，最终要靠酶切图谱与 Sanger 测序确认。",
         17, GREEN_DARK)
    text(d, (66, 864), "读图：彩色弧线 = Insert；红色环 = 载体骨架；内侧箭头 = Insert 的 5′→3′ 方向。",
         15, FAINT)
    text(d, (1090, 864), "单酶切 2 种产物 · 双酶切 1 种产物", 15, FAINT)

    img = img.resize((W, H), Image.LANCZOS)
    img.save(OUT / "fig-03-orientation.png", "PNG", optimize=True)
    print("wrote fig-03", img.size)


# ------------------------------------------------------------------ fig 03
def fig03():
    H = 820
    img, d = canvas(H)
    text(d, (66, 40), "一条 Insert 的 5′→3′ 设计蓝图", 33, bold=True)
    text(d, (66, 92),
         "把接头、起始密码子、ORF、标签和终止密码子排好，再检查它们与载体是否咬合。",
         20, MUTED)

    x0, x1, top, h = 100, 1300, 266, 64
    segs = [
        (100, 240, AMBER, "#ffffff", "EcoRI", 1),
        (240, 340, "#eef2ef", INK, "间隔", 2),
        (340, 400, GREEN_DARK, "#ffffff", "ATG", 3),
        (400, 920, GREEN, "#ffffff", "GFP ORF · 约 720 bp", 4),
        (920, 1060, PURPLE, "#ffffff", "标签 · 可选", 5),
        (1060, 1120, "#384b40", "#ffffff", "TAA", 6),
        (1120, 1300, BLUE, "#ffffff", "HindIII", 7),
    ]
    for a, b, fill, fg, label, n in segs:
        d.rounded_rectangle([a * S, top * S, b * S, (top + h) * S], radius=7 * S, fill=fill)
        text(d, ((a + b) / 2, top + h / 2 - 1), label, 15 if len(label) > 10 else 17,
             fg, bold=True, anchor="mm")
    # boundaries
    for a, b, *_ in segs:
        if a != x0:
            d.line([P(a, top), P(a, top + h)], fill="#ffffff", width=2 * S)

    # numbers and ticks above the bar
    num_col = {1: AMBER, 2: "#8a9a90", 3: GREEN_DARK, 4: GREEN, 5: PURPLE, 6: "#384b40", 7: BLUE}
    for a, b, _fill, _fg, _label, n in segs:
        cx = (a + b) / 2
        d.ellipse([(cx - 14) * S, 206 * S, (cx + 14) * S, 234 * S],
                  fill=num_col[n], outline="#ffffff", width=2 * S)
        text(d, (cx, 220), str(n), 15, "#ffffff", bold=True, anchor="mm")
        d.line([P(cx, 234), P(cx, top)], fill=LINE, width=3)

    # direction
    d.line([P(x0, 352), P(x1, 352)], fill=LINE, width=2)
    arrow(d, x0, 352, x1, 352, GREEN, width=2, head=8)
    text(d, (700, 362), "5′ → 3′（编码链方向）", 15, FAINT, anchor="ma")

    # legend
    items_left = [
        (1, "EcoRI · 5′ 接头", "酶切后留下 5′-AATT 突出端，与同样切开的载体互补。", AMBER),
        (2, "间隔 / 调控元件", "克隆时留 0–6 nt；表达时按宿主放 RBS（细菌）或 Kozak（真核）。", "#8a9a90"),
        (3, "ATG · 起始密码子", "必须与载体启动子和读框匹配；不是所有构建都需要自带 ATG。", GREEN_DARK),
        (4, "GFP ORF · 目标序列", "约 720 bp；先用软件确认内部没有 EcoRI、HindIII 等位点。", GREEN),
    ]
    items_right = [
        (5, "标签 · 可选", "如 6×His；放在终止密码子之前，并与 ORF 同框。", PURPLE),
        (6, "终止密码子", "TAA / TAG / TGA。做 C 端融合时要先去掉它，否则标签不翻译。", "#384b40"),
        (7, "HindIII · 3′ 接头", "与 EcoRI 不同，末端不互补；方向因此被写死。", BLUE),
    ]

    def legend(items, x):
        y = 398
        for n, title, desc, col in items:
            d.ellipse([x * S, (y + 2) * S, (x + 26) * S, (y + 28) * S], fill=col)
            text(d, (x + 13, y + 15), str(n), 14, "#ffffff", bold=True, anchor="mm")
            text(d, (x + 40, y), title, 19, INK, bold=True)
            paragraph(d, (x + 40, y + 30), desc, 540, size=16, color=MUTED, leading=5)
            y += 82

    legend(items_left, 78)
    legend(items_right, 718)

    # reading-frame note
    d.rounded_rectangle([718 * S, 636 * S, 1328 * S, 688 * S], radius=9 * S,
                        fill=AMBER_PALE, outline=None)
    text(d, (734, 648), "读框检查", 16, AMBER, bold=True)
    text(d, (810, 648), "ORF 的第一个碱基要落在载体读框里；加标签时最容易错位。", 15, INK)

    # bottom checklist
    d.line([P(66, 710), P(1334, 710)], fill=LINE, width=2)
    text(d, (66, 724), "下单前 60 秒检查", 17, INK, bold=True)
    checks = ["内部位点已查", "两端不同 → 方向可控", "读框与终止已核对", "末端与载体互补"]
    for i, s in enumerate(checks):
        x = 246 + i * 270
        d.ellipse([x * S, 724 * S, (x + 20) * S, 744 * S], outline=GREEN, width=2 * S)
        text(d, (x + 10, 734), "✓", 13, GREEN, bold=True, anchor="mm")
        text(d, (x + 30, 724), s, 17, GREEN_DARK)

    text(d, (66, 774),
         "注意：这是一条「克隆用」Insert 的通用蓝图。若目标是表达蛋白，5′ 端还要换成适合宿主的启动子/RBS 方案，并单独验证表达。",
         15, FAINT)

    img = img.resize((W, H), Image.LANCZOS)
    img.save(OUT / "fig-02-design-blueprint.png", "PNG", optimize=True)
    print("wrote fig-02", img.size)


# ------------------------------------------------------------------ fig 04
def fig04():
    H = 860
    img, d = canvas(H)
    text(d, (66, 40), "从序列到证据：一次 Insert 克隆的六个节点", 33, bold=True)
    text(d, (66, 92),
         "每个节点都有产出和判断点；结果不对时，先定位是哪一步没有通过。",
         20, MUTED)

    cards = [
        (66, 150, "设计", "选载体与酶；用软件查 Insert 内部位点，核对 5′/3′ 接头和读框。",
         "构建图 / 引物与酶清单", GREEN),
        (510, 150, "准备片段", "PCR 或合成目标片段；双酶切后胶回收 Insert 与线性载体。",
         "纯化的 Insert + 线性载体", GREEN),
        (954, 150, "连接", "T4 DNA 连接酶；插入:载体摩尔比约 3:1；同时做无插入对照。",
         "连接产物（转化前）", AMBER),
        (66, 480, "转化", "热激或电转进感受态细胞；复苏后涂 Amp/X-gal/IPTG 平板。",
         "可挑选的单菌落", AMBER),
        (510, 480, "初筛", "蓝白斑初筛；挑白斑做菌落 PCR，确认插入大小。",
         "候选克隆", BLUE),
        (954, 480, "验证", "酶切图谱 + 接缝 Sanger 测序；确认方向、读框和无突变。",
         "可用克隆 / 甘油菌", GREEN_DARK),
    ]

    pale = {GREEN: GREEN_PALE, AMBER: AMBER_PALE, BLUE: BLUE_PALE, GREEN_DARK: GREEN_PALE}
    for i, (x, y, title, body, out, col) in enumerate(cards, 1):
        card(d, (x, y, x + 380, y + 250), fill="#ffffff", outline=LINE, radius=14)
        d.rounded_rectangle([x * S, y * S, (x + 7) * S, (y + 250) * S],
                            radius=3 * S, fill=col)
        d.ellipse([(x + 24) * S, (y + 20) * S, (x + 60) * S, (y + 56) * S], fill=col)
        text(d, (x + 42, y + 38), str(i), 18, "#ffffff", bold=True, anchor="mm")
        text(d, (x + 72, y + 21), title, 23, INK, bold=True)
        text(d, (x + 356, y + 16), f"0{i}", 42, pale.get(col, GREEN_PALE),
             bold=True, anchor="ra")
        paragraph(d, (x + 24, y + 78), body, 328, size=16, color=MUTED, leading=7)
        d.line([P(x + 24, y + 184), P(x + 356, y + 184)], fill=LINE, width=2)
        text(d, (x + 24, y + 198), "产出", 14, col, bold=True)
        text(d, (x + 70, y + 197), out, 15, INK)

    # flow arrows row 1
    for x in (446, 890):
        arrow(d, x, 275, x + 58, 275, GREEN_MID, width=4, head=10)
    # connector 3 -> 4 (down, across the gutter, down)
    d.line([P(1144, 400), P(1144, 444), P(256, 444)], fill=GREEN_MID, width=4)
    arrow(d, 256, 444, 256, 478, GREEN_MID, width=4, head=10)
    # row 2 arrows
    for x in (446, 890):
        arrow(d, x, 605, x + 58, 605, GREEN_MID, width=4, head=10)

    # bottom evidence band
    d.rounded_rectangle([66 * S, 762 * S, 1334 * S, 832 * S], radius=10 * S,
                        fill=GREEN_PALE, outline=None)
    text(d, (88, 778), "三道证据，别混为一谈", 17, GREEN_DARK, bold=True)
    text(d, (88, 806), "白斑：只说明 lacZα 可能被破坏    ·    PCR/酶切：说明大小和方向大致对    ·    测序：说明接缝与读框真的对",
         15, INK)
    text(d, (1050, 806), "表达/功能是下一层问题", 15, FAINT)

    img = img.resize((W, H), Image.LANCZOS)
    img.save(OUT / "fig-04-workflow.png", "PNG", optimize=True)
    print("wrote fig-04", img.size)


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
    fig04()
