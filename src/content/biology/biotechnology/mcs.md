---
title: "MCS（Multiple Cloning Site）：57 bp 里的十个落点，和它替你做的选择"
description: "多克隆位点不是“位点越多越好”。把 pUC19 的 57 bp 摊开，看唯一性、间距、末端与读框如何被压缩进一段序列，以及这段序列替你锁死了哪些选择。"
category: "生物技术"
categorySlug: "biotechnology"
tags: ["MCS", "多克隆位点", "Polylinker", "pUC19", "限制性内切酶", "分子克隆"]
date: "2026-12-01T13:59:35+08:00"
author: "BioKnowledge"
featured: false
draft: false
---

“把片段插到 MCS 里就行。”

这句话把一段 57 bp 的序列说成了一个空位。但 MCS 不是空位。空位不需要设计，MCS 需要：用哪几把酶、切口落在哪、切完留下什么末端、插进去之后怎么被认出来，全是提前算好的。你拿到的不是一个洞，是一份别人写好的接口清单。

> 多克隆位点（multiple cloning site，MCS），也叫多接头（polylinker），是一段人工设计的短 DNA，里面密集排列着若干个在载体上唯一的限制性酶切位点，用来接收外源片段。

定义里最容易被跳过的词是“唯一”。位点多，只是它看起来的样子；位点在整条载体上各自只出现一次，才是它能当接口的原因。

<figure class="article-figure">
  <img src="/images/mcs/fig-01-concept.png" alt="概念图：MCS 提供三件已经算好的事——全环唯一的一刀、三类末端、嵌在 lacZα 内的筛选方式" />
  <figcaption><strong>图 1 · 概念</strong> MCS 真正提供的是三件“已经算好”的事：切口数、末端类型、筛选方式。三者都写在序列里，所以换一条同名的载体，位点表也得重新核对。</figcaption>
</figure>

## 1. 位点多不是定义，唯一才是

在数据库里打开一个质粒，几乎每条注释里都有 MCS。但注释不会告诉你，这十个位点是在 2,686 bp 里各自只出现一次，还是有一个藏在抗性基因里。前者能当接口，后者只能当陷阱。

唯一性至少要分三层看：

| 层次 | 问题 | 不成立时 |
|---|---|---|
| 在 MCS 内 | 这段序列里有没有两个相同的位点 | 同一个小区段内互相切割，MCS 失效 |
| 在载体上 | 全环是不是只有这一个切口 | 单酶切线性化变成切两刀，片段化 |
| 在最终构建里 | Insert 内部有没有同一个位点 | 目的片段被切成两段 |

三层都成立，这个位点才算“可用”。而这三层不是设计 MCS 时一次能看全的：第三层要等到 Insert 定了才知道。

这也解释了一个反直觉的数字。对一段 2.7 kb 的环状质粒，假设四条碱基等频、序列随机，一个 6 bp 识别序列平均只出现 0.66 次：

| 位点数 | 概率 |
|---|---|
| 0 个 | 约 52% |
| 恰好 1 个 | 约 34% |
| 2 个及以上 | 约 14% |

也就是说，随便挑一把 6 碱基酶，约有一半的概率这条质粒根本没有它的位点，只有三分之一的概率恰好一刀。所以 MCS 不是“多放几个位点”，而是从几百把酶里挑出十个，让它们在这条特定序列上都恰好只切一刀。

反方向的账同样重要。一段 1 kb 的随机插入片段，平均带 2.4 个来自这十把酶的位点，完全不含这些位点的概率只有约 9%。MCS 给了你十个选择，也就给了你十次撞车的机会。

<figure class="article-figure">
  <img src="/images/mcs/fig-02-mcs-anatomy.png" alt="pUC19 的 57 bp 多克隆位点：十个六碱基位点首尾相接排在 233 到 289 位，BamHI 与 SmaI 共享一个碱基，SmaI 与 KpnI 共享两个碱基" />
  <figcaption><strong>图 2</strong> 把 pUC19 的 MCS 按碱基摊开。十个位点首尾相接，几乎没有间隔；BamHI 与 SmaI 共享第 268 位，SmaI 与 KpnI 共享第 272–273 位。颜色表示切完留下的末端类型。坐标以 M77789.1 第 1 位起算。</figcaption>
