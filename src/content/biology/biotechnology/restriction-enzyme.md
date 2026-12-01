---
title: "限制性内切酶与酶切位点"
description: "理解限制性内切酶的识别序列、DNA 切割方式，以及它们在分子克隆中的作用。"
category: "生物技术"
categorySlug: "biotechnology"
tags: ["限制性内切酶", "Restriction Enzyme", "酶切位点", "DNA", "分子克隆"]
date: 2026-12-01
author: "BioKnowledge"
featured: true
draft: false
---

## 1. 什么是限制性内切酶？

限制性内切酶（Restriction Endonuclease）是一类能够识别特定 DNA 序列，并在 DNA 分子内部切断磷酸二酯键的酶。它们是分子克隆、重组 DNA 技术和 DNA 分析中的重要工具。

## 2. 什么是酶切位点？

酶切位点（Restriction Site）是限制性内切酶能够识别的特定 DNA 序列。许多常用 II 型限制性内切酶识别长度为 4–8 bp 的特定序列。

例如 EcoRI 识别：

```text
5′-GAATTC-3′
3′-CTTAAG-5′
```

EcoRI 在识别序列内的特定位置切割，形成具有互补突出端的 DNA 末端。

## 3. 常见限制性内切酶

| 酶 | 识别序列 | 常见末端类型 |
|---|---|---|
| EcoRI | GAATTC | 5′ 黏性末端 |
| BamHI | GGATCC | 5′ 黏性末端 |
| HindIII | AAGCTT | 5′ 黏性末端 |
| XhoI | CTCGAG | 5′ 黏性末端 |
| PstI | CTGCAG | 3′ 黏性末端 |
| SmaI | CCCGGG | 平末端 |
| NotI | GCGGCCGC | 5′ 黏性末端 |

具体切割位置、反应条件和星号活性应以酶供应商说明书为准。

## 4. 黏性末端与平末端

**黏性末端（Sticky End）**：切割后产生单链突出端，互补序列之间可以通过碱基配对暂时结合。

**平末端（Blunt End）**：两条 DNA 链在同一位置附近被切断，不产生单链突出端。

## 5. 在分子克隆中的用途

限制性内切酶可用于切割载体 DNA 和目的 DNA。若两者产生兼容末端，DNA 连接酶可催化形成磷酸二酯键，从而构建重组 DNA 分子。

实际设计时还需要检查：
- 目的序列内部是否含有相同识别位点
- 载体多克隆位点与阅读框是否合适
- 两端酶切末端是否兼容
- 连接后是否保留或破坏原识别位点

## 6. 相关概念

- [PCR 与引物设计](/knowledge/biotechnology/pcr/)
- [Sanger 测序](/knowledge/sequencing/sanger-sequencing/)

## 7. 进一步阅读

建议结合限制性内切酶供应商的产品说明、REBASE 数据库及分子克隆教材核对具体酶的识别序列和切割特性。
