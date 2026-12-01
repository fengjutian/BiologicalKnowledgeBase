---
title: "Sanger 峰图怎么看：单峰、叠峰和低质量区"
description: "把仪器的碱基判读和峰图对照起来，判断哪些位置值得信任。"
category: "DNA 测序"
categorySlug: "sequencing"
tags: ["Sanger","DNA 测序","峰图","碱基判读"]
date: 2026-12-01
draft: false
---

Sanger 结果里的字母来自软件判读。峰图则保留了判读所依据的荧光信号。遇到关键位置时，先看该位置附近的峰形和峰间距，再读软件给出的字母。

## 三种示意峰形

以下是定性示意，各行代表一条荧光通道，同一列代表同一个判读位置附近。

```text
            清晰单峰      同位叠峰      低信噪比
A 通道         /\           /\         ~~~
C 通道         __           /\         ~~~
```

| 现象 | 怎么判断 |
| --- | --- |
| 单通道有明显峰，邻峰分开 | 该位置通常容易判读。仍要结合局部质量和上下文。 |
| 两条通道在同一位置有峰 | 可能是混合信号，也可能是光谱串扰。对照原始信号和邻近位置。 |
| 基线起伏与峰高接近，或邻峰难以分开 | 局部判读可信度下降，记录为不确定。 |

## 判断范围比判断峰高更重要

孤立的次峰与从某处开始持续出现的叠峰，需要分别看待。持续叠峰可能与相互错位的序列信号有关，单张峰图不足以确定原因。若另一方向有读段，先把两条序列统一方向，再比较重叠区。报告结果时注明有效读段范围，以及关键位置是否有独立读段支持。

## 继续阅读

- [Sanger 测序原理](/knowledge/sequencing/sanger-sequencing/)
- [FASTQ 与 Q 值](/knowledge/sequencing/fastq-quality/)

## 参考资料

- [Thermo Fisher · Sanger 峰图排查指南](https://www.thermofisher.com/us/en/home/technical-resources/technical-reference-library/capillary-electrophoresis-applications-support-center/sanger-sequencing-support/sanger-sequencing-support-troubleshooting.html)
