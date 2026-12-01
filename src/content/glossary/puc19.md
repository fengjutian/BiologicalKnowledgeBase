---
term: pUC19
en: pUC19 plasmid
abbr: ""
aliases: ["pUC 19", "pUC19 质粒", "pUC19 vector"]
description: "2,686 bp 的高拷贝克隆质粒：AmpR 筛选、pMB1 起点、lacZα 里的 57 bp MCS，靠蓝白斑认插入。"
category: "生物技术"
categorySlug: "biotechnology"
tags: ["质粒", "克隆载体", "pUC19", "AmpR", "蓝白斑筛选"]
relatedTerms: []
relatedArticles:
  - biotechnology/vector
  - biotechnology/mcs
  - biotechnology/insert
sources:
  - label: "NCBI Nucleotide：pUC19 cloning vector, M77789.1"
    url: "https://www.ncbi.nlm.nih.gov/nuccore/M77789.1"
  - label: "Addgene plasmid #50005"
    url: "https://www.addgene.org/50005/"
  - label: "Yanisch-Perron C, Vieira J, Messing J. Gene 33(1):103–119 (1985)"
    url: "https://doi.org/10.1016/0378-1119(85)90120-9"
date: 2026-12-01
draft: false
---

**pUC19 是一个克隆载体**：把一段外源 DNA 装进去、在大肠杆菌里复制、并且让转化成功的细胞被认出来。它 1985 年由 Messing 实验室发表，元件简单、序列公开，常被当作“一个载体应该有什么”的样本；它不做高产蛋白表达。

## 关键属性

| 属性 | 值 |
|---|---|
| 长度 | 2,686 bp（NCBI M77789.1） |
| 类型 | 克隆载体，非表达载体 |
| 复制起点 | pMB1/ColE1 型，`rop` 缺失，高拷贝 |
| 选择标记 | `bla`（AmpR），氨苄青霉素抗性 |
| 筛选标记 | `lacZα`，与宿主 `lacZΔM15` 互补 |
| 克隆位点 | MCS，57 bp，嵌在 `lacZα` 内部 |
| MCS 位点 | EcoRI、SstI(SacI)、KpnI、SmaI/XmaI、BamHI、XbaI、SalI/AccI/HincII、PstI、SphI、HindIII |
| 测序引物 | M13-F20、M13R |
| 发表 | Yanisch-Perron, Vieira & Messing, *Gene* 33:103–119 (1985) |

## 三个元件各管一件事

**`ori` 管复制。** 拷贝数高，所以 1 mL 菌液就能提出可观的质粒；代价是质粒之间竞争复制资源，长片段或毒性插入容易丢失。

**`bla` 管筛选。** 只有带质粒的细胞能在氨苄青霉素平板上生长。但 β-内酰胺酶会把平板局部的抗生素降解掉，培养久了会出现 satellite colonies（卫星菌落）——它们不是新的重组克隆。

**`lacZα` 管辨认插入。** 它是 β-半乳糖苷酶的 α 片段，与 DH5α、JM109 这类 `lacZΔM15` 宿主互补，产生有活性的酶，把 X-gal 切成蓝色产物。MCS 就在 `lacZα` 里面，插入片段破坏读框，α-互补消失，菌落变白。

## 蓝白斑只回答“位点被占了”

白斑说明 MCS 很可能被插入破坏，不说明插入的是什么、方向对不对、读框对不对。**白斑是候选，不是结论**，后面还得靠菌落 PCR 和测序。

## “pUC19”是名字，不是序列

同一管别人留下的 pUC19，可能多了突变、少了位点、MCS 被改过。pUC18 与 pUC19 只差 MCS 方向，插入后的读框和酶切图谱就可能完全不同。用之前核对三样东西：版本/目录号（Addgene #50005）、全长序列（M77789.1）、以及目标酶在这版序列上切几刀。

坐标也要注意：图谱上 MCS 常标成 396–452，按 M77789.1 从第 1 位起算则是 233–290。两个数字是同一段序列，只是零点不同。
