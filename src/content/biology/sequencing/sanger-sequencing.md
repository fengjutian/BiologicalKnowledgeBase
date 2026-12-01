---
title: "Sanger 测序原理"
description: "从双脱氧链终止法理解 Sanger DNA 测序的核心原理与数据结果。"
category: "DNA 测序"
categorySlug: "sequencing"
tags: ["Sanger", "DNA 测序", "ddNTP", "毛细管电泳"]
date: 2026-11-29
author: "BioKnowledge"
featured: true
draft: false
---

## 1. 什么是 Sanger 测序？

Sanger 测序（Sanger Sequencing）是一种经典的 DNA 测序方法，核心思想是利用双脱氧核苷三磷酸（ddNTP）导致 DNA 链延伸终止，并根据不同长度片段推断碱基顺序。

## 2. 核心原理

DNA 聚合酶在模板链指导下延伸新链。普通 dNTP 具有可供后续延伸的 3′-OH；ddNTP 缺少 3′-OH，一旦掺入，新链便不能继续延伸。

现代荧光 Sanger 测序通常使用带有不同荧光标记的终止核苷酸，并通过毛细管电泳分离不同长度的片段，再检测荧光信号。

## 3. 结果如何呈现？

仪器通常输出色谱图（Chromatogram）和碱基序列。色谱峰的分离度、峰形、背景信号和混峰情况都会影响碱基判读质量。

## 4. 常见应用

- 质粒插入片段验证
- PCR 产物序列确认
- 小片段突变验证
- 克隆构建结果确认

## 5. 相关知识

- [PCR：聚合酶链式反应](/knowledge/biotechnology/pcr/)
