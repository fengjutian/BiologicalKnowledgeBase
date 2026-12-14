---
title: "密码子（Codon）：三个碱基一次选择，64 个格子如何读成 20 种氨基酸"
description: "密码子不是孤立的三个字母。把 mRNA、tRNA、读框与简并性放回同一条链上，理解 61 个有义密码子如何指定 20 种氨基酸，以及密码子优化到底改了什么、改不了什么。"
category: "分子生物学"
categorySlug: "molecular-biology"
tags: ["密码子", "Codon", "遗传密码", "tRNA", "简并性", "密码子优化", "翻译"]
date: "2026-12-14T11:09:11+08:00"
author: "BioKnowledge"
featured: false
draft: false
---

把 mRNA 想成一条没有标点的句子。核糖体不是从第一个字母开始逐字读，而是先找一个起点，然后每次取三个字母。取出来的这三个字母，就是密码子（codon）。

所以密码子的核心不是“三个字母”，而是“三个字母为一个单位”。同一串碱基，换一个起点，就是另一句话；这也是为什么讨论密码子时，读框（reading frame）和密码子本身同样重要。

> **密码子（codon）**：mRNA 上连续三个核苷酸组成的三联体，指定一个氨基酸，或作为翻译终止的信号。密码子与 tRNA 上的反密码子（anticodon）反向平行配对。

把密码子只当成一张 64 格查找表，会漏掉三件事：谁决定从哪儿开始读、谁把三联体与氨基酸真正绑定、以及为什么同义密码子并不等价。下面按这三条线展开。

## 1. 三个碱基一个词

DNA 上的遗传信息要先抄成 mRNA，再由核糖体翻译。以一段最简的示例为例：

| 层次 | 序列（5′→3′） | 说明 |
|---|---|---|
| DNA 编码链 | `ATG GGT CCA` | 与 mRNA 序列相同，只是 T 换成 U |
| DNA 模板链 | `TAC CCA GGT` | 转录时被读取的那条链 |
| mRNA | `AUG GGU CCA` | 核糖体实际读取的序列 |
| tRNA 反密码子（3′→5′） | `UAC`、`CCA`、`GGU` | 分别与 AUG、GGU、CCA 配对 |
| 氨基酸 | Met–Gly–Pro | 三个密码子对应的三个残基 |

这里最容易混淆的是方向。mRNA 按 5′→3′ 书写；tRNA 的反密码子与它反向平行，所以如果也按 3′→5′ 写，AUG 的反密码子是 `UAC`，不是 `CAU`。写反密码子时不标方向，等于把“钥匙齿形”说反了。

<figure class="article-figure">
  <img src="/images/codon/fig-01-codon-flow.png" alt="概念图：DNA 编码链 ATG GGT CCA 抄成 mRNA 的 AUG GGU CCA，tRNA 反密码子配对，携带 Met、Gly、Pro 连成肽链；下方是核糖体识别、成键、移位的循环" />
  <figcaption><strong>图 1 · 概念</strong> DNA 的编码链、mRNA 的密码子与 tRNA 的反密码子方向不同。图中 AUG/GGU/CCA 只是示例；实际翻译从起始密码子开始，按 mRNA 5′→3′ 逐一读取。</figcaption>
</figure>

### 核糖体只做三件事

翻译可以拆成一轮一轮的循环。每一轮，核糖体做三件事：

1. **识别**：A 位点接收氨基酰-tRNA，反密码子与 mRNA 上的密码子配对。
2. **成键**：P 位点上的肽链转移到新来的氨基酸上，肽链延长一个残基。这一步由核糖体大亚基的 rRNA 催化，核糖体本质上是一枚核酶。
3. **移位**：核糖体沿 mRNA 前进三个碱基，空出 A 位点，等待下一个 tRNA。

起始阶段，起始 tRNA 直接进入 P 位点；终止阶段，终止密码子进入 A 位点，释放因子（release factor）识别它并水解肽链。终止密码子不“编码一个空氨基酸”，它是一个被蛋白质释放因子读取的停止信号。

