---
title: "Insert（插入片段）：从序列到重组质粒"
description: "Insert 不是一种特殊的 DNA，而是目标片段在克隆中的角色。用 GFP 例子走完设计、酶切、连接、转化、蓝白斑筛选与测序验证，理解方向、读框和对照为什么决定成败。"
category: "生物技术"
categorySlug: "biotechnology"
tags: ["Insert", "插入片段", "分子克隆", "定向克隆", "蓝白斑筛选", "GFP"]
date: "2026-12-01T11:24:55+08:00"
author: "BioKnowledge"
featured: true
draft: false
---

“把这个 insert 克隆进去。”这句话在实验室里几乎每天都会出现。但 Insert 不是某种特定的 DNA 分子，而是某一段 DNA 在这项构建任务里的角色：它要被送进载体。

客户发来一段 GFP 序列，希望把它放进质粒。这段序列在文件里是目标基因（gene of interest，GOI），在 PCR 管里是扩增产物，在连接反应里是插入片段，连接完成后又成为重组质粒的一部分。名称变了，DNA 没有变。

把“角色”和“分子类型”分开，后面的设计、筛选和排错才不会互相打架。

## 1. Insert 是角色，不是分子类型

本文给 Insert 的定义是：

> 在一次克隆构建中，被设计为插入载体内部的那一段 DNA，就是 Insert。它通常两端带有与载体匹配的接头，但接头不是定义的一部分。

这个定义有两个直接推论。

第一，Insert 不限定来源。它可以是 PCR 产物、人工合成双链 DNA、cDNA、开放阅读框（open reading frame，ORF）、全长基因、突变体，也可以是一段只保留某个结构域的基因片段。

第二，Insert 不必等于 GOI。它可以把启动子、核糖体结合位点（ribosome binding site，RBS）、标签、连接序列一起带进去；也可以只是 GOI 的一部分。判断一段 DNA 是不是 Insert，只看它在这项构建里是否被设计为插入载体，而不看它是不是“天然的基因”。

<figure class="article-figure">
  <img src="/images/insert/fig-01-role-of-insert.png" alt="Insert 是一段两端带有限制性内切酶位点的 GFP ORF，与 pUC19 载体连接后形成约 3.3 kb 的重组质粒；下方把 GOI、Insert 和 Clone 分为生物学、构建和实验三个层次" />
  <figcaption><strong>图 1</strong> 同一段 DNA 有三层身份：GOI 回答“研究什么”，Insert 回答“这次放哪一段”，Clone 回答“最后拿到哪一个”。Insert 是构建层的角色，不是一种新的分子类型。</figcaption>
</figure>

| 层次 | 这段 DNA 被叫作 | 要回答的问题 |
|---|---|---|
| 序列层 | GOI、ORF、基因片段 | 生物学上关心哪一段序列 |
| 构建层 | Insert、插入片段 | 这次要把哪一段放进载体 |
| 实验层 | 重组质粒、克隆 | 最后拿到的是哪一个菌落或哪一管 DNA |

## 2. Insert、Vector、GOI 不是同一层级

这几个词经常被并列使用，但它们回答的不是同一个问题。

| 术语 | 英文 | 回答的问题 | 本文例子 |
|---|---|---|---|
| 插入片段 | Insert | 这次要放进去哪一段 DNA | 带 EcoRI/HindIII 接头的 GFP ORF |
| 载体 | Vector | 用什么 DNA 承载、复制和筛选 | pUC19 质粒 |
| 目的基因 | Gene of interest，GOI | 生物学上真正关心哪个基因 | GFP |
| 重组质粒 | Recombinant plasmid | 连接后得到什么分子 | pUC19-GFP |
| 克隆 | Clone | 挑到的是哪一个单菌落 | 某一块白斑对应的菌株 |

载体不是“一个空圆圈”，它至少要提供三件事：能在宿主里复制的复制起点（origin of replication，ori）、能把带质粒的细胞选出来的选择标记，以及供外源 DNA 插入的克隆位点。表达载体还会额外提供启动子、RBS、终止子等元件。

