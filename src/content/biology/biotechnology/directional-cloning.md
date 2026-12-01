---
title: "5′ RE 与 3′ RE：定向克隆里两端位点的分工"
description: "5′ RE 与 3′ RE 说的是片段两端各放什么限制酶位点，不是两种酶。把末端、方向和验证串起来，看懂定向克隆，以及 cDNA 文库为什么分成随机与定向两条路线。"
category: "生物技术"
categorySlug: "biotechnology"
tags: ["定向克隆", "限制性内切酶", "5′ RE", "3′ RE", "cDNA 文库"]
date: 2026-12-01
author: "BioKnowledge"
featured: false
draft: false
---

## 1. 先把写法拆开

`5′ RE` 里的 RE 是 **Restriction Enzyme**（限制性内切酶），`5′` 和 `3′` 指的是 DNA 链的末端方向。合起来的意思是：**这个片段的 5′ 端放了哪个限制酶位点**。同理，`3′ RE` 指的是 3′ 端那个位点。

它描述的是**位置**，不是**类别**。世界上没有「5′ 端专用酶」这种东西，EcoRI 既可以放在 5′ 端，也可以放在 3′ 端。

真正容易混的是下面四组写法：

| 写法 | 指的是什么 | 常被误读成 |
|---|---|---|
| 5′ RE site | 片段 5′ 端的限制酶识别位点 | 「5′ 端专用的酶」 |
| 3′ RE site | 片段 3′ 端的限制酶识别位点 | 「3′ 端专用的酶」 |
| 5′ overhang | 5′ 突出端，一种末端形态 | 5′ RE site |
| 3′ overhang | 3′ 突出端，一种末端形态 | 3′ RE site |

前两个讲「位点放在哪」，后两个讲「切口留下什么形状」。两者可以自由组合：5′ 端的位点可以切出 3′ 突出端（PstI 就是），也可以切出 5′ 突出端（EcoRI）。

## 2. 两端放什么位点，决定方向能不能锁死

片段插入载体时，本质上只有两种可能：正向进去，或者反向进去。要让产物唯一，就得让这两个方向**在化学上触不可及**——反向接不上，自然只剩正向。

<figure class="article-figure">
  <img src="/images/directional-cloning/fig-01-orientation.png" alt="片段两端用 EcoRI 与 XhoI 时只能一个方向插入，两端都用 EcoRI 时两个方向都能插入" />
  <figcaption><strong>图 1</strong> 左：两端末端互不兼容，反向插入在连接这一步就失败。右：两端同酶，两种方向各占约一半，方向必须靠后续鉴定。决定方向的是末端是否兼容，不是酶本身好不好用。</figcaption>
</figure>

所谓**定向克隆**（Directional Cloning），做的就是这件事：用两种产生不同末端的酶，分别在片段两端切一刀，让载体两端也只接受对应的一个方向。

一个常见的直觉误区是「两种酶就是定向」。更准确的说法是：**两种产生互不兼容末端的酶**才是定向。如果选的两把酶碰巧留下同一组突出端（BamHI、BglII、Sau3AI 都属于 5′-`GATC` 这一类），末端照样能互接，方向照样随机。

## 3. 定向克隆要过的四道判断

1. **两端的末端互不兼容吗**。这是定向的前提，先查两把酶的突出端序列，而不是只看酶名。
2. **缓冲液能共用吗**。双酶切要在一管里同时高效工作，缓冲液与温度不兼容时，只能先后分步切，中间补一次纯化。
3. **载体要不要去磷酸化**。双酶切后载体两端不同，自连概率已经很低；但若其中一端切得不彻底，仍会出空载体背景，CIP 或 SAP 处理可以再压一层。
4. **方向怎么验证**。设计阶段就要想好验证方案（下一节），而不是等克隆长出来再临时找酶。

## 4. 一个经典场景：cDNA 文库的两条路线

同样是 mRNA，反转录之后怎么接进载体，直接决定这个文库能不能用于表达筛选。

<figure class="article-figure">
  <img src="/images/directional-cloning/fig-02-cdna-routes.png" alt="cDNA 文库构建的两条路线：平末端随机克隆与 NotI/SalI 酶切定向克隆" />
  <figcaption><strong>图 2</strong> 左：双链 cDNA 直接以平末端连入载体，方向随机，每个克隆都要单独鉴定。右：oligo(dT) 引物带上 NotI 位点，另一端接 SalI 接头，两端末端不同，插入方向被锁定。</figcaption>
</figure>

