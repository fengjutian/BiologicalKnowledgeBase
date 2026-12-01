---
title: "PacBio HiFi 测序原理：同一分子如何读成共识"
description: "理解单分子实时测序、环形共识和长读段准确度。"
category: "DNA 测序"
categorySlug: "sequencing"
tags: ["DNA 测序","PacBio","长读段","环形共识"]
date: 2026-12-01
draft: false
---

HiFi 读段来自同一个 DNA 分子的多次观测。两端带发夹接头的模板形成可循环读取的结构，聚合酶延伸时，仪器记录带荧光标记的碱基掺入事件。

## 多次读取如何合成一条读段

连续记录可以按接头位置拆成多段观测。环形共识测序（CCS）将同一插入片段的多次观测统一方向，合成一条共识序列。多次观测提供了纠正部分单次判读错误的证据。质量取决于观测次数、信号和算法。读取时间有限时，更长的插入片段通常意味着更少的完整通过次数。

## 单分子共识和测序深度

同一分子读了多次，得到的是对这一分子的更可靠估计。评估参考序列上的覆盖深度时，使用独立读段在该位置的支持。两种重复观测分别回答单条读段有多可靠、目标位置获得了多少分子证据。

## 继续阅读

- [Nanopore 测序原理](/knowledge/sequencing/nanopore-sequencing/)
- [测序深度与覆盖度](/knowledge/sequencing/sequencing-coverage/)

## 参考资料

- [PacBio · How HiFi sequencing works](https://www.pacb.com/technology/hifi-sequencing/how-it-works/)