| 载体元件 | 作用 | pUC19 里的例子 |
|---|---|---|
| 复制起点 ori | 在宿主细胞里复制质粒 | pMB1（ColE1 型）ori |
| 选择标记 | 只让含质粒的细胞生长 | `bla`，氨苄青霉素抗性 |
| 多克隆位点 MCS | 提供插入点 | EcoRI 到 HindIII 之间的一段多克隆位点 |
| 启动子 | 驱动插入片段转录 | `lac` 启动子 |
| `lacZα` | 蓝白斑筛选的报告基因 | MCS 位于 `lacZα` 内部 |

> pUC19 是克隆载体，不是高产表达载体。它的 `lac` 启动子有可能驱动 GFP 少量表达，但 pUC19 并不是为高产表达设计的；实际表达水平要单独验证。“克隆正确”和“蛋白表达成功”是两个问题，本文的例子只把 pUC19 当作承载和筛选工具。

## 3. 一条 Insert 的结构：从 5′ 到 3′

DNA 是双链、反向平行的。说 Insert 的 5′ 端和 3′ 端，默认指编码链（sense strand）的 5′→3′ 方向；另一条链按相反方向读。写构建图时先把这条链定下来，后面的位点、读框和引物才不会互相打架。

一条典型的克隆用 Insert 可以写成：

```text
5′—[接头 1]—[间隔/调控元件]—[ATG]—[目标 ORF]—[标签?]—[终止]—[接头 2]—3′
```

<figure class="article-figure">
  <img src="/images/insert/fig-02-design-blueprint.png" alt="Insert 的 5′ 到 3′ 设计蓝图，从 EcoRI 接头、间隔、ATG、GFP ORF、可选标签、TAA 终止密码子到 HindIII 接头，并列出每个元件的设计要点" />
  <figcaption><strong>图 2</strong> 一条 Insert 的 5′→3′ 蓝图。编号 1–7 对应七个设计检查点；标签是可选项，做 C 端标签时必须先去掉原来的终止密码子。</figcaption>
</figure>

| 设计项 | 要确认什么 | 错了会怎样 |
|---|---|---|
| 5′ 接头 | 与载体一端匹配；酶切后突出端互补 | 连不上，或只能走平末端/其他方案 |
| 3′ 接头 | 与 5′ 接头不同；与载体另一端匹配 | 方向失控，载体自连背景升高 |
| 内部位点 | Insert 内部没有所用酶的识别位点 | 片段被切碎，回收不到完整产物 |
| 读框 | 表达或加标签时，ATG 与载体读框一致 | 表达截短、移码或标签不翻译 |
| 起始/终止 | 是否需要自带 ATG；终止密码子位置 | 不表达，或蛋白多出/缺少一段 |
| 间隔/RBS | 按宿主选择 RBS（细菌）或 Kozak（真核） | 转录有，但翻译效率很低 |

接头不一定非得是酶切位点。Gibson 组装用同源臂，Golden Gate 用 IIS 型酶切出的自定义突出端，Gateway 用 `attB`/`attP` 重组位点。本文用 EcoRI/HindIII 走一遍，是因为它把“末端互补”这件事显示得最清楚。

## 4. 方向：单酶切给两种答案，双酶切给一种

环状载体用一个酶切开，会得到两个相同的末端。Insert 两端也是同一个酶切位点时，它可以正着进，也可以反着进。两种产物都闭合、都带抗性、都能长成菌落；蓝白斑只能告诉你“lacZα 可能被破坏了”，不能告诉你方向。

<figure class="article-figure">
  <img src="/images/insert/fig-03-orientation.png" alt="单酶切时 Insert 可以正向或反向进入载体，产生两种重组质粒；双酶切时 EcoRI 与 HindIII 末端不互补，只能产生一种方向" />
  <figcaption><strong>图 3</strong> 单酶切（左）留下两个相同的 EcoRI 末端，Insert 有两种进法；双酶切（右）用 EcoRI 和 HindIII 两个不同末端把方向锁死。绿色和琥珀色弧线代表两种方向的 Insert。</figcaption>
</figure>