### AUG 的双重身份

在标准遗传密码里，AUG 编码甲硫氨酸（Met）。它同时是最常见的起始密码子。但这两件事不能混为一谈：

- **内部的 AUG** 只告诉核糖体“这里放一个 Met”。
- **作为起点时**，AUG 还要有合适的上下文。细菌依赖 Shine–Dalgarno 序列与起始 tRNA，真核细胞依赖 5′ 帽、Kozak 序列和 mRNA 结构；起点附近的二级结构太强，翻译起始会下降。

所以“序列里有一个 AUG”不等于“这里一定会起始翻译”。起始是一个由上下文决定的事件，不是单个三联体的属性。

### 真正把密码子与氨基酸绑定的，是氨酰-tRNA 合成酶

核糖体并不“认识”氨基酸。它主要检查 mRNA 的密码子与 tRNA 的反密码子是否配对；至于这把 tRNA 上挂的是不是正确的氨基酸，主要由氨酰-tRNA 合成酶（aminoacyl-tRNA synthetase，aaRS）负责。

aaRS 识别 tRNA 的身份元件，把对应的氨基酸接到 tRNA 的 3′ 端，并对错误配对进行校对。也就是说，遗传密码在化学上不是靠“三个字母直接吸引某种氨基酸”实现的，而是靠一套 tRNA 充电系统间接实现的。tRNA 是适配器，aaRS 才是把核酸语言翻译成氨基酸语言的第一道关卡。

这也解释了一个关键事实：**改变 DNA 的同义密码子，蛋白质序列可以不变，因为 aaRS 和核糖体读的是反密码子，不是密码子的“拼写风格”。** 但“蛋白质不变”不等于“细胞里的过程不变”，这正是后面密码子优化要处理的问题。

## 2. 64 个格子怎么读

mRNA 有四种碱基，三个位置排列，一共 `4 × 4 × 4 = 64` 种组合。标准遗传密码把这 64 个格子分成：

- **61 个有义密码子**：指定 20 种标准氨基酸；
- **3 个终止密码子**：UAA、UAG、UGA。

读表时，先看第一个碱基落在哪个分区，再按第二个碱基找行、第三个碱基找列。三个碱基都按 mRNA 的 5′→3′ 方向读。

<figure class="article-figure">
  <img src="/images/codon/fig-02-codon-table.png" alt="标准遗传密码表：按第一碱基分成 U、C、A、G 四个分区，每格列出密码子与对应氨基酸，终止密码子用灰色标出，AUG 用绿点标记为起始" />
  <figcaption><strong>图 2</strong> 标准遗传密码表。每格左上角是密码子（mRNA 5′→3′），右下角是氨基酸；绿色圆点标记 AUG。终止密码子由释放因子识别，不携带氨基酸。按侧链性质着色只是粗略分类。</figcaption>
</figure>

几个容易读错的地方：

- **一个密码子只对应一种氨基酸**（标准密码表内）。反过来不成立：一种氨基酸可以由多个密码子编码。
- **终止密码子不是“空格”**。UAA、UAG、UGA 没有对应的 tRNA，而是被释放因子识别，触发肽链释放。
- **“通用”是近似说法**。多数生物使用标准密码表，但线粒体、部分纤毛虫和少数细菌使用变体；做序列翻译或基因合成时，先确认所用的 genetic code table。
- **UGA 和 UAG 在特定上下文中可以被重新解释**。例如硒蛋白中的 UGA 可以编码硒代半胱氨酸（selenocysteine，Sec），某些古菌和细菌中的 UAG 可以编码吡咯赖氨酸（pyrrolysine，Pyl）。它们是标准 20 种氨基酸之外的扩展，不改变“标准密码表”的基本框架。

密码表的排列也不是随机的。同义密码子往往只差第三位；第二位的化学性质与氨基酸的疏水性、极性有明显关联。这种结构不是“设计得很整齐”那么简单，它同时是进化历史、翻译机器和化学约束共同留下的痕迹。

