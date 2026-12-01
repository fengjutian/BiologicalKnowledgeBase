# -*- coding: utf-8 -*-
"""Generate conceptual figures for the Vector article.

Run: python scripts/figures_vector.py
Output: public/images/vector/fig-02/03/05-*.png (1400 px wide, 2x supersampled)
"""
from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent / "public" / "images" / "vector"
OUT.mkdir(parents=True, exist_ok=True)

W = 1400
S = 2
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
BLUE_MID = "#b7cfe0"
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


def paragraph(d, xy, s, maxw, size=19, color=MUTED, bold=False, leading=8):
    x, y = xy
    lines = wrap(d, s, maxw, size, bold)
    for i, line in enumerate(lines):
        text(d, (x, y + i * (size + leading)), line, size, color, bold)
    return y + len(lines) * (size + leading)


def card(d, box, fill="#ffffff", outline=LINE, width=2, radius=16):
    x1, y1, x2, y2 = box
    d.rounded_rectangle([x1 * S, y1 * S, x2 * S, y2 * S], radius=radius * S,
                        fill=fill, outline=outline, width=width * S)


def pill(d, xy, s, size=16, fg=GREEN, bg=GREEN_PALE, bold=True, padx=12, pady=6):
    x, y = xy
    w = tw(d, s, size, bold) + padx * 2
    h = size + pady * 2
    d.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S], radius=h * S / 2,
                        fill=bg, outline=None)
    text(d, (x + padx, y + pady - 1), s, size, fg, bold=bold)
    return w, h


def arrow(d, x1, y1, x2, y2, color=MUTED, width=4, head=11):
    ang = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - math.cos(ang) * head * 0.85, y2 - math.sin(ang) * head * 0.85
    d.line([P(x1, y1), P(bx, by)], fill=color, width=width * S)
    left = (x2 - math.cos(ang - 0.48) * head, y2 - math.sin(ang - 0.48) * head)
    right = (x2 - math.cos(ang + 0.48) * head, y2 - math.sin(ang + 0.48) * head)
    d.polygon([P(x2, y2), P(*left), P(*right)], fill=color)


def ring(d, cx, cy, r, color=GREEN, width=10, start=0, end=360):
    d.arc([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S],
          start, end, fill=color, width=width * S)


def mini_ring(d, cx, cy, r, cuts=0, color=GREEN, cut_color=RED, width=10):
    """Circular plasmid with 0, 1, 2 or 4 visible cut gaps."""
    if cuts == 0:
        ring(d, cx, cy, r, color, width)
        return
    gaps = {1: [270], 2: [0, 180], 4: [0, 90, 180, 270]}.get(cuts, [0, 90, 180, 270])
    gap_deg = 18 if cuts == 1 else 12
    # draw segments between gaps
    for i, g in enumerate(gaps):
        nxt = gaps[(i + 1) % len(gaps)]
        s = g + gap_deg / 2
        e = nxt - gap_deg / 2
        if e < s:
            e += 360
        d.arc([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S],
              s, e, fill=color, width=width * S)
    for g in gaps:
        a = math.radians(g)
        x1 = cx + (r - width) * math.cos(a)
        y1 = cy + (r - width) * math.sin(a)
        x2 = cx + (r + width) * math.cos(a)
        y2 = cy + (r + width) * math.sin(a)
        d.line([P(x1, y1), P(x2, y2)], fill=cut_color, width=3 * S)


