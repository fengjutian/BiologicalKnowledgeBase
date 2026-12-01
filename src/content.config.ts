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

export const collections = { biology };