| 方案 | 末端 | 产物方向 | 主要代价 |
|---|---|---|---|
| 单酶切 | 两端相同、可互补 | 两种方向 | 需要额外做方向鉴定；载体自连背景高 |
| 双酶切 | 两端不同、不互补 | 一种方向 | 两种酶要能同时工作；Insert 内部不能有这两位点 |
| 同尾酶 | 切出相同突出端 | 仍可能两种方向 | 接合处常丢失原识别位点，不能当真正的定向克隆 |

同尾酶要特别小心。BamHI、BglII、Sau3AI 都留下 5′-`GATC`，末端能接上；但接合处的序列通常不再是其中任何一把酶的完整识别位点。用两个同尾酶并不等于“定向克隆”——两端仍然兼容，方向依然可能反。

双酶切也不是绝对保险。如果其中一把酶没切完、被甲基化阻断，或者出现星号活性，载体可能只被切了一刀；定向优势消失，自连背景升高。所以方向最终要靠证据确认：

- **不对称酶切**：选一对在重组质粒上位置不对称的酶，看片段大小是否符合预期方向。
- **菌落 PCR**：一个引物落在载体上，另一个落在 Insert 内部；只有方向正确时才会出带。
- **接缝测序**：用载体上的通用引物读 5′ 和 3′ 接缝，直接看序列和方向。

更完整的载体设计、cDNA 文库和方向验证方案，见 [5′ RE 与 3′ RE：定向克隆里两端位点的分工](/knowledge/biotechnology/directional-cloning/)。

## 5. 完整例子：把 717 bp 的 GFP ORF 放进 pUC19

下面用一条具体的 GFP ORF 走完流程。数值取自 pUC19（NCBI 登录号 M77789.1）和 *Aequorea victoria* GFP mRNA（M62653.1）的参考序列；实际构建前仍要用自己实验室的载体图谱和测序结果核对。pUC19 的元件清单与属性表见术语卡：[pUC19](/glossary/puc19/)。

| 角色 | 本示例的设定 |
|---|---|
| Insert | GFP ORF 717 bp（含终止密码子）；5′ EcoRI，3′ HindIII |
| Vector | pUC19，2 686 bp；AmpR；`lacZα`；MCS |
| Host | *E. coli* DH5α（`lacZΔM15`） |
| Plate | LB + 氨苄青霉素 + X-gal + IPTG |
| 预期大小 | 载体骨架 2 629 bp；重组质粒 3 346 bp（约 3.3 kb） |

pUC19 的 EcoRI 与 HindIII 位点之间只有 57 bp。双酶切会把这段小片段切掉，留下 2 629 bp 的骨架；Insert 连进去后，重组质粒为 2 629 + 717 = 3 346 bp。

<figure class="article-figure">
  <img src="/images/insert/fig-04-workflow.png" alt="Insert 克隆的六个节点：设计、准备片段、连接、转化、初筛、验证，每个节点列出操作、产出和判断点" />
  <figcaption><strong>图 4</strong> 从序列到证据的六个节点。第 3 步到第 4 步之间是“连接产物进入细胞”的转换；第 5 步的白斑只是候选，第 6 步的测序才是序列层面的确认。</figcaption>
</figure>

### 5.1 设计：先把序列和接头写对

教学目标序列可以写成：

```text
5′-GAATTC ATG GTG AGC AAG GGC GAG GAG ... TAA AAGCTT-3′
   EcoRI  ↑                                  ↑      ↑
          ATG                                TAA    HindIII
```

空格只用于阅读，真实序列是连续的。EcoRI 位点后紧接 ATG，HindIII 位点前是 TAA。先做四个检查：

1. **内部位点**：用 SnapGene、NEBcutter 或类似工具查 EcoRI、HindIII。本文这条 GFP ORF 没有这两个位点；换一个基因必须重新查。
2. **读框**：如果只是克隆和筛选，读框不影响白斑；如果要做 GFP 表达或加标签，必须从 ATG 开始算，确保落在载体的正确读框里。
3. **终止**：保留 TAA。若加 C 端 6×His，先去掉 TAA，把标签接在框内，再加新的终止密码子；否则标签不会被翻译。
4. **引物**：5′ 端要加保护碱基和酶位点。只写 `GAATTC` 往往切不动，通常要在前面留 4–6 nt，具体以酶供应商的切割效率表为准。

### 5.2 准备片段：PCR、酶切、胶回收

