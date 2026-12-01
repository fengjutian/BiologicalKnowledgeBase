---
title: "限制性内切酶与酶切位点：识别、切割与末端"
description: "把酶切位点、切口和酶切片段分开看：EcoRI 如何认 6 个碱基、两条链错开 4 nt 才切开，以及这条因果链如何决定一次克隆能不能成。"
category: "生物技术"
categorySlug: "biotechnology"
tags: ["限制性内切酶", "Restriction Enzyme", "酶切位点", "黏性末端", "分子克隆"]
date: "2026-12-01T10:13:39+08:00"
author: "BioKnowledge"
featured: true
draft: false
---

## 1. 先把三个词分开

限制性内切酶（Restriction Endonuclease）是细菌用来对付外来 DNA 的一类酶。它做两件事：认出一段特定的碱基组合，然后在这段序列附近切断 DNA 骨架上的磷酸二酯键。分子克隆里几乎所有构建，都从这一步开始。

但中文语境里，这三件不同的事常被说成一件：

| 术语 | 指的是什么 | 用什么描述 | EcoRI 的例子 |
|---|---|---|---|
| 酶切位点（Restriction Site） | 酶认得的碱基序列 | 序列本身 | `GAATTC` |
| 酶切位置（Cleavage Site） | 磷酸二酯键断开的地方 | 第几个碱基之间 | 上链 `G^AATTC`，下链 `CTTAA^G` |
| 酶切片段（Restriction Fragment） | 切完留在管里的 DNA 分子 | 长度 | 5 000 bp 环状质粒切一刀，得到一条 5 000 bp 线性 DNA |

三者是一条因果链：**位点是输入，切口是运算，片段是输出**。预测一次酶切实验，本质上就是把这条链走完——序列里有没有位点、酶在哪个位置断键、断完得到的分子有多长。

> 一句话区分：位点写在 DNA 上，与用哪把酶无关；切口是酶动手的结果；片段是动作结束后留在管子里的东西。

<figure class="article-figure">
  <img src="/images/restriction-enzyme/fig-01-ecori-anatomy.png" alt="EcoRI 识别 GAATTC 六碱基序列，在上链第 1 位、下链第 5 位之后切开，留下 4 nt 的 5′ 突出端" />
  <figcaption><strong>图 1</strong> 同一个 6 bp 位点里藏着两个切口：上链断在第 1 位之后，下链断在第 5 位之后。两条链错开 4 nt，切完就露出一段没有配对伙伴的单链。</figcaption>
</figure>

## 2. 位点为什么大多是回文

常用 II 型酶的识别序列通常是回文（Palindrome）：把双链按 5′→3′ 各读一遍，得到的序列完全一样。`GAATTC` 的反向互补仍然是 `GAATTC`。

这不是巧合。这类酶多以二聚体形式结合 DNA，两个亚基各握一条链，于是能在两条链的对称位置各切一刀。回文正是「两条链上各有一个同样的位点」的写法，对称切割也就顺理成章。

位点长度直接决定它在基因组里有多常见。假设四种碱基等概率出现：

| 识别长度 | 代表酶 | 随机序列中的平均间距 |
|---|---|---|
| 4 bp | Sau3AI（`GATC`）、AluI（`AGCT`） | 4⁴ = 256 bp |
| 6 bp | EcoRI（`GAATTC`）、BamHI（`GGATCC`） | 4⁶ ≈ 4.1 kb |
| 8 bp | NotI（`GCGGCCGC`） | 4⁸ ≈ 65 kb |

这是理论期望值。真实基因组有 GC 偏好，含 CpG 的位点（例如 NotI）在哺乳动物基因组里往往比 4⁸ 更稀疏；反过来，AT 丰富的区域会让 6 bp 位点变密。做图谱时，这个数量级能帮你判断「切出 80 条带」到底是设计问题还是酶选错了。

## 3. 切口位置决定末端形态

酶在两条链上通常不是同时、同位置断键。一条链先断、另一条后断，中间就露出一段单链：

- 露出的单链末端是 5′ 端，叫 **5′ 突出端**；
- 末端是 3′ 端，叫 **3′ 突出端**；
- 两条链在同一位置断开，没有单链露出，就是 **平末端**。

<figure class="article-figure">
  <img src="/images/restriction-enzyme/fig-02-three-ends.png" alt="EcoRI 产生 5′ 突出端 AATT，PstI 产生 3′ 突出端 TGCA，SmaI 产生平末端" />
  <figcaption><strong>图 2</strong> 三把酶、三种末端。突出端的长度由两条链切口错开的距离决定；平末端则是两条链在同一位置断开的极端情况。</figcaption>
</figure>

