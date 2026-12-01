---
title: "Illumina 测序原理：如何把荧光信号变成短读段"
description: "理解边合成边测序、单端与双端读段。"
category: "DNA 测序"
categorySlug: "sequencing"
tags: ["DNA 测序","Illumina","短读段","碱基判读"]
date: 2026-12-01
draft: false
---

Illumina 边合成边测序（SBS）把一次碱基延伸变成一次可成像的事件。流动槽上的许多模板簇同时被读取，每个簇在多个循环里产生一串信号。

## 一个循环怎样读出一个位置

带可逆终止基团的核苷酸被掺入新链后，延伸暂时停止。仪器成像，软件根据荧光信号判读碱基。去除标记和阻断基团后，进入下一轮。随着循环推进，簇内分子可能逐渐失去同步，后段质量应以实际质量分布为准。

## 双端读段读到了哪里

单端只从片段的一端读取。双端从同一片段的两端分别读取，产出配对的 R1 和 R2。以 2 × 150 bp 为例，两端各读 150 个碱基。若片段长 400 bp，中间仍有约 100 bp 没有直接读取。若片段长 250 bp，两端在统一方向后约重叠 50 bp。配对关系可以辅助比对，但无法保证跨越所有重复区。

## 继续阅读

- [FASTQ 与 Q 值](/knowledge/sequencing/fastq-quality/)
- [测序深度与覆盖度](/knowledge/sequencing/sequencing-coverage/)

## 参考资料

- [Illumina · Sequencing by Synthesis](https://www.illumina.com/science/technology/next-generation-sequencing/sequencing-technology.html)
- [Illumina · Sequencing Quality Scores](https://supportassets.illumina.com/science/technology/next-generation-sequencing/plan-experiments/quality-scores.html)
