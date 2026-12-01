# 技术架构说明

## 1. 架构原则

- Static-first：优先静态生成，降低部署与运行成本。
- Content-driven：内容是核心资产，页面由内容数据生成。
- Schema-governed：通过 Zod 约束文章元数据。
- Extensible：为术语、关系图谱与 AI 能力预留扩展空间。
- Human-reviewed：知识发布需要人工审核。

## 2. 当前架构

```text
Markdown / Frontmatter
        |
        v
Astro Content Collections
        |
        +---- Zod Schema Validation
        |
        v
Static Build
   |       |        |
   v       v        v
 Home   Category  Article
        |
        v
Search Index JSON
        |
        v
Fuse.js in Browser
```

## 3. 内容流

1. 编辑者在 `src/content/biology/` 创建 Markdown 文件，或在 `src/content/glossary/` 创建术语词条。
2. Astro Loader 扫描两个集合（`biology`、`glossary`）。
3. Zod 分别校验两套 frontmatter。
4. `draft: true` 内容被排除。
5. Astro 在构建时生成静态页面和搜索 JSON（文章与术语合并在同一个索引里）。
6. 浏览器加载搜索索引并使用 Fuse.js 查询。

## 4. 路由设计

文章路由根据内容 ID 生成：
`/knowledge/{categorySlug}/{articleSlug}/`

术语路由同样按内容 ID 生成：
`/glossary/{termSlug}/`，列表页为 `/glossary/`

分类路由由分类配置生成：
`/category/{categorySlug}/`

## 5. 内容分层

两套集合的职责不重叠，这是它们能共存的前提：

| 层 | 集合 | 回答的问题 | 写法 |
|---|---|---|---|
| 术语层 | `glossary` | X 是什么 | 定义 + 可核对属性 + 出处，一屏内读完，论证交给文章 |
| 知识层 | `biology` | 为什么、怎么运作、哪里会错 | 论点驱动的长文，带图、误区与引用 |

同一个对象（如 pUC19）只在一层承载完整描述，另一层用链接指过去。改属性只改术语卡，改机制只改文章。

## 6. 未来扩展

### 知识关系层
采用有向关系数据，例如：
- `RestrictionEnzyme --recognizes--> RestrictionSite`
- `RestrictionEnzyme --cleaves--> DNA`
- `PCR --uses--> Primer`

### AI 层
AI 仅作为内容生产与检索辅助：
- 草稿生成
- 术语一致性检查
- 引用候选推荐
- RAG 问答
- 关系候选抽取

发布流程应包含来源校验、人工审核与版本记录。