| 酶 | 识别与切割 | 切完留下的末端 |
|---|---|---|
| EcoRI | `G^AATTC` | 5′ 突出 4 nt（读作 `AATT`） |
| BamHI | `G^GATCC` | 5′ 突出 4 nt（`GATC`） |
| HindIII | `A^AGCTT` | 5′ 突出 4 nt（`AGCT`） |
| NotI | `GC^GGCCGC` | 5′ 突出 4 nt（`GGCC`） |
| PstI | `CTGCA^G` | 3′ 突出 4 nt（`TGCA`） |
| KpnI | `GGTAC^C` | 3′ 突出 4 nt（`GTAC`） |
| SmaI | `CCC^GGG` | 平末端 |

突出端之间靠的是氢键，不是共价键。互补的两段能「对上」，但不会自己焊死，必须由 DNA 连接酶补上磷酸二酯键。这句话同时解释了两件事：为什么只有互补末端能直接连；为什么平末端也能连，只是效率低得多。

## 4. 切完到底有几段

环状质粒和线性 DNA 的算法不同，这一点在电泳判读时最容易出错。

<figure class="article-figure">
  <img src="/images/restriction-enzyme/fig-03-plasmid-fragments.png" alt="同一个 5000 bp 环状质粒，1 个位点得到 1 条线性 DNA，2 个位点得到 2 个片段，3 个位点得到 3 个片段" />
  <figcaption><strong>图 3</strong> 以 5 000 bp 质粒为例：环状 DNA 上有 n 个位点，完全酶切得到 n 个片段；换成线性 DNA，同一批位点会得到 n+1 个片段——因为线性分子本来就有两个自由端。</figcaption>
</figure>

公式很短，但有两个前提：**完全酶切**，且**片段长度在胶上能分开**。如果两个片段都是 2.0 kb，它们会叠成一条带；如果酶没切完，还会额外看到「中间长度」的部分酶切产物。

## 5. 不是所有酶都切在框内

II 型酶内部还能再分。EcoRI 这类（REBASE 记为 subtype P）识别与切割都发生在同一段回文上；BsaI、BsmBI 这类（subtype S，即 Type IIS）则把两件事分开：识别序列在切口上游，酶在序列之外的固定距离处断键。

<figure class="article-figure">
  <img src="/images/restriction-enzyme/fig-04-bsai-type-iis.png" alt="BsaI 识别 GGTCTC，在识别框外第 1 和第 5 个碱基处切割，留下任意 4 nt 的突出端" />
  <figcaption><strong>图 4</strong> BsaI 写作 `GGTCTC(1/5)`：识别框完整保留在被切下的小片段上，接合处因此不再含 BsaI 位点。同一管反应可以反复切，这正是 Golden Gate 能一次拼装多个片段的原因。</figcaption>
</figure>

切口在框外，意味着突出端序列由设计者决定，而不是像 EcoRI 那样被 `AATT` 锁死。代价是接头必须专门设计，否则片段不会按预期顺序拼接。

顺带一提：Type I 与 Type III 的切割位置同样远离识别序列，Type I 还需要 ATP。它们更多出现在细菌防御系统的研究里，常规克隆基本只用 II 型。

## 6. 一次克隆要过的四道判断

<figure class="article-figure">
  <img src="/images/restriction-enzyme/fig-05-cloning-and-check.png" alt="载体切开多克隆位点，与两端带互补突出端的目的基因连接成重组质粒，再用酶切和测序验证" />
  <figcaption><strong>图 5</strong> 构建只是前半程。空载体切开后是一条 4.6 kb 带，重组质粒多出 5.4 kb 和 0.8 kb 两条带（长度为示例）——条带数和大小的变化，就是「接对了」的第一手证据。</figcaption>
</figure>

设计酶切方案时，按顺序过这四关：

1. **末端兼容吗**：两端的突出端类型（5′ 或 3′）和序列都要能互补。`BamHI`、`BglII`、`Sau3AI` 都留下 5′-`GATC`，这类酶互称同尾酶，末端可以互接。
2. **方向可控吗**：两端用两种不同的酶做双酶切，插入才有确定方向；单酶切两端相同，插入会双向进入，后续要多做一步方向鉴定。
3. **位点干净吗**：目的片段内部不能含同一把酶的位点，否则片段自己会被切碎。这一步先用软件查（NEBcutter、SnapGene 之类），比在实验室里返工便宜得多。
4. **载体要不要去磷酸化**：单酶切的载体容易自连，用 CIP 或 SAP 去掉 5′ 磷酸能把背景压下来。

还有一个常被忽略的加分项：让接缝处保留或重建一个位点。后续想再切、再换片段时，会方便很多。