以 cDNA 或模板质粒做 PCR，正向引物 5′ 带 EcoRI 位点，反向引物 5′ 带 HindIII 位点。PCR 产物和 pUC19 分别做 EcoRI/HindIII 双酶切，按供应商推荐的缓冲液和温度反应。

跑胶时会看到：

- Insert 约 0.72 kb；
- 载体骨架约 2.6 kb；
- pUC19 两个位点之间的 57 bp 小片段通常跑出胶外，不需要回收。

切胶回收 Insert 和载体骨架。胶回收不只是换缓冲液，也去掉切下来的小片段、酶和盐；这些东西带进连接反应会明显降低效率。

### 5.3 连接：让末端对上，再让连接酶封口

取回收后的载体和 Insert，按插入:载体摩尔比约 3:1 混合，加 T4 DNA 连接酶，按说明书在 16°C 过夜或室温短时反应。同时做两个对照：

- **只加载体**：看载体的自连背景；
- **不加 Insert**：看连接体系本身有没有问题。

双酶切载体两端不兼容，自连背景通常比单酶切低，所以一般不必去磷酸化；单酶切才常需要 CIP 或 SAP。连接酶只负责补磷酸二酯键，它不会判断方向，也不会纠正不匹配的末端。方向在酶切那一刻已经决定。

### 5.4 转化：抗生素只选“有质粒”，蓝白斑才选“有插入”

取连接产物转化 DH5α。化学转化可参考：冰上 30 min，42°C 45 s，冰上 2 min，加 SOC 后 37°C 复苏约 1 h；具体时间和温度按感受态细胞说明书执行。

涂 LB + 氨苄青霉素 + X-gal + IPTG，37°C 过夜。蓝白斑的原理是：

- pUC19 的 `lacZα` 与 DH5α 的 `lacZΔM15` 互补，产生有活性的 β-半乳糖苷酶；
- X-gal 被 β-半乳糖苷酶切开后生成蓝色产物；
- Insert 进入 MCS，`lacZα` 被破坏，α-互补消失，菌落呈白色。

所以，蓝斑通常意味着空载体（或 `lacZα` 未被破坏），白斑是候选重组克隆。**抗生素只证明菌里有质粒，不证明质粒里有 Insert。**

<figure class="article-figure">
  <img src="/images/insert/photo-01-blue-white.jpg" alt="蓝白斑筛选平板实景：深蓝色菌落与白色菌落混布在琼脂平板上，蓝斑通常含完整 lacZα 的空载体，白斑为候选重组克隆" />
  <figcaption><strong>图 5 · 实景</strong> 蓝白斑筛选平板。蓝色菌落通常含空载体，白色菌落是 <code>lacZα</code> 被插入破坏的候选重组克隆。白斑也可能是假阳性，仍需 PCR 和测序确认。照片为实景示例，不是本文示例实验的原始平板；来源：<a href="https://commons.wikimedia.org/wiki/File:Blue-white_test.jpg">Stefan Walkowski / Wikimedia Commons</a>，CC BY-SA 4.0。</figcaption>
</figure>

### 5.5 初筛：白斑只是候选，先看大小

挑白斑做菌落 PCR。pUC19 的 MCS 两侧有 M13 引物位点，可以用 M13F/M13R；空载体给一条小带，带 717 bp 插入的克隆会给一条明显更大的带（约 0.7–0.9 kb，具体以引物位置为准）。PCR 时同时做不加模板的阴性对照，排除试剂或气溶胶污染。

也可以小量摇菌、提质粒，用 EcoRI/HindIII 双酶切：重组质粒应释放约 0.72 kb 的 Insert；空载体只给约 2.6 kb 的骨架带。

<figure class="article-figure">
  <img src="/images/insert/photo-02-gel.jpg" alt="琼脂糖凝胶电泳实景：紫外光下橙红色 DNA 条带，最左侧为分子量标记，其余泳道显示不同大小的质粒或酶切片段" />
  <figcaption><strong>图 6 · 实景</strong> 琼脂糖凝胶在紫外透射仪下的真实条带。最左侧是分子量标记；泳道中的亮带是 DNA 与核酸染料形成的复合物。判断重组要看条带的数量和位置，而不是“有没有带”。照片为实景示例，不是本文示例实验的凝胶；来源：<a href="https://commons.wikimedia.org/wiki/File:GelDoc_DNA_gel_electrophoresis_photograph_stained_with_ethidium_bromide_04.jpg">Sgroey / Wikimedia Commons</a>，CC BY-SA 4.0。</figcaption>