# ------------------------------------------------------------------ fig 02
def fig02():
    H = 780
    img, d = canvas(H)
    text(d, (66, 42), "载体不是空圆圈，它要同时兑现三件事", 34, bold=True)
    text(d, (66, 94),
         "复制、筛选、插入，缺一件就会卡在某个环节；表达是第四件可选项。",
         21, MUTED)

    cards = [
        (58, "01", "复制", "Origin of replication", "让质粒在宿主里复制，并随细胞分裂传给下一代。", "没有 ori：质粒丢失，抗生素也选不回来。", GREEN, GREEN_PALE, GREEN_MID),
        (488, "02", "筛选", "Selectable marker", "只让带载体的细胞长成菌落，把转化子从背景里捞出来。", "没有标记：分不清谁带了质粒。", AMBER, AMBER_PALE, AMBER_MID),
        (918, "03", "插入", "Multiple cloning site", "提供唯一、可切的落点，让 Insert 有地方进去。", "没有 MCS：只能随机插入，或切在功能区。", BLUE, BLUE_PALE, BLUE_MID),
    ]
    for x, num, title, en, body, fail, accent, pale, mid in cards:
        card(d, (x, 168, x + 400, 598), fill=pale, outline=mid)
        d.ellipse([(x + 26) * S, 192 * S, (x + 74) * S, 240 * S], fill=accent)
        text(d, (x + 50, 216), num, 18, "#ffffff", bold=True, anchor="mm")
        text(d, (x + 92, 192), title, 28, accent, bold=True)
        text(d, (x + 92, 232), en, 16, MUTED)
        paragraph(d, (x + 32, 286), body, 336, 19, INK, leading=8)
        cx, cy = x + 200, 451
        mini_ring(d, cx, cy, 52, 0, accent, width=11)
        if title == "复制":
            text(d, (cx, cy), "ori", 17, accent, bold=True, mono=True, anchor="mm")
        elif title == "筛选":
            text(d, (cx, cy), "AmpR", 16, accent, bold=True, mono=True, anchor="mm")
        else:
            ring(d, cx, cy, 52, accent, 11)
            d.rounded_rectangle([(cx - 30) * S, (cy - 62) * S, (cx + 30) * S, (cy - 44) * S],
                                radius=4 * S, fill="#ffffff")
            text(d, (cx, cy - 53), "MCS", 13, accent, bold=True, mono=True, anchor="mm")
            d.line([P(cx, cy - 44), P(cx, cy - 35)], fill=accent, width=2 * S)
        d.line([P(x + 32, 526), P(x + 368, 526)], fill=mid, width=1 * S)
        paragraph(d, (x + 32, 543), fail, 336, 16, RED, leading=5)

    card(d, (58, 628, 1318, 724), fill="#f4f7f4", outline=LINE, radius=14)
    text(d, (86, 646), "第四件事是可选的：表达", 21, bold=True)
    text(d, (86, 684),
         "启动子 · RBS/Kozak · 终止子。克隆载体 ≠ 表达载体：pUC19 能承载和筛选，但它不是为高产表达设计的。",
         17, MUTED)
    text(d, (86, 748),
         "判断一个载体能不能用，不看名字，看它在这三件事上有没有可用的序列。",
         17, GREEN_DARK, bold=True)
    img.save(OUT / "fig-01-three-promises.png", optimize=True)