## 3. 简并性：同义不等于同效

61 个有义密码子分给 20 种氨基酸，必然有多个密码子指向同一个氨基酸。这个现象叫**简并性（degeneracy）**，这些密码子互为**同义密码子（synonymous codons）**。

分配并不平均：

| 家族大小 | 氨基酸 | 种数 |
|---|---|---|
| 6 个密码子 | Leu、Ser、Arg | 3 |
| 4 个密码子 | Val、Pro、Thr、Ala、Gly | 5 |
| 3 个密码子 | Ile | 1 |
| 2 个密码子 | Phe、Tyr、His、Gln、Asn、Lys、Asp、Glu、Cys | 9 |
| 1 个密码子 | Met、Trp | 2 |

算一下：`3×6 + 5×4 + 1×3 + 9×2 + 2×1 = 61`。

<figure class="article-figure">
  <img src="/images/codon/fig-03-degeneracy-wobble.png" alt="概念图：61 个有义密码子按家族大小分配为 6、4、3、2、1；右侧展示密码子 GGU 与反密码子 CCG 的配对，前两位严格配对，第三位 U 与 G 摆动配对" />
  <figcaption><strong>图 3</strong> 61 个有义密码子的家族大小，以及密码子第三位与反密码子第一位的摆动配对。G·U、I·U/C/A 等非标准配对让同一把 tRNA 可以读多个同义密码子；前两位通常更严格。</figcaption>
</figure>

### 第三位为什么常常“不算数”

密码子的前两位通常与反密码子严格配对，第三位则允许**摆动（wobble）**。Crick 在 1966 年提出这个假说：反密码子 5′ 端的第一位碱基，与密码子 3′ 端的第三位碱基配对时，可以形成 G·U、I·U/C/A 等非标准配对。

这带来两个结果：

1. **细胞不需要为 61 个密码子各准备一把 tRNA。** 一把 tRNA 可以读多个同义密码子。
2. **第三位的变化更容易是“同义”的。** 例如 GCU、GCC、GCA、GCG 都编码 Ala；第三位换成什么，蛋白质层面都是 Ala。

但“同义”只描述蛋白质序列，不描述整个细胞过程。同义密码子在不同宿主里的 tRNA 丰度不同，翻译速度不同；mRNA 的二级结构、稳定性、剪接位点也可能因为一个同义替换而改变。**同义突变不等于无影响**，这是理解密码子优化的前提。

### 密码子使用偏好

不同物种、甚至同一物种的不同组织，对同义密码子的使用并不均等。高表达基因往往偏向使用与丰度较高的 tRNA 相匹配的密码子；这就是**密码子使用偏好（codon usage bias）**。

衡量这种偏好有很多指标，最常用的是**密码子适应指数（codon adaptation index，CAI）**：它把目标基因的密码子与一组高表达参考基因的密码子使用频率比较，给出一个 0 到 1 之间的分数。CAI 高，说明“这套密码子更像高表达基因的用法”，但它不是表达量的直接预测器。

### 为什么会有简并性？

这个问题没有单一答案。比较稳妥的说法是：简并性是遗传密码的结构事实；它的进化原因可能同时包括：

- **缓冲突变**：第三位突变常常不改变氨基酸，降低有害突变的概率；
- **翻译经济**：一把 tRNA 读多个密码子，减少 tRNA 基因和翻译机器的负担；
- **调控空间**：同义密码子可以调节翻译速度、mRNA 稳定性和共翻译折叠；
- **历史与漂变**：密码表不是从零最优设计出来的，早期生命史的偶然性也可能被保留下来。

“密码表让突变的影响最小化”是一个有吸引力的假说，也有不少支持证据，但不能把它当成唯一解释。更准确的说法是：**简并性为鲁棒性和调控都留出了空间，但具体到某个密码子为什么是现在这样，需要看具体的进化历史。**

## 4. 读框：从哪儿开始，比读什么更重要

