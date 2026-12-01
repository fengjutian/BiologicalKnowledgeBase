# BioKnowledge

**Biological Knowledge Base** — 一个基于 Astro、TypeScript 与 Markdown 的生物学知识库。

## 特性

- Astro 静态站点生成（SSG）
- Markdown 内容集合与 Zod 元数据校验
- 知识分类、标签、文章详情页
- Fuse.js 浏览器端全文检索（标题、摘要、正文纯文本、标签）
- 响应式布局与中英文专业术语呈现
- 可部署到 Netlify、Vercel、GitHub Pages 等静态托管平台

## 环境要求

- Node.js 20.3.0 或更高版本（建议使用当前 LTS）
- npm 10+

## 本地运行

```bash
npm install
npm run dev
```

打开终端显示的本地地址。

## 构建与预览

```bash
npm run check
npm run build
npm run preview
```

静态产物位于 `dist/`。

## 内容维护

在 `src/content/biology/` 下新增 Markdown 文件，例如：

```text
src/content/biology/biotechnology/restriction-enzyme.md
```

Frontmatter 示例：

```yaml
---
title: "限制性内切酶与酶切位点"
description: "介绍限制性内切酶的识别序列、切割方式与应用。"
category: "生物技术"
categorySlug: "biotechnology"
tags: ["限制性内切酶", "DNA", "分子克隆"]
date: 2026-12-01
author: "BioKnowledge"
featured: true
draft: false
---
```

文章的 URL 使用文件路径生成，例如：

`biotechnology/restriction-enzyme` → `/knowledge/biotechnology/restriction-enzyme/`

## 项目结构

```text
src/
├── components/       # Header、Footer、文章卡片
├── content/biology/  # Markdown 知识内容
├── layouts/          # 页面布局
├── pages/            # 首页、分类、文章、搜索索引
├── scripts/          # 浏览器端搜索
├── styles/           # 全局样式
└── content.config.ts # 内容模型与校验
```

## 内容质量约定

1. 每篇文章必须提供准确标题、摘要、分类、日期与标签。
2. 事实性结论应尽量附带 DOI、PubMed、NCBI 或原始论文链接。
3. 区分已验证事实、研究假说与尚有争议的观点。
4. 涉及实验条件、临床或生物安全内容时，注明适用范围与风险边界。
5. 不把 AI 生成内容未经审核直接发布；`draft: true` 的文章不会进入公开页面。

## 部署到 Netlify

- Build command：`npm run build`
- Publish directory：`dist`
- Node 版本：20 或更高

可在 Netlify 项目环境变量中设置 `NODE_VERSION=22`。

## 版本规划

- V1：知识分类、Markdown 文章、站内搜索、标签与静态部署
- V2：术语词典、同义词、双语术语映射
- V3：概念关系图谱与相关知识推荐
- V4：AI 辅助写作、引用校验、RAG 问答
- V5：DNA、蛋白质及测序数据可视化

## 免责声明

本项目是知识整理与学习工具，不替代专业实验室 SOP、临床诊断、法规要求或生物安全审查。
