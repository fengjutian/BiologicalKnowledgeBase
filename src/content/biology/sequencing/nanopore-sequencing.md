---
title: "Nanopore 测序原理：从离子电流读出长序列"
description: "理解过孔信号、碱基判读和读长的来源。"
category: "DNA 测序"
categorySlug: "sequencing"
tags: ["DNA 测序","Nanopore","长读段","碱基判读"]
date: 2026-12-01
draft: false
---

纳米孔测序记录分子通过孔时的离子电流变化。孔附近多个碱基共同影响信号，因此一个电流水平通常不能直接查表换成一个字母。

## 从信号到读段

电压驱动离子穿过膜上的孔，马达蛋白控制分子通过孔的速度。仪器采集电流随时间的变化，碱基判读模型从整段信号估计序列。数据在采集过程中即可陆续获得，原始电流信号和判读后的读段是两种不同的输出。

## 长读段解决什么问题

如果单条读段跨过重复区并覆盖两侧可区分的序列，就可能把两个本来难以连接的位置放在同一分子上。实际读长受输入分子完整性和有效读段筛选影响。比较两批数据时，结合读长分布、有效碱基数和目标区覆盖；单条最长读段代表不了整批数据。

## 继续阅读

- [PacBio HiFi 测序原理](/knowledge/sequencing/pacbio-hifi/)
- [四种测序技术怎么选](/knowledge/sequencing/sequencing-platforms/)

## 参考资料

- [Oxford Nanopore · How nanopore sequencing works](https://nanoporetech.com/platform/technology/)
