---
title: "FASTQ 与 Q 值：测序结果里的每一行代表什么"
description: "用一条示例记录解释读段、质量编码和错误概率。"
category: "DNA 测序"
categorySlug: "sequencing"
tags: ["DNA 测序","FASTQ","Q 值","碱基判读"]
date: 2026-12-01
draft: false
---

一条常见的 FASTQ 文本记录占四行。以下使用 Phred+33 编码，序列是虚构示例。

```text
@demo_read
ACGT
+
I?5+
```

第一行是读段标识。第二行是碱基判读。第三行从加号开始，用来分隔序列和质量。第四行逐位给出质量字符，其长度应等于序列长度。将字符的 ASCII 值减去 33，得到对应的质量分数。

## Q 值怎样换算

Q = −10 log₁₀(p)，其中 p 是软件估计的单碱基错误概率。这四个字符分别表示 Q40、Q30、Q20 和 Q10，对应 0.01%、0.1%、1% 和 10% 的估计错误概率。Q30 比 Q20 对应的错误概率低十倍。

单碱基质量和比对质量回答的是两个问题。前者描述字母判读的可信度，后者描述读段放在参考序列某个位置的可信度。评估一批数据时，看质量沿读段位置的变化，以及过滤后剩余的数据量。

## 继续阅读

- [Illumina 测序原理](/knowledge/sequencing/illumina-sequencing/)
- [测序深度与覆盖度](/knowledge/sequencing/sequencing-coverage/)

## 参考资料

- [NCBI SRA · File Format Guide](https://www.ncbi.nlm.nih.gov/sra/docs/submitformats/)
- [Illumina · Sequencing Quality Scores](https://supportassets.illumina.com/science/technology/next-generation-sequencing/plan-experiments/quality-scores.html)