## 7. 为什么实际结果常和软件预测不一样

软件只读序列，不管 DNA 的化学状态。四种情况会让胶上的条带偏离预测：

1. **甲基化屏蔽**。Dam 甲基转移酶甲基化 `GATC`，Dcm 甲基化 `CCWGG`。经典例子是 MboI 与 Sau3AI：两者都识别 `GATC`，但 MboI 被 Dam 甲基化阻断，Sau3AI 不受影响。从常见的 dam⁺ 大肠杆菌菌株（如 DH5α）里提出的质粒，含 `GATC` 的位点可能切不动。
2. **星号活性**（Star Activity）。甘油浓度过高、盐浓度过低、酶过量或反应时间过长时，酶会放宽识别要求，在「相似但不对」的序列上下刀，胶上出现意料之外的条带。REBASE 对 EcoRI、PstI、SmaI、NotI 都标注了这一特性。
3. **部分酶切**。位点没切完，看到的是「介于中间」的大片段。减少模板量、延长反应时间、换用高保真（HF）版本通常能解决。
4. **构象差异**。超螺旋质粒的迁移率高于同长度线性 DNA，直接拿未切的质粒估大小会算错。定量时务必用线性化样品做对照。

## 8. 和测序的关系

酶切和测序解决的是同一件事的两个层次：一个告诉你「大小对不对」，一个告诉你「序列对不对」。

- **酶切验证**：成本最低的初筛。条带数与长度符合预期，说明片段进去了、方向大概率正确。
- **Sanger 测序**：用引物读接缝，确认插入方向和序列无误。它是质粒构建的常规验收手段。
- **全质粒测序**：长读长或鸟枪法测序可以一次性确认整个质粒，包括启动子、阅读框和连接处。
- **建库**：RAD-seq 一类的简化基因组测序，本身就是用限制性内切酶把基因组切成大量固定末端的片段再测序。

## 9. 常见误区

1. **「酶切位点就是切口位置」**：位点是序列，切口是化学键。两者可以重合，也可以隔开几个碱基甚至几十个碱基（Type IIS）。
2. **「3 个位点就是 3 条带」**：环状质粒 3 个位点确实切出 3 个片段，但长度相同的片段会共迁移；线性 DNA 上 3 个位点则是 4 段。数带之前先确认分子是环状还是线性。
3. **「平末端不能连」**：能连，只是连接酶对平末端的效率明显更低，需要更高的片段浓度和更长的反应时间。
4. **「同尾酶可以随便互换」**：末端能接上，但接合处的序列通常不再是任何一把酶的识别位点，之后不能用同一把酶切回。
5. **「软件说能切就一定能切」**：甲基化、构象、缓冲液兼容性、反应温度都会改变结果。软件给的是可能性，不是保证。

## 10. 相关概念

- [PCR：聚合酶链式反应](/knowledge/biotechnology/pcr/)——扩增出带酶切位点的片段，是克隆的第一步。
- [5′ RE 与 3′ RE：定向克隆](/knowledge/biotechnology/directional-cloning/)——把末端知识用起来：怎么让插入只有一个方向。
- [Sanger 测序原理](/knowledge/sequencing/sanger-sequencing/)——验证接缝序列的标准手段。
- 延伸阅读方向：同尾酶与位点丢失、双酶切缓冲液兼容性、载体去磷酸化、Golden Gate 组装。

## 11. 参考资料

1. Roberts RJ, Vincze T, Posfai J, Macelis D. REBASE: a database for DNA restriction and modification: enzymes, genes and genomes. *Nucleic Acids Research* 51: D629–D630 (2023). [doi:10.1093/nar/gkac975](https://doi.org/10.1093/nar/gkac975)
2. REBASE 酶条目（识别序列与切口位置均以此为准）：[EcoRI](http://rebase.neb.com/rebase/enz/EcoRI.html)、[PstI](http://rebase.neb.com/rebase/enz/PstI.html)、[SmaI](http://rebase.neb.com/rebase/enz/SmaI.html)、[NotI](http://rebase.neb.com/rebase/enz/NotI.html)、[BsaI](http://rebase.neb.com/rebase/enz/BsaI.html)
3. NEBcutter V2.0，酶切位点与片段预测工具：<https://nc2.neb.com/NEBcutter2/>
4. Green MR, Sambrook J. *Molecular Cloning: A Laboratory Manual*（第 4 版），Cold Spring Harbor Laboratory Press。酶切、连接与克隆方案的标准参考。

> 本文只讨论常用 II 型酶的通用规律。具体酶的切割位置、甲基化敏感性、反应缓冲液与热失活条件，请以酶供应商的说明书和 REBASE 条目为准。
