# 内容编写规范

## 文件命名

使用小写英文 kebab-case：
- `restriction-enzyme.md`
- `sanger-sequencing.md`
- `dna-replication.md`

## Frontmatter

```yaml
---
title: "限制性内切酶与酶切位点"
description: "介绍限制性内切酶识别序列、切割方式及应用。"
category: "生物技术"
categorySlug: "biotechnology"
tags: ["限制性内切酶", "Restriction Enzyme", "DNA"]
date: 2026-12-01
author: "BioKnowledge"
featured: true
draft: false
---
```

## 推荐文章结构

1. 定义与核心概念
2. 分子或细胞层面的作用机制
3. 类型与分类
4. 关键参数或典型例子
5. 实验/工程应用
6. 常见误区
7. 相关概念
8. 参考资料

## 术语规则

首次出现时建议使用“中文名称（English Term，缩写）”，后续统一使用中文名称或缩写。

例如：
限制性内切酶（Restriction Endonuclease）。

## 插图规则

- 图片放在 `public/images/<article-slug>/`，正文用绝对路径引用：`/images/<article-slug>/fig-01-xxx.png`。
- 正文用 HTML 的 `<figure>` + `<figcaption>`，不要用 `![]()` 单行图片：

```html
<figure class="article-figure">
  <img src="/images/restriction-enzyme/fig-01-ecori-anatomy.png" alt="一句话描述图中发生的事" />
  <figcaption><strong>图 1</strong> 正文之外的补充说明，一到两句话。</figcaption>
</figure>
```

- 图内文字用中文短句，标题写清「讲的是什么机制」，不要写「示意图」。
- 生成脚本放在 `scripts/figures_<slug>.py`，用 Pillow（项目未引入 matplotlib），宽 1400 px，输出后必须打开 PNG 检查一次。
- `alt` 文本要能替代图片传达结论，供搜索与无障碍使用。

## 引用规则

优先级建议：
1. 原始研究论文
2. 专业学会或标准组织资料
3. NCBI、PubMed、UniProt、RCSB PDB 等权威数据库
4. 高质量教材与综述

不要编造 DOI、论文标题、实验参数或数据库编号。