</figure>

如果条带大小不对，先别急着测序。回头查三件事：酶切是否完全、胶回收是否拿到正确片段、连接比例是否合适。很多时候问题不在“Insert 设计”，而在某一步的回收或对照。

### 5.6 验证：测序要读接缝，不只读 Insert

挑 2–3 个 PCR 和酶切都正确的候选，用 M13F/M13R 或 Insert 内部引物做 Sanger 测序。至少覆盖三个区域：5′ 接缝、Insert 内部、3′ 接缝。

要确认的不是“Insert 和参考序列一样”这一件事，而是：

- **方向**：Insert 的 5′ 端是否接在载体的预期一侧；
- **读框**：ATG 是否落在启动子下游的正确读框；
- **终止**：终止密码子位置是否正确；
- **接缝**：酶切位点是否完整，有没有多出或缺失碱基；
- **内部**：PCR 或合成有没有引入突变。

全部通过后，再保存甘油菌。若测序正确但蛋白不表达，问题已经不在克隆，而在启动子、RBS、密码子、折叠或宿主——这是下一层实验。

| 观察 | 更可能的解释 | 下一步 |
|---|---|---|
| 蓝斑 | 空载体，`lacZα` 完整 | 弃掉，或留作对照 |
| 白斑，菌落 PCR 有插入大小带 | 候选重组克隆 | 测序 5′ 和 3′ 接缝 |
| 白斑，菌落 PCR 无带 | 假阳性、质粒丢失、引物或模板问题 | 重挑克隆，换引物，加阳性对照 |
| 白斑，PCR 有带但测序有突变 | PCR 错配或合成错误 | 换一个克隆，或重新扩增 |
| 测序正确但不表达 | 表达元件、宿主、折叠或毒性问题 | 换表达载体或表达条件 |

## 6. Insert 的常见类型

| 类型 | 典型来源 | 设计时最该关注什么 |
|---|---|---|
| PCR 产物 | 模板 DNA + 引物 | 引物特异性、5′ 接头、聚合酶保真度 |
| 人工合成双链 DNA | 商业合成 | 序列准确性、复杂度、是否需要密码子优化 |
| cDNA | RNA 反转录 | ORF 完整性、反转录酶的错误率 |
| ORF | 克隆或合成 | 起始/终止密码子、读框、标签位置 |
| 全长基因 | 基因组或 cDNA 文库 | 是否含内含子、片段大小、内部酶切位点 |
| 突变体/文库 | 定点突变、易错 PCR、文库 | 突变位置、多样性、筛选方案 |
| 带标签或同源臂的片段 | 融合 PCR、合成 | 标签读框、同源臂长度、连接方式 |

Insert 也不是越大越好。很多实验只需要一个结构域、一个启动子或一段调控序列；把不必要的序列带进去，只会增加构建难度和后续解释的负担。大片段（例如几十 kb）还需要低拷贝载体、BAC 或不同的组装策略，不能直接套用本文的小质粒流程。

## 7. 常见误区

1. **“Insert 是一种特殊的 DNA。”** Insert 是角色名。PCR 产物、合成片段、cDNA 都可以在某个构建里成为 Insert。
2. **“Insert 必须等于 GOI。”** 不一定。Insert 可以只包含 GOI 的一个片段，也可以额外带启动子、RBS、标签或同源臂。
3. **“有菌落就是克隆成功。”** 抗生素只选择“有质粒”的细胞；空载体也能长。
4. **“白斑一定是重组。”** 白斑只说明 `lacZα` 可能被破坏，假阳性并不罕见。
5. **“双酶切一定定向。”** 只有两个酶都切、末端确实不互补时才定向；部分酶切或星号活性会让它退化成单酶切。
6. **“测序只测 Insert 就够。”** 接缝、方向、读框和载体连接处同样要读；只测 Insert 内部会漏掉最关键的连接信息。
7. **“读框只影响表达，不影响克隆。”** 如果只做克隆和测序，读框确实不决定白斑；但一旦要表达或加标签，读框就是硬约束。

