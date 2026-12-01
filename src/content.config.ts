import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const biology = defineCollection({
  loader: glob({
    base: './src/content/biology',
    pattern: '**/*.md',
  }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    category: z.string(),
    categorySlug: z.string(),
    tags: z.array(z.string()).default([]),
    date: z.coerce.date(),
    author: z.string().default('BioKnowledge'),
    featured: z.boolean().default(false),
    draft: z.boolean().default(false),
  }),
});

/**
 * 术语层：一个词一条，回答“X 是什么”。
 * 与 biology 文章的区别是职责不同：术语卡只给定义、可核对的属性和出处，
 * 需要展开机制/论证时链到 biology 里的文章，避免同一段描述维护两处。
 */
const glossary = defineCollection({
  loader: glob({
    base: './src/content/glossary',
    pattern: '**/*.md',
  }),
  schema: z.object({
    term: z.string(),
    en: z.string(),
    abbr: z.string().optional(),
    aliases: z.array(z.string()).default([]),
    description: z.string(),
    category: z.string(),
    categorySlug: z.string(),
    tags: z.array(z.string()).default([]),
    relatedTerms: z.array(z.string()).default([]),
    relatedArticles: z.array(z.string()).default([]),
    sources: z
      .array(
        z.object({
          label: z.string(),
          url: z.string().url(),
        })
      )
      .default([]),
    date: z.coerce.date(),
    draft: z.boolean().default(false),
  }),
});

export const collections = { biology, glossary };