- **平末端路线**：反转录得到双链 cDNA 后，直接与平末端载体连接。操作简单、不挑序列，但方向随机，且平末端连接效率本身偏低。
- **定向路线**：把位点「带」进 cDNA——oligo(dT) 引物的 5′ 端预先装一个 NotI 位点，cDNA 的 poly(A) 一端就自带位点；另一端接 SalI 接头。两端末端不同，插入 NotI/SalI 双酶切的载体时方向唯一。

代价是多两步（加接头、切位点），换来的是做表达文库时不必逐个筛方向。图中的 SalI / NotI 只是经典组合，任何一对产生不兼容末端的酶都能达到同样的效果。

> 如果你的目的只是「把这段 PCR 产物放进载体」，定向克隆几乎总是更省事；只有当你手头的片段两端无法加上不同位点时，才退回平末端或同尾酶方案。

## 5. 怎么证明方向对了

最省事的办法：让**一个位点落在插入片段内部，另一个落在载体骨架上**。方向一变，两个切点之间的距离就变，片段长度随之改变。

<figure class="article-figure">
  <img src="/images/directional-cloning/fig-03-orientation-check.png" alt="正向插入时双酶切得到 4.1 与 1.4 kb，反向插入时得到 4.8 与 0.7 kb" />
  <figcaption><strong>图 3</strong> 同一个重组质粒，正向与反向给出完全不同的条带组合。插入片段内的 PstI 位点距两端不对称（正向 0.4 kb，反向 1.1 kb），因此一次双酶切就能读出方向。</figcaption>
</figure>

判读时注意两点：

- 两个切点离得太近、长度差小于凝胶分辨率时，条带会糊在一起。换一个更靠近片段末端的位点，或者干脆用测序。
- 酶切只能证明「大小对」，证明不了「序列对」。接缝处的碱基仍要靠 Sanger 测序确认——这也是为什么克隆的最后一关总是测序。

## 6. 常见坑

1. **位点在片段内部还有一份**。设计时只检查了两端，忘了目的基因内部可能藏着一个同样的位点，酶一切就把片段切成两段。
2. **同尾酶当成定向用**。BamHI 与 BglII 的末端可以互接，但接合处序列已变，之后哪把酶都切不开，验证时容易误判。
3. **接头没切干净**。接头串联或残留会带来额外的位点，连接产物里出现「多一段」的克隆。
4. **只用一种酶验证方向**。单酶切只告诉你质粒有多大，不告诉你方向；必须用不对称的双酶切或测序。
5. **忘了甲基化**。从 dam⁺ 菌株提出的质粒，含 `GATC` 的位点可能切不动，方向鉴定会得到「看不懂」的条带。详见[限制性内切酶与酶切位点](/knowledge/biotechnology/restriction-enzyme/)。

## 7. 和上一篇的关系

`5′ RE` / `3′ RE` 讲的是「位点放在哪」，[限制性内切酶与酶切位点](/knowledge/biotechnology/restriction-enzyme/)讲的是「位点是什么、切开后留下什么」。两篇合起来才完整：先知道末端形态，才谈得上让两端互不兼容。

## 8. 相关概念

- [限制性内切酶与酶切位点](/knowledge/biotechnology/restriction-enzyme/)——识别序列、切口位置与三种末端。
- [Sanger 测序原理](/knowledge/sequencing/sanger-sequencing/)——确认接缝序列。
- [PCR：聚合酶链式反应](/knowledge/biotechnology/pcr/)——给片段两端加上位点。

## 9. 参考资料

1. Roberts RJ, Vincze T, Posfai J, Macelis D. REBASE: a database for DNA restriction and modification: enzymes, genes and genomes. *Nucleic Acids Research* 51: D629–D630 (2023). [doi:10.1093/nar/gkac975](https://doi.org/10.1093/nar/gkac975)
2. REBASE 酶条目：[NotI](http://rebase.neb.com/rebase/enz/NotI.html)（`GC^GGCCGC`）、[SalI](http://rebase.neb.com/rebase/enz/SalI.html)（`G^TCGAC`）、[EcoRI](http://rebase.neb.com/rebase/enz/EcoRI.html)、[XhoI](http://rebase.neb.com/rebase/enz/XhoI.html)
3. Green MR, Sambrook J. *Molecular Cloning: A Laboratory Manual*（第 4 版），Cold Spring Harbor Laboratory Press。定向克隆与 cDNA 文库构建的标准方案。
4. NEBcutter V2.0，检查片段内部位点与末端兼容性：<https://nc2.neb.com/NEBcutter2/>

> 文中片段长度（4.0 / 1.5 kb，4.1 / 1.4 / 4.8 / 0.7 kb）为说明计算方式的示例，实际数值取决于你的载体与插入片段。