# ------------------------------------------------------------------ fig 03
def fig03():
    H = 800
    img, d = canvas(H)
    text(d, (66, 42), "选载体，从名字走到可用序列", 34, bold=True)
    text(d, (66, 94),
         "名字只负责指路；版本、序列和注释才决定这把酶能不能切。",
         21, MUTED)

    steps = [
        (58, "1", "名称", "pUC19", ["实验室口头名、供应商目录名、", "论文里的简称，都只是别名。"]),
        (383, "2", "版本", "#50005\nM77789.1", ["同一名字可能对应不同库存、", "突变或实验室改造。"]),
        (708, "3", "序列与注释", "2,686 bp", ["AmpR · lacZα · MCS 57 bp；", "坐标要和序列版本绑定。"]),
        (1033, "4", "酶切扫描", "0 / 1 / ≥2", ["数切口、看位置、配末端；", "把候选送进约束检查。"]),
    ]
    for i, (x, num, title, example, lines) in enumerate(steps):
        accent = [GREEN, AMBER, BLUE, PURPLE][i]
        pale = [GREEN_PALE, AMBER_PALE, BLUE_PALE, PURPLE_PALE][i]
        mid = [GREEN_MID, AMBER_MID, BLUE_MID, "#cfc6e2"][i]
        card(d, (x, 168, x + 295, 530), fill="#ffffff", outline=mid)
        d.rounded_rectangle([x * S, 168 * S, (x + 8) * S, 530 * S], radius=4 * S, fill=accent)
        text(d, (x + 26, 188), num, 16, accent, bold=True, mono=True)
        text(d, (x + 26, 214), title, 24, bold=True)
        text(d, (x + 26, 270), example, 25, accent, bold=True, mono=True, spacing=2)
        paragraph(d, (x + 26, 360), "".join(lines), 248, 17, MUTED, leading=7)
        if i < 3:
            arrow(d, x + 300, 349, x + 322, 349, FAINT, width=3, head=8)

    card(d, (58, 566, 1318, 740), fill="#f7f9f7", outline=LINE, radius=14)
    text(d, (86, 586), "同一段 57 bp MCS，两套坐标", 21, bold=True)
    card(d, (86, 624, 558, 704), fill="#ffffff", outline=AMBER_MID, radius=10)
    text(d, (106, 640), "图谱标注", 15, MUTED, bold=True)
    text(d, (106, 664), "396–452", 26, AMBER, bold=True, mono=True)
    card(d, (818, 624, 1290, 704), fill="#ffffff", outline=GREEN_MID, radius=10)
    text(d, (838, 640), "M77789.1 从第 1 位起算", 15, MUTED, bold=True)
    text(d, (838, 664), "233–290", 26, GREEN, bold=True, mono=True)
    text(d, (600, 648), "编号起点不同", 16, MUTED, bold=True, anchor="mm")
    arrow(d, 600, 678, 790, 678, FAINT, width=2, head=7)
    arrow(d, 790, 668, 600, 668, FAINT, width=2, head=7)
    text(d, (86, 718),
         "所以坐标必须和版本一起引用；只写“MCS 在 400 附近”，别人无法复核。",
         17, GREEN_DARK, bold=True)
    img.save(OUT / "fig-03-name-to-sequence.png", optimize=True)


# ------------------------------------------------------------------ fig 05
def gate_card(d, x, y, title, detail, verdict, accent, pale, mid, icon):
    card(d, (x, y, x + 400, y + 124), fill=pale, outline=mid, radius=12)
    cx, cy = x + 58, y + 62
    if icon == "ring0":
        mini_ring(d, cx, cy, 31, 0, accent, width=8)
    elif icon == "ring1":
        mini_ring(d, cx, cy, 31, 1, accent, width=8)
    elif icon == "ring2":
        mini_ring(d, cx, cy, 31, 2, accent, width=8)
    elif icon == "mcs":
        ring(d, cx, cy, 31, muted_color(accent), 8)
        d.arc([(cx - 31) * S, (cy - 31) * S, (cx + 31) * S, (cy + 31) * S],
              292, 338, fill=accent, width=11 * S)
    elif icon == "feature":
        ring(d, cx, cy, 31, muted_color(accent), 8)
        d.arc([(cx - 31) * S, (cy - 31) * S, (cx + 31) * S, (cy + 31) * S],
              20, 84, fill=accent, width=11 * S)
        d.arc([(cx - 31) * S, (cy - 31) * S, (cx + 31) * S, (cy + 31) * S],
              160, 212, fill=accent, width=11 * S)
    elif icon == "insert":
        ring(d, cx, cy, 31, muted_color(accent), 8)
        d.arc([(cx - 31) * S, (cy - 31) * S, (cx + 31) * S, (cy + 31) * S],
              292, 338, fill=GREEN, width=11 * S)
        d.line([P(cx + 18, cy - 27), P(cx + 26, cy - 16)], fill=RED, width=3 * S)
    else:
        d.ellipse([(cx - 26) * S, (cy - 26) * S, (cx + 26) * S, (cy + 26) * S],
                  fill="#ffffff", outline=accent, width=2 * S)
        text(d, (cx, cy), icon, 28, accent, bold=True, anchor="mm")

    text(d, (x + 104, y + 18), title, 20, accent, bold=True)
    text(d, (x + 104, y + 50), detail, 16, MUTED)
    text(d, (x + 104, y + 82), verdict, 16, RED if "不能" in verdict or "淘汰" in verdict or "切碎" in verdict or "破坏" in verdict or "连不上" in verdict else GREEN_DARK, bold=True)