密码子不是孤立的三字母。核糖体从起始密码子开始，每次移动三个碱基，不重叠地读下去；这个分组方式就是**读框（reading frame）**。

同一段 18 nt 的示例 mRNA：

`5′-AUG GCA UUC GGU ACC UAA-3′`

从第 1 位开始读：

`AUG | GCA | UUC | GGU | ACC | UAA` → Met–Ala–Phe–Gly–Thr–Stop

从第 2 位开始读：

`UGG | CAU | UCG | GUA | CCU | AA` → Trp–His–Ser–Val–Pro…（末尾不足三个碱基）

从第 3 位开始读：

`GGC | AUU | CGG | UAC | CUA | A` → Gly–Ile–Arg–Tyr–Leu…（末尾不足三个碱基）

<figure class="article-figure">
  <img src="/images/codon/fig-04-reading-frame.png" alt="概念图：同一段 18 nt mRNA 按三个起点分组，读框 +1 得到 Met-Ala-Phe-Gly-Thr-Stop，读框 +2 和 +3 得到完全不同的氨基酸序列；下方展示插入一个碱基后读框改变" />
  <figcaption><strong>图 4</strong> 同一段示例 mRNA 按三个起点分组。只有从第 1 位 AUG 开始的读框给出完整的 Met–Ala–Phe–Gly–Thr–Stop；插入一个碱基后，后面的三联体全部重排。读框不是整条 RNA 唯一的属性，而是每个翻译事件由起点决定的属性。</figcaption>
</figure>

### 起始密码子决定读框

真核细胞通常从 5′ 端开始扫描，找到合适的 AUG 后起始；细菌则常通过 Shine–Dalgarno 序列把起始密码子定位到核糖体上。起点一旦确定，后面的分组就固定了。

这意味着：

- **同一个 mRNA 可以有多个起始位点**，产生不同的蛋白（尤其在病毒和细菌中）。
- **一个 mRNA 的“读框”不是全局唯一的**，而是相对于每个起始事件而言。
- **ORF（开放阅读框）** 是同一读框内从起始密码子到终止密码子的一段序列。ORF 预测只说明“这段序列有潜力”，不等于细胞一定翻译它。

### 移码：插入或缺失不是 3 的倍数

如果在序列中插入一个碱基，插入点之后的所有三联体都会重排：

`AUG GCA UUC` → `AUG AGC AUU`

Met–Ala–Phe → Met–Ser–Ile …

这种改变叫**移码（frameshift）**。移码突变常常让下游提前遇到终止密码子，得到截短的蛋白；也可能产生一段完全不同的氨基酸序列。反过来，三个碱基的插入或缺失不会改变读框，只会增加或减少一个氨基酸（如果不考虑边界和剪接）。

### 同义、错义、无义、移码

| 变异类型 | 对密码子的影响 | 对蛋白质的常见影响 |
|---|---|---|
| 同义突变 | 密码子变，氨基酸不变 | 蛋白序列通常不变；mRNA 层面可能变 |
| 错义突变 | 一个氨基酸换成另一个 | 可能影响结构、活性或稳定性 |
| 无义突变 | 变成终止密码子 | 蛋白截短，常伴随功能丧失 |
| 移码突变 | 插入/缺失非 3 的倍数 | 下游读框全变，常提前终止 |

这张表也解释了为什么“同义突变无害”是过度简化：它只保证氨基酸序列不变，不保证 mRNA 的寿命、剪接和翻译效率不变。

## 5. 密码子优化：改的是 DNA，不是蛋白质

现在回到基因工程。假设你要让大肠杆菌生产一种人类蛋白。人类基因的密码子使用偏好与大肠杆菌不同；同一个氨基酸，人类基因可能常用 A，而大肠杆菌更常用 B。于是有了**密码子优化（codon optimization）**：

> 在不改变目标蛋白质氨基酸序列的前提下，把编码区的同义密码子替换成更适合宿主表达的版本。

