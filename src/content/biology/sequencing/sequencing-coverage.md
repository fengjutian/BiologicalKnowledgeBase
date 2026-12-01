---
title: "测序深度与覆盖度有什么区别"
description: "用平均深度、逐位深度和阈值覆盖率描述同一批读段。"
category: "DNA 测序"
categorySlug: "sequencing"
tags: ["DNA 测序","测序深度","覆盖度","读段比对"]
date: 2026-12-01
draft: false
---

平均 30× 的数据仍可能漏掉目标区域。判断一项研究能回答什么问题，需要同时看平均了多少次、哪些位置实际被读到了。

## 同一组数据的三个数字

假设目标有 100 bp，前 50 bp 的逐位深度是 60×，后 50 bp 是 0×。平均深度为 30×，至少有一条读段覆盖的比例是 50%，达到 20× 的比例也是 50%。若整个目标均匀达到 30×，平均仍为 30×，后两项则都是 100%。

| 指标 | 算法 |
| --- | --- |
| 逐位深度 | 统计有多少通过筛选的读段覆盖某个位置 |
| 平均深度 | 目标区域内逐位深度之和除以目标长度，包括零深度位置 |
| 阈值覆盖率 | 达到指定深度的位置数除以目标长度 |

## 报告时交代分母和过滤规则

用总产出碱基数除以目标长度可以估算名义深度。计算实际覆盖时，应同时说明目标区域的定义，以及怎样处理未比对读段、重复读段和低质量比对。比较样本时，用相同规则计算，并结合逐区间统计定位低覆盖区域。

## 继续阅读

- [FASTQ 与 Q 值](/knowledge/sequencing/fastq-quality/)
- [四种测序技术怎么选](/knowledge/sequencing/sequencing-platforms/)

## 参考资料

- [Illumina · Sequencing Coverage](https://www.illumina.com/science/technology/next-generation-sequencing/plan-experiments/coverage.html)
