import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';

type SearchRecord = {
  id: string;
  kind: 'article' | 'term';
  href: string;
  title: string;
  description: string;
  category: string;
  categorySlug: string;
  tags: string[];
  body: string;
};

const MAX_BODY = 1200;

/** 把 Markdown 压成可检索的纯文本：去掉图、链接、标记和 HTML，只留正文。 */
function toPlainText(markdown: string): string {
  return markdown
    .replace(/```[\s\S]*?```/g, ' ')
    .replace(/<figure[\s\S]*?<\/figure>/gi, ' ')
    .replace(/<[^>]+>/g, ' ')
    .replace(/!\[[^\]]*\]\([^)]*\)/g, ' ')
    .replace(/\[([^\]]*)\]\([^)]*\)/g, '$1')
    .replace(/^\s{0,3}#{1,6}\s+/gm, '')
    .replace(/[*_`>|]/g, ' ')
    .replace(/\s+/g, ' ')
    .trim()
    .slice(0, MAX_BODY);
}

export const GET: APIRoute = async () => {
  const [articles, terms] = await Promise.all([
    getCollection('biology', ({ data }) => !data.draft),
    getCollection('glossary', ({ data }) => !data.draft),
  ]);

  articles.sort((a, b) => b.data.date.valueOf() - a.data.date.valueOf());
  const articleRecords: SearchRecord[] = articles.map((article) => ({
    id: article.id,
    kind: 'article',
    href: `/knowledge/${article.id}/`,
    title: article.data.title,
    description: article.data.description,
    category: article.data.category,
    categorySlug: article.data.categorySlug,
    tags: article.data.tags,
    body: toPlainText(article.body ?? '')
  }));

  const termRecords: SearchRecord[] = terms.map((term) => ({
    id: term.id,
    kind: 'term',
    href: `/glossary/${term.id}/`,
    title: term.data.abbr ? `${term.data.term}（${term.data.abbr}）` : term.data.term,
    description: term.data.description,
    category: term.data.category,
    categorySlug: term.data.categorySlug,
    // 英文名和别名也进标签位，让 “pUC19 / pUC 19 / plasmid” 都能命中同一条
    tags: [...term.data.tags, term.data.en, ...term.data.aliases].filter(Boolean),
    body: toPlainText(term.body ?? '')
  }));

  const records = [...articleRecords, ...termRecords].sort((a, b) => a.kind.localeCompare(b.kind));
  return new Response(JSON.stringify(records), {
    headers: { 'Content-Type': 'application/json; charset=utf-8' }
  });
};