</figure>

## 2. 把 57 bp 摊开

[pUC19](/glossary/puc19/) 是讨论 MCS 最合适的样本：它足够小，注释齐全，参考序列公开（[M77789.1](https://www.ncbi.nlm.nih.gov/nuccore/M77789.1)，Addgene [#50005](https://www.addgene.org/50005/)），而且它的 MCS 只有 57 bp。

| 酶 | 识别序列 | 切口 | 末端 | M77789.1 坐标 |
|---|---|---|---|---|
| HindIII | `AAGCTT` | `A^AGCTT` | 5′ 突出 | 233–238 |
| SphI | `GCATGC` | `GCATG^C` | 3′ 突出 | 239–244 |
| PstI | `CTGCAG` | `CTGCA^G` | 3′ 突出 | 245–250 |
| SalI | `GTCGAC` | `G^TCGAC` | 5′ 突出 | 251–256 |
| XbaI | `TCTAGA` | `T^CTAGA` | 5′ 突出 | 257–262 |
| BamHI | `GGATCC` | `G^GATCC` | 5′ 突出 | 263–268 |
| SmaI | `CCCGGG` | `CCC^GGG` | 平末端 | 268–273 |
| KpnI | `GGTACC` | `GGTAC^C` | 3′ 突出 | 272–277 |
| SacI | `GAGCTC` | `GAGCT^C` | 3′ 突出 | 278–283 |
| EcoRI | `GAATTC` | `G^AATTC` | 5′ 突出 | 284–289 |

十个位点，每个在 2,686 bp 里都只出现一次。这段序列的信息量不止于此：

**第一，它几乎是零间隔的。** 六碱基位点首尾相接，10 条识别序列共 60 bp，被压进 57 bp。省下来的三个碱基来自两处重叠：BamHI 的末位 C 同时是 SmaI 的首位 C，SmaI 的后两位 GG 同时是 KpnI 的前两位。这不是排版失误，而是 1980 年代的设计取舍——省序列、省合成成本，代价是位点之间彼此耦合。

**第二，共享碱基意味着不能当成两个独立落点用。** 你可以在 BamHI 和 SmaI 之间二选一，但不能“先用 BamHI 切、再用 SmaI 切”来得到两个相距很远的切口：两刀之间只隔几个碱基，产物在凝胶上看不见，第二次切割的位点还紧贴在新末端上，效率也会打折。

**第三，三类末端是齐的。** 5 个 5′ 突出、4 个 3′ 突出、1 个平末端。这不是巧合：末端类型决定了能不能定向、要不要去磷酸化、能不能接平末端片段。后面选酶时，先看末端，再看酶名。

**第四，同裂酶让“位点”和“切口”分家。** SstI 与 SacI 识别同一序列、切口也相同；XmaI 与 SmaI 识别同一段 `CCCGGG`，但 SmaI 切在中间留下平末端，XmaI 切在第一位之后留下 5′ 突出 `CCGG`。同一个“位点”，能给出两种完全不同的末端。

<figure class="article-figure">
  <img src="/images/mcs/fig-03-cut-and-ends.png" alt="同一段 CCCGGG：SmaI 从中间切开得到平末端，XmaI 错位切开留下四个碱基的 5′ 突出；右侧列出 pUC19 MCS 中五、四、一个末端类型" />
  <figcaption><strong>图 3</strong> 位点相同，末端可以不同。SmaI 与 XmaI 识别同一段序列，但切口错开四个碱基；pUC19 的 MCS 恰好覆盖 5′ 突出、3′ 突出和平末端三类，这也是它能搭配出多种克隆方案的原因。</figcaption>
</figure>

还有一个容易忽略的细节：MCS 里没有的位点，不等于载体里没有。pUC19 全长里 `NdeI` 只有一个位点，在第 497 位，不在 MCS 内。想用它做克隆，等于先要把载体改造一遍。

## 3. MCS 放在哪，决定了插入之后怎么筛

pUC19 的 MCS 不是随便插在骨架上的。它位于 `lacZα` 的 N 端编码区：`lacZα` 的起始密码子在第 216–218 位，MCS 从第 233 位开始，中间只隔 14 个碱基。这个位置是设计出来的，因为它把“插入”直接变成了一个可见的表型。

<figure class="article-figure">
  <img src="/images/mcs/fig-04-lacz-screen.png" alt="空载体的 lacZα 完整，α-互补成立，菌落呈蓝色；MCS 被插入片段打断后 α-互补消失，菌落变白" />
  <figcaption><strong>图 4</strong> 蓝白斑筛选的逻辑。空载体的 `lacZα` 与宿主提供的 ω 片段互补，β-半乳糖苷酶活性恢复，X-gal 被切出蓝色产物；MCS 被插入后读框被打断，α-互补消失，菌落变白。</figcaption>
</figure>

这套筛选要求宿主带 `lacZΔM15`，平板里加 X-gal 和 IPTG。它的漂亮之处在于：不需要额外加一个报告基因，插入本身就破坏了报告基因。

但白斑不是结论。白斑只说明 `lacZα` 的 α-互补被破坏了，不说明插入的是什么、方向对不对、读框对不对。一个反向插入的片段、一个只有几十个碱基的接头、甚至一个移码的空载体，都可能变白。蓝白斑是初筛，不是鉴定。

把平板拍下来，蓝斑和白斑的样子很直观；把酶切产物跑一块胶，“一条带还是两条带”也很直观。但两者的证明力都只到某一步为止（图 5）。

<figure class="article-figure">
  <img src="/images/mcs/fig-05-lab-photo.jpg" alt="实景图：左为 X-gal 平板上的蓝色与白色菌落，蓝斑标注 lacZα 完整，白斑标注候选重组；右为紫外透射仪下的琼脂糖凝胶，最左侧泳道为分子量标记" />
  <figcaption><strong>图 5 · 实景</strong> 左：X-gal 平板上蓝斑与白斑混布，蓝斑通常含空载体，白斑是 `lacZα` 被破坏的候选重组克隆。右：紫外透射仪下的凝胶，最左侧泳道是分子量标记，上方是上样孔。平板只回答“有没有被破坏”，凝胶只回答“大小和完整性”，方向和序列仍要靠测序。照片为实景示例，不是本文实验的原始数据；来源：<a href="https://commons.wikimedia.org/wiki/File:Blue-white_test.jpg">Stefan Walkowski</a>、<a href="https://commons.wikimedia.org/wiki/File:GelDoc_DNA_gel_electrophoresis_photograph_stained_with_ethidium_bromide_04.jpg">Sgroey</a> / Wikimedia Commons，CC BY-SA 4.0。</figcaption>
</figure>

## 4. 设计一段 MCS，要同时满足五件事

把 pUC19 的 57 bp 当成答案，倒推它的约束条件，会得到一张不太轻松的清单。

| 约束 | 检查方式 | 违反之后 |
|---|---|---|
| 唯一性 | 全环扫描，每个位点只允许出现一次 | 单酶切变成多刀，线性化失败 |
| 不破坏功能区 | 位点不能落在 ori、抗性基因、启动子上 | 切开即失活，克隆“成功”但质粒不能用 |
| 末端可搭配 | 至少有一对末端互不兼容，能锁方向 | 只能做非定向克隆，后续必须逐个鉴定方向 |
| 间距与可及性 | 相邻位点之间留出足够碱基 | 位点贴边或重叠，切割效率下降甚至切不动 |
| 宿主与修饰兼容 | 查 Dam/Dcm 甲基化、缓冲液、反应温度 | 载体切不开，或双酶切退化成单酶切 |

这五条并不总能同时满足，它们彼此拉扯：

- 唯一性偏爱 8 bp 的稀有酶，但可选酶少、末端组合更少，价格也更高；
- 密度偏爱把位点挤在一起，但间距变小，重叠和贴边随之出现；
- 定向偏爱两端末端差异大，但这要求你放弃一部分常用酶；
- 不破坏功能区意味着 MCS 必须放在“可以被破坏”的地方——通常是某个报告基因或标签的读框里，这又反过来限制了位置。

pUC19 的答案是：密度优先，把十个位点压到 57 bp，接受三处重叠；位置选在 `lacZα` 里，用颜色换筛选；末端类型配齐，用兼容性换方向控制。这不是唯一解，是 1985 年的一组取舍。

pUC18 与 pUC19 正好演示了“同一组位点、相反顺序”会带来什么。两者全长都是 2,686 bp（pUC18 参考序列 [L08752.1](https://www.ncbi.nlm.nih.gov/nuccore/L08752.1)），MCS 是同一段序列的反向互补：pUC18 从 EcoRI 排到 HindIII，pUC19 从 HindIII 排到 EcoRI。

顺序反过来，读框、启动子到插入位点的距离、以及能配出的酶对都会变。名字只差一个数字，行为可以完全不同。

## 5. 表达载体里的 MCS：从“能不能插”到“从哪开始翻译”

克隆载体的 MCS 只回答“能不能插”。表达载体的 MCS 还要多回答一个问题：插进去之后，转录和翻译从哪里开始。

以 pET-28a 这类带 N 端标签的细菌表达载体为例，MCS 上游是 His6 标签和凝血酶切位点。你在 MCS 里选哪个位点，决定了融合蛋白 N 端多出哪几个残基：切在靠前的位点，标签保留；切在靠后的位点，标签可能被切掉，也可能因为读框错位而变成一段无意义的肽。

哺乳动物表达载体是另一种情形。pcDNA3.1 的结构是 CMV 启动子 → MCS → BGH polyA 信号。这里的 MCS 不编码蛋白，它落在转录本的 5′ UTR 里。MCS 越长、二级结构越强，翻译起始效率越可能受影响；如果插入片段自带 ATG，还可能产生上游开放阅读框。

所以表达载体上的 MCS 有三个额外检查项：

1. **读框**：插入位点到起始密码子之间有多少碱基，能不能被 3 整除；
2. **5′ UTR**：MCS 剩下的序列会不会形成强二级结构、有没有隐藏的 uORF；
3. **标签边界**：切在标签之后还是之前，N 端残留几个残基，是否需要肠激酶或 TEV 切开。

一句话：克隆载体的 MCS 决定片段能不能进去，表达载体的 MCS 决定蛋白从哪里开始。

## 6. MCS 替你做的三个决定

MCS 的方便，是用选择权换来的。具体换掉了三样东西。

**第一，位点表被继承了。** 你能用的酶，就是设计者当年选的那十把。想要 `NdeI`？pUC19 里它在第 497 位，不在 MCS 内；想要 `NotI`？在这条质粒里根本没有位点。要么换载体，要么先做一轮定点突变把位点加进去。

**第二，疤痕进入了转录本。** 插入之后，MCS 剩下的那段序列仍然留在载体上。克隆载体里它只是一段无所谓的连接序列；表达载体里它是 5′ UTR 的一部分，可能影响翻译。这也是为什么很多表达载体在 MCS 两侧设计了不同的读框和标签——疤痕无法消除，只能被安排。

**第三，撞车概率随位点数上升。** 前面算过，1 kb 的随机片段平均带 2.4 个这十把酶的位点。位点越多，能选的酶越多，但 Insert 内部撞上其中任何一个的概率也越高。实际设计时，通常要先把 Insert 序列扫一遍，再去 MCS 里挑剩下的。

## 7. 三代接口：MCS 没有消失，只是降级了

如果把“把两段 DNA 接起来”看成定义接口，MCS 只是其中一代方案。

<figure class="article-figure">
  <img src="/images/mcs/fig-06-three-interfaces.png" alt="三代克隆接口对比：限制酶加 MCS 依赖 6 bp 识别位点，Gibson 依赖 20 到 40 bp 同源重叠，Golden Gate 依赖 Type IIS 酶切出的 4 bp 突出端" />
  <figcaption><strong>图 6</strong> 三代接口的差别不在“能不能接”，而在接口由谁定义。MCS 由载体预先定义，Gibson 由片段两端的重叠序列定义，Golden Gate 由设计者指定的 4 bp 突出端定义。</figcaption>
</figure>

| | 限制酶 + MCS | Gibson 组装 | Golden Gate |
|---|---|---|---|
| 接口单位 | 6 bp 识别序列 | 20–40 bp 同源重叠 | Type IIS 切口外的 4 bp 突出端 |
| 方向由什么决定 | 两端末端是否兼容 | 重叠序列的唯一匹配 | 突出端的配对 |
| 疤痕 | 位点残迹，可能几十 bp | 可为零 | 0–4 bp |
| 多片段 | 难，受位点组合限制 | 可以，按重叠顺序拼接 | 一次可拼十个以上 |
| 对载体序列的要求 | 必须预先带位点 | 任意序列，加接头即可 | 需要预留 Type IIS 位点 |

Gibson 组装（[Gibson et al., 2009](https://doi.org/10.1038/nmeth.1318)）用 20–40 bp 的重叠把片段接起来，接口由片段本身决定，不再依赖载体上的位点表；Golden Gate（[Engler et al., 2008](https://doi.org/10.1371/journal.pone.0003647)）用 BsaI、BsmBI 这类 Type IIS 酶，在识别序列之外切开、留下可自定义的 4 bp 突出端，一次反应可以拼十个以上片段。

那 MCS 还有用吗？有，但角色变了。它不再是“唯一的入口”，而是一个现成的线性化位点：做 Gibson 时，你仍然要用一个位点把载体切开；做体外转录、做探针模板、做定点突变，也仍然需要一个单切口。MCS 从“接口设计”退化成“工具箱里的一个切口”。

## 8. 常见误区

1. **“MCS 就是一堆酶切位点。”** 一堆位点不构成 MCS；每个位点在整条载体上唯一，才是它的定义。
2. **“MCS 里的酶都能用。”** 重叠、贴边、甲基化、缓冲液不兼容，任何一条都会让位点在实验里失效。
3. **“位点越多越好。”** 位点越多，Insert 内部撞上其中任何一个的概率越高；1 kb 片段平均就会撞上 2.4 个。
4. **“白斑就是阳性克隆。”** 白斑只证明 α-互补被破坏，方向、序列、读框都要另外验证。
5. **“pUC18 和 pUC19 一样。”** 同一组位点，方向相反；读框、启动子距离和可用酶对都会变。
6. **“有了 Gibson，MCS 就没用了。”** Gibson 省掉的是位点依赖，不是切口；载体线性化、单切口验证仍然离不开这些位点。
7. **“同一个位点，末端都一样。”** SmaI 与 XmaI 识别同一段 `CCCGGG`，一个给平末端，一个给 5′ 突出。

## 9. 一张检查表

| 检查项 | 通过标准 |
|---|---|
| 唯一性 | 每个候选位点在载体全环只出现一次 |
| Insert 扫查 | 目的片段内部不含候选位点 |
| 位置 | 位点不在 ori、抗性基因、启动子等必需元件内 |
| 末端 | 有一对末端互不兼容；或明确接受非定向并设计方向鉴定 |
| 间距 | 两个位点之间有足够碱基，酶能同时结合 |
| 甲基化 | 载体来源（dam⁺/dcm⁺）不会阻断所选位点 |
| 读框 | 表达载体中，位点到起始密码子的距离能被 3 整除 |
| 5′ UTR | MCS 残留序列不形成强二级结构、不含意外 ATG |
| 验证 | 菌落 PCR、酶切图谱、接缝测序三者提前设计 |

## 10. 相关概念

词典速查：[MCS](/glossary/mcs/)、[质粒](/glossary/plasmid/)、[载体](/glossary/vector/)、[插入片段](/glossary/insert/)、[酶切位点](/glossary/restriction-site/)、[黏性末端](/glossary/sticky-end/)。

- [pUC19](/glossary/puc19/)——本文反复拆解的那条 2,686 bp 载体，术语卡里有一页版属性表。
- [Vector（载体）：不是装基因的容器，而是一份可执行的复制契约](/knowledge/biotechnology/vector/)——MCS 只是载体的三项承诺之一，复制和筛选同样不能缺。
- [Insert（插入片段）：从序列到重组质粒](/knowledge/biotechnology/insert/)——插入片段一侧的设计、接头、读框与验证。
- [限制性内切酶与酶切位点](/knowledge/biotechnology/restriction-enzyme/)——识别序列、切口位置、末端形态和片段计算。
- [5′ RE 与 3′ RE：定向克隆里两端位点的分工](/knowledge/biotechnology/directional-cloning/)——MCS 里挑出的两个位点，如何决定插入方向。
- [Sanger 测序原理](/knowledge/sequencing/sanger-sequencing/)——确认接缝序列的最后一关。

## 11. 参考资料

1. Yanisch-Perron C, Vieira J, Messing J. Improved M13 phage cloning vectors and host strains: nucleotide sequences of the M13mp18 and pUC19 vectors. *Gene* 33(1):103–119 (1985). [doi:10.1016/0378-1119(85)90120-9](https://doi.org/10.1016/0378-1119(85)90120-9)
2. Norrander J, Kempe T, Messing J. Construction of improved M13 vectors using oligodeoxynucleotide-directed mutagenesis. *Gene* 26(1):101–106 (1983). [doi:10.1016/0378-1119(83)90040-9](https://doi.org/10.1016/0378-1119(83)90040-9)
3. NCBI Nucleotide. pUC19 cloning vector, M77789.1. <https://www.ncbi.nlm.nih.gov/nuccore/M77789.1>
4. NCBI Nucleotide. pUC18 cloning vector, L08752.1. <https://www.ncbi.nlm.nih.gov/nuccore/L08752.1>
5. Addgene. pUC19, plasmid #50005. <https://www.addgene.org/50005/>
6. Roberts RJ, Vincze T, Posfai J, Macelis D. REBASE: a database for DNA restriction and modification: enzymes, genes and genomes. *Nucleic Acids Research* 51:D629–D630 (2023). [doi:10.1093/nar/gkac975](https://doi.org/10.1093/nar/gkac975)
7. Gibson DG, Young L, Chuang RY, Venter JC, Hutchison CA 3rd, Smith HO. Enzymatic assembly of DNA molecules up to several hundred kilobases. *Nature Methods* 6(5):343–345 (2009). [doi:10.1038/nmeth.1318](https://doi.org/10.1038/nmeth.1318)
8. Engler C, Kandzia R, Marillonnet S. A one pot, one step, precision cloning method with high throughput capability. *PLoS ONE* 3(11):e3647 (2008). [doi:10.1371/journal.pone.0003647](https://doi.org/10.1371/journal.pone.0003647)
9. Green MR, Sambrook J. *Molecular Cloning: A Laboratory Manual*（第 4 版）. Cold Spring Harbor Laboratory Press, 2012. 载体、酶切、连接与转化的标准参考。

**图片说明**：图 1 至图 4、图 6 由 BioKnowledge 用脚本绘制（`scripts/figures_mcs.py`），序列与坐标取自 M77789.1 / L08752.1；图 5 的两张实景照片来自 Wikimedia Commons，依 CC BY-SA 4.0 使用并在此署名。图中的概率计算假设四条碱基等频、序列随机，仅用于说明量级，不代表具体载体的实际位点数；示意画法不按真实比例。

> 本文是教学示例，不是实验室 SOP。酶切、连接、转化和筛选的具体参数，请以所用酶、感受态细胞和载体的供应商说明书为准。