def muted_color(hex_color):
    return {"#287b55": "#b9d6c4", "#a9741f": "#e5c98f", "#2f6f9f": "#b7cfe0", "#6b5b95": "#cfc6e2"}.get(hex_color, LINE)


def fig05():
    H = 890
    img, d = canvas(H)
    text(d, (66, 42), "一个酶能不能用，先过三道门", 34, bold=True)
    text(d, (66, 94),
         "数切口 → 看位置 → 配末端；任何一关不过，后面的评分都没有意义。",
         21, MUTED)

    gate_card(d, 58, 224, "0 刀", "环状质粒保持完整", "不能线性化 → 换酶", RED, RED_PALE, RED_MID, "0")
    gate_card(d, 58, 364, "1 刀", "打开一个缺口，得到线性载体", "进入下一关", GREEN, GREEN_PALE, GREEN_MID, "ring1")
    gate_card(d, 58, 504, "≥ 2 刀", "载体被切成两段以上", "片段化 → 通常淘汰", RED, RED_PALE, RED_MID, "ring2")

    gate_card(d, 488, 224, "在 MCS", "落在多克隆位点内", "优先候选", GREEN, GREEN_PALE, GREEN_MID, "mcs")
    gate_card(d, 488, 364, "在功能元件", "ori、marker、promoter", "可能破坏复制或筛选", RED, RED_PALE, RED_MID, "feature")
    gate_card(d, 488, 504, "在 Insert 内部", "目标片段被切成两段", "切碎 Insert → 换酶", RED, RED_PALE, RED_MID, "insert")

    gate_card(d, 918, 224, "两端不同", "EcoRI / HindIII", "方向被锁死", GREEN, GREEN_PALE, GREEN_MID, "≠")
    gate_card(d, 918, 364, "两端相同", "同一酶，或同尾酶", "双向 + 载体自连", AMBER, AMBER_PALE, AMBER_MID, "=")
    gate_card(d, 918, 504, "不互补", "不同突出端 / 未补平", "连不上或效率极低", RED, RED_PALE, RED_MID, "×")

    labels = [
        (58, "第一关 · 数切口", GREEN),
        (488, "第二关 · 看位置", AMBER),
        (918, "第三关 · 配末端", BLUE),
    ]
    for x, label, color in labels:
        pill(d, (x, 166), label, 16, color, {GREEN: GREEN_PALE, AMBER: AMBER_PALE, BLUE: BLUE_PALE}[color])

    card(d, (58, 664, 1318, 826), fill="#f4f7f4", outline=LINE, radius=14)
    text(d, (86, 684), "三关都过，才进入候选", 22, bold=True)
    text(d, (86, 724),
         "再用缓冲液兼容性、反应温度、甲基化敏感性和星号活性做排除法。",
         17, MUTED)
    text(d, (86, 758),
         "硬约束在前，评分在后；一把酶在载体里切了两刀，再高的“推荐分”也不该出现在结果里。",
         17, GREEN_DARK, bold=True)
    text(d, (86, 854),
         "注：第二关要同时查载体的功能元件和 Insert 内部，不能只看载体。",
         15, FAINT)
    img.save(OUT / "fig-05-cut-gates.png", optimize=True)


if __name__ == "__main__":
    fig02()
    fig03()
    fig05()
    print("written:", OUT)