<figure class="article-figure">
  <img src="/images/codon/fig-05-codon-optimization.png" alt="概念图：同一段 Ala-Ala-Gly-Leu 蛋白，原始 DNA 与优化 DNA 的密码子不同但氨基酸相同；下方列出翻译速度、mRNA 稳定性、折叠路径、合成与克隆四个可能被改变的因素" />
  <figcaption><strong>图 5</strong> 密码子优化的核心是保持氨基酸序列不变，替换同义密码子；但 mRNA 结构、GC、tRNA 池和调控元件都会改变结果，因此优化序列只是候选，不是结论。</figcaption>
</figure>

### 优化器通常在看什么

一个密码子优化算法通常会同时考虑：

- **宿主 tRNA 池**：把稀有密码子换成宿主更常用的同义密码子，减少翻译停顿；
- **GC 含量**：过高或过低都会影响基因合成、转录和 mRNA 二级结构；
- **mRNA 结构**：5′ 端或起始密码子附近形成强二级结构，会妨碍翻译起始；
- **重复序列与元件**：串联重复、隐蔽剪接位点、意外的调控序列，可能影响稳定性或表达；
- **限制性位点**：为后续克隆保留或删除某些位点；
- **读框与边界**：优化不能破坏起始密码子、终止密码子、标签和读框。

### 它不能保证什么

密码子优化最容易被误解的一点，是把它当成“提高表达量”的开关。实际上：

- **CAI 上升 ≠ 表达量上升。** CAI 只是与参考基因的用法相似度，不包含 mRNA 结构、tRNA 修饰、翻译起始等变量。
- **稀有密码子不一定有害。** 有些稀有密码子或密码子对会减慢翻译，给新生肽链留出共翻译折叠的时间；把它们全部换成“最快”的密码子，未必得到更多可溶、有活性的蛋白。
- **同一蛋白在不同宿主中最优序列不同。** 在大肠杆菌里优化得好的序列，放到酵母、昆虫细胞或 CHO 细胞里不一定最优。
- **同义改变可能引入新的调控元件。** 在真核宿主中，隐蔽剪接位点、poly(A) 信号、miRNA 结合位点都可能被无意中创建或破坏。
- **优化器可能改变边界。** 如果优化范围包括了标签、信号肽或克隆接头，氨基酸序列或读框可能被改掉；构建后必须测序确认。

这些限制并不意味着密码子优化没用。它在许多异源表达项目里确实能提高产量，尤其是当原基因含有大量宿主稀有密码子时。但它是一个**假设生成器**：你提出“换一套密码子会更好”，然后用实验验证，而不是把算法输出当成结论。

### 同一套密码，换一个宿主也能读

<figure class="article-figure">
  <img src="/images/codon/photo-01-pglo-uv.jpg" alt="实景图：紫外灯下的大肠杆菌培养皿，转化了 pGLO 质粒的菌落发出绿色荧光，背景为蓝紫色紫外光" />
  <figcaption><strong>图 6 · 实景</strong> 紫外灯下，转化了 pGLO 的大肠杆菌菌落在发光。pGLO 携带来自水母的绿色荧光蛋白基因；大肠杆菌用标准遗传密码把它转译成会发光的蛋白。照片是教学实验实景，不是本文的优化实验；它说明的是跨物种的可读性，不是优化效果。来源：<a href="https://commons.wikimedia.org/wiki/File:E._coli_that_has_been_transformed_with_pGlo_under_UV_light.jpg">Joaquin D Taylor</a> / Wikimedia Commons，CC BY 4.0。</figcaption>
</figure>

这张照片值得放在这里，是因为它把“密码子是接口”这件事变得可见：一个来自水母的基因，放进大肠杆菌，后者仍然能按三个碱基一组去读，并制造出有功能的蛋白。遗传密码的兼容性，是异源表达能成立的前提。

但“能读”不等于“读得高效”。同一个基因在不同宿主里，tRNA 池不同、密码子偏好不同、mRNA 加工方式不同，表达量可能差很多。这正是密码子优化要解决的问题，也是它不能保证结果的原因。

### 从优化到验证

一个完整的流程至少包括：

