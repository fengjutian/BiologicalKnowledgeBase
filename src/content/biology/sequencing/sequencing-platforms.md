---
title: "Sanger、Illumina、Nanopore 和 PacBio 怎么选"
description: "从待回答的问题、可用读段和数据交付需求出发比较四类技术。"
category: "DNA 测序"
categorySlug: "sequencing"
tags: ["DNA 测序","Sanger","Illumina","Nanopore","PacBio","测序深度"]
date: 2026-12-01
draft: false
---

先写下希望从测序结果中看到的证据，再决定平台。验证一段已知序列、在大量样本里读取短片段，以及确认两个相距很远的位点是否在同一分子上，需要的读段结构不同。

| 研究问题 | 可以优先评估 | 需要确认 |
| --- | --- | --- |
| 少量、较短的已知目标 | Sanger | 关键位置是否落在有效峰图区，是否需要另一方向独立支持 |
| 大量短片段需要并行读出 | Illumina | 单端或双端是否够用，目标覆盖是否均匀 |
| 需要跨越长区间或希望边采集边查看数据 | Nanopore | 能跨过目标的有效读段比例，以及判读数据的质量 |
| 需要高准确度长读段做组装或区分单倍型 | PacBio HiFi | 足够长的共识读段数量，以及相关区域的实际覆盖 |

## 一个选型例子

如果只检查已知短片段上的一个位置，可以评估是否有足够清晰的 Sanger 峰图。如果目标是判断某段重复序列两侧的标记是否来自同一个分子，应核对有没有读段能同时覆盖两侧，并用实际比对结果确认。比较交付方案时，核对可用读段长度、有效产出、输出文件、分析流程和周转时间。

## 继续阅读

- [Sanger 测序原理](/knowledge/sequencing/sanger-sequencing/)
- [Illumina 测序原理](/knowledge/sequencing/illumina-sequencing/)
- [Nanopore 测序原理](/knowledge/sequencing/nanopore-sequencing/)
- [PacBio HiFi 测序原理](/knowledge/sequencing/pacbio-hifi/)
- [测序深度与覆盖度](/knowledge/sequencing/sequencing-coverage/)

## 参考资料

- [Thermo Fisher · Sanger 峰图排查指南](https://www.thermofisher.com/us/en/home/technical-resources/technical-reference-library/capillary-electrophoresis-applications-support-center/sanger-sequencing-support/sanger-sequencing-support-troubleshooting.html)
- [Illumina · Sequencing by Synthesis](https://www.illumina.com/science/technology/next-generation-sequencing/sequencing-technology.html)
- [Oxford Nanopore · How nanopore sequencing works](https://nanoporetech.com/platform/technology/)
- [PacBio · How HiFi sequencing works](https://www.pacb.com/technology/hifi-sequencing/how-it-works/)