## 8. 一张检查表

| 检查项 | 通过标准 |
|---|---|
| 实验目的 | 明确是克隆、表达还是测序；不同目的对载体和读框要求不同 |
| 载体 | ori、选择标记、MCS、启动子、拷贝数都适合宿主和片段大小 |
| Insert 边界 | 5′/3′ 端定义清楚，和参考序列一致 |
| 内部位点 | 所用酶在 Insert 内部没有识别位点 |
| 接头 | 两端不同、与载体互补；引物 5′ 端有保护碱基 |
| 读框/标签 | ATG、终止密码子和标签在同一读框内 |
| 对照 | 只加载体、不加 Insert、不加模板的对照都设置 |
| 验证 | 菌落 PCR 引物、酶切方案、接缝测序引物提前设计 |

## 9. 相关概念

- [限制性内切酶与酶切位点](/knowledge/biotechnology/restriction-enzyme/)——识别序列、切口位置和末端形态，是理解接头的基础。
- [PCR：聚合酶链式反应](/knowledge/biotechnology/pcr/)——扩增 Insert、加接头和引入突变都从这里开始。
- [Sanger 测序原理](/knowledge/sequencing/sanger-sequencing/)——读取接缝、确认方向和序列的标准手段。
- [5′ RE 与 3′ RE：定向克隆里两端位点的分工](/knowledge/biotechnology/directional-cloning/)——把方向问题展开到载体设计、cDNA 文库和验证方案。
- 延伸阅读方向：Gibson Assembly、Golden Gate、Gateway 克隆、TA 克隆、同源重组。

## 10. 参考资料

1. Green MR, Sambrook J. *Molecular Cloning: A Laboratory Manual*（第 4 版）. Cold Spring Harbor Laboratory Press, 2012. 克隆设计、酶切、连接与转化的标准参考。
2. Yanisch-Perron C, Vieira J, Messing J. Improved M13 phage cloning vectors and host strains: nucleotide sequences of the M13mp18 and pUC19 vectors. *Gene* 33(1):103–119 (1985). [doi:10.1016/0378-1119(85)90120-9](https://doi.org/10.1016/0378-1119(85)90120-9)
3. Tsien RY. The green fluorescent protein. *Annual Review of Biochemistry* 67:509–544 (1998). [doi:10.1146/annurev.biochem.67.1.509](https://doi.org/10.1146/annurev.biochem.67.1.509)
4. NCBI 参考序列：[pUC19, M77789.1](https://www.ncbi.nlm.nih.gov/nuccore/M77789.1)；[*Aequorea victoria* GFP mRNA, M62653.1](https://www.ncbi.nlm.nih.gov/nuccore/M62653.1)。本文的 2 686 bp、57 bp 和 717 bp 均来自这两条序列的核对。
5. Monroe MR. Plasmids 101: What is a plasmid? Addgene Blog, 2020. <https://blog.addgene.org/plasmids-101-what-is-a-plasmid>
6. Science Learning Hub. How to add foreign DNA to bacteria. <https://www.sciencelearn.org.nz/resources/527-how-to-add-foreign-dna-to-bacteria>
7. 图片：图 1–4 由 BioKnowledge 绘制；图 5 来自 [Stefan Walkowski / Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Blue-white_test.jpg)，CC BY-SA 4.0；图 6 来自 [Sgroey / Wikimedia Commons](https://commons.wikimedia.org/wiki/File:GelDoc_DNA_gel_electrophoresis_photograph_stained_with_ethidium_bromide_04.jpg)，CC BY-SA 4.0。许可证：<https://creativecommons.org/licenses/by-sa/4.0/>。两张照片为网页显示做了缩放和轻微对比度调整，均是实景示例，不是本文示例实验的原始数据。

> 本文是教学示例，不是实验室 SOP。酶切、连接、转化和筛选的具体参数，请以所用酶、感受态细胞和载体的供应商说明书为准；涉及抗生素、核酸染料和紫外光时，按实验室生物安全与化学品规范操作。