1. **设计**：保留正确的 ORF、起始/终止密码子、标签和克隆位点；在不改变氨基酸序列的前提下替换同义密码子。
2. **合成与克隆**：把优化序列合成出来，装进合适的[载体](/knowledge/biotechnology/vector/)；如果是定向克隆，还要检查两端的[酶切位点](/knowledge/biotechnology/restriction-enzyme/)和[插入片段](/knowledge/biotechnology/insert/)的方向。
3. **测序确认**：用 [Sanger 测序](/knowledge/sequencing/sanger-sequencing/)或 NGS 确认构建序列，尤其是接缝、读框和标签边界。
4. **表达与定量**：用 SDS-PAGE、Western blot 或活性测定比较优化前后的产量和可溶性；不要只看菌体量或荧光强度。
5. **回头解释**：如果优化失败，优先检查 mRNA 结构、起始区域、稀有密码子簇、标签和折叠，而不是继续盲目换密码子。

## 6. 常见误区

1. **“密码子在 DNA 上。”** 严格说，密码子是 mRNA 上的三联体；DNA 编码链上有对应的三联体，但翻译机器读的是 mRNA。
2. **“一种氨基酸只有一个密码子。”** 标准密码表中，除 Met 和 Trp 外，多数氨基酸有多个同义密码子；Leu、Ser、Arg 各有 6 个。
3. **“同义突变一定没有影响。”** 蛋白质序列可能不变，但 mRNA 稳定性、剪接、翻译速度和折叠都可能改变。
4. **“密码子优化一定能提高表达量。”** 它提高的是概率，不是保证；CAI 只是指标之一。
5. **“稀有密码子都是坏的。”** 稀有密码子可能调节翻译速度，影响共翻译折叠；是否有利取决于位置、数量和宿主。
6. **“有 AUG 就能翻译。”** 起始还取决于上下文、起始 tRNA、mRNA 结构和宿主因子。
7. **“终止密码子编码空氨基酸。”** 终止密码子被释放因子识别，触发肽链释放，不携带氨基酸。
8. **“遗传密码完全通用。”** 标准密码表适用范围很广，但线粒体、纤毛虫和少数细菌有变体；使用软件翻译时先确认密码表。

## 7. 一张检查表

| 检查项 | 通过标准 |
|---|---|
| 读框 | 从起始密码子开始，到终止密码子结束，编码区长度是 3 的倍数 |
| 起始上下文 | AUG 附近的序列、5′ UTR 结构、宿主起始机制都被考虑 |
| 密码子偏好 | 没有明显的宿主稀有密码子簇；CAI 只作为参考，不作为唯一目标 |
| mRNA 结构 | 5′ 端和起始密码子附近没有过强的二级结构 |
| GC 与重复 | GC 含量在宿主可接受范围；没有不必要的串联重复 |
| 调控元件 | 没有意外创建的剪接位点、poly(A) 信号或 miRNA 位点（真核宿主） |
| 克隆边界 | 限制性位点、标签、读框和接缝序列都保留正确 |
| 验证 | 测序确认构建；SDS-PAGE/Western/活性测定确认表达与功能 |

## 8. 相关概念

词典速查：[质粒](/glossary/plasmid/)、[载体](/glossary/vector/)、[插入片段](/glossary/insert/)、[酶切位点](/glossary/restriction-site/)、[黏性末端](/glossary/sticky-end/)。

- [Vector（载体）：不是装基因的容器，而是一份可执行的复制契约](/knowledge/biotechnology/vector/)——密码子优化后的基因最终要装进载体，复制、筛选和表达缺一不可。
- [Insert（插入片段）：从序列到重组质粒](/knowledge/biotechnology/insert/)——插入片段的设计、接头、读框与验证。
- [MCS（多克隆位点）](/knowledge/biotechnology/mcs/)——插入位点、读框和表达载体的边界。
- [限制性内切酶与酶切位点](/knowledge/biotechnology/restriction-enzyme/)——优化序列时保留或删除位点，都离不开这套语言。
- [5′ RE 与 3′ RE：定向克隆里两端位点的分工](/knowledge/biotechnology/directional-cloning/)——方向正确，读框才有可能正确。
- [Genome（基因组）](/knowledge/molecular-biology/genome/)——从基因组到基因，再到编码区。
- [Sanger 测序原理](/knowledge/sequencing/sanger-sequencing/)——确认优化序列和构建接缝的最后一关。

