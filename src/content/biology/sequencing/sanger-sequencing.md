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

### 为什么 ddNTP 会让延伸停止？

DNA 聚合酶在模板链指导下延伸新链。普通 dNTP 具有可供后续延伸的 3′-OH；ddNTP 缺少 3′-OH，一旦掺入，新链便不能继续延伸。

### 怎么从一组片段读出序列？

同一引物提供共同的起点。不同拷贝在不同位置掺入 ddNTP，因此产生一组起点相同、终点不同的片段。现代荧光 Sanger 测序用不同的荧光标记区分四种终止碱基。毛细管电泳按长度分离片段，短片段先到达检测窗口。片段长度对应位置，终止碱基的荧光信号对应字母。

例如，假设引物之后的四个位置依次得到以下信号：

| 比引物多出的碱基数 | 末端碱基 |
| --- | --- |
| 1 | A |
| 2 | C |
| 3 | G |
| 4 | T |

从最短的片段读到最长，得到新合成链的 `5′-ACGT-3′`。这是用于解释读序的假设示例。

### 为什么反向读段要取反向互补？

输出的字母按新合成链的 5′→3′ 方向排列。若测序引物读到的是参考序列的另一条链，就要先取反向互补再比较。例如，反向读段 `5′-AGTC-3′` 转换后是 `5′-GACT-3′`。

## 3. 结果如何呈现？

仪器通常输出色谱图（Chromatogram）和碱基序列。色谱峰的分离度、峰形、背景信号和混峰情况都会影响碱基判读质量。

### 峰图和序列文件有什么区别？

峰图保留四路荧光信号，横轴表示信号被检测到的先后，纵轴表示信号强度。软件根据峰的位置与形状给出碱基判读。常见的 `.ab1` 文件可用来查看曲线与判读结果，FASTA 则只保存序列文本。遇到关键位置或可疑碱基时，应回看峰图。

### 怎样理解混峰和 N？

| 峰图表现 | 判读时要注意什么 |
| --- | --- |
| 主峰分离清楚、背景较低 | 该段序列通常更容易判读。 |
| 某处有重叠峰 | 多种模板和荧光伪影都可能产生重叠信号，单凭一个双峰无法判断原因。 |
| 从某处开始连续混峰 | 若两种模板存在长度差，后续信号可能错位叠加。同聚物附近也可能出现类似表现。 |
| 软件输出 `N` | 该位置尚未被可靠判定，应保留不确定性。 |

读段两端都可能出现低质量区域。报告序列差异时，应确认该位置落在可判读区间，并在有反向读段时核对两者是否一致。有关峰形异常的实例可参见文末技术资料。

## 4. 常见应用

- 质粒插入片段验证
- PCR 产物序列确认
- 小片段突变验证
- 克隆构建结果确认

## 5. 局限与常见误区

- **一条读段只能支持它实际覆盖的区域。** 接缝附近与参考一致，只能说明已覆盖的片段一致。它无法证明未覆盖区域也正确。
- **峰高不等于样本比例。** 荧光信号受到染料和序列环境等因素影响，一张峰图通常不能直接用于精确定量。
- **单次读序更适合明确的局部问题。** 当目标是覆盖长序列、并行读取大量样本或区分复杂混合模板时，需要根据问题选择其他测序方式。

## 6. 相关知识

- [Sanger 峰图怎么看](/knowledge/sequencing/sanger-chromatogram/)：从单峰、叠峰和低质量区判断读段是否可信。
- [四种测序技术怎么选](/knowledge/sequencing/sequencing-platforms/)：按研究问题比较 Sanger、Illumina、Nanopore 和 PacBio HiFi。

- [PCR：聚合酶链式反应](/knowledge/biotechnology/pcr/)
- [限制性内切酶与酶切位点](/knowledge/biotechnology/restriction-enzyme/)

## 7. 参考资料

1. Sanger F, Nicklen S, Coulson AR. DNA sequencing with chain-terminating inhibitors. *PNAS*. 1977;74(12):5463–5467. [原始论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC431765/)
2. Thermo Fisher Scientific. *Troubleshooting Sanger sequencing data*, MAN0014435. [峰图判读与异常信号示例](https://documents.thermofisher.com/TFS-Assets/LSG/manuals/MAN0014435_Trbleshoot_Sanger_seq_data_UB.pdf)