## 9. 参考资料

1. Crick FHC, Barnett L, Brenner S, Watts-Tobin RJ. General nature of the genetic code for proteins. *Nature* 192:1227–1232 (1961). [doi:10.1038/1921227a0](https://doi.org/10.1038/1921227a0)
2. Nirenberg MW, Matthaei JH. The dependence of cell-free protein synthesis in *E. coli* upon naturally occurring or synthetic polyribonucleotides. *PNAS* 47:1588–1602 (1961). [doi:10.1073/pnas.47.10.1588](https://doi.org/10.1073/pnas.47.10.1588)
3. Crick FHC. Codon—anticodon pairing: the wobble hypothesis. *Journal of Molecular Biology* 19:548–555 (1966). [doi:10.1016/S0022-2836(66)80022-0](https://doi.org/10.1016/S0022-2836(66)80022-0)
4. Ikemura T. Codon usage and tRNA content in unicellular and multicellular organisms. *Molecular Biology and Evolution* 2:13–34 (1985). [doi:10.1093/oxfordjournals.molbev.a040335](https://doi.org/10.1093/oxfordjournals.molbev.a040335)
5. Sharp PM, Li WH. The codon adaptation index—a measure of directional synonymous codon usage bias, and its potential applications. *Nucleic Acids Research* 15:1281–1295 (1987). [doi:10.1093/nar/15.3.1281](https://doi.org/10.1093/nar/15.3.1281)
6. Kozak M. Point mutations define a sequence flanking the AUG initiator codon that modulates translation by eukaryotic ribosomes. *Cell* 44:283–292 (1986). [doi:10.1016/0092-8674(86)90762-2](https://doi.org/10.1016/0092-8674(86)90762-2)
7. Plotkin JB, Kudla G. Synonymous but not the same: the causes and consequences of codon bias. *Nature Reviews Genetics* 12:32–42 (2011). [doi:10.1038/nrg2899](https://doi.org/10.1038/nrg2899)
8. Hanson G, Coller J. Codon optimality, bias and usage in translation and mRNA decay. *Nature Reviews Molecular Cell Biology* 19:20–30 (2018). [doi:10.1038/nrm.2017.91](https://doi.org/10.1038/nrm.2017.91)
9. Mauro VP, Chappell SA. A critical analysis of codon optimization in human therapeutics. *Trends in Molecular Medicine* 20:604–613 (2014). [doi:10.1016/j.molmed.2014.09.003](https://doi.org/10.1016/j.molmed.2014.09.003)
10. Ambrogelly A, Palioura S, Söll D. Natural expansion of the genetic code. *Nature Chemical Biology* 3:29–35 (2007). [doi:10.1038/nchembio847](https://doi.org/10.1038/nchembio847)
11. NCBI. The genetic codes. <https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi>
12. Green MR, Sambrook J. *Molecular Cloning: A Laboratory Manual*（第 4 版）. Cold Spring Harbor Laboratory Press, 2012. 密码子使用、异源表达与蛋白验证的标准参考。

**图片说明**：图 1 至图 5 由 BioKnowledge 用脚本绘制（`scripts/figures_codon.py`），密码表按 NCBI 标准遗传密码表 1 绘制；图 6 为 Wikimedia Commons 实景照片，依 CC BY 4.0 使用并署名。图中的序列为教学示例，示意图不按真实比例；概率与家族计数只适用于标准遗传密码。

> 本文是教学示例，不是实验室 SOP。密码子优化、基因合成、克隆和表达的具体参数，请以所用宿主、载体、试剂盒和供应商说明书为准。
