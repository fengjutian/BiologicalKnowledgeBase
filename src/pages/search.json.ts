import type { APIRoute } from 'astro';
import { getCollection, render } from 'astro:content';

export const GET: APIRoute = async () => {
  const articles = await getCollection('biology', ({ data }) => !data.draft);
  const records = await Promise.all(articles.map(async (article) => {
    const { remarkPluginFrontmatter } = await render(article);
    return {
      id: article.id,
      title: article.data.title,
      description: article.data.description,
      category: article.data.category,
      categorySlug: article.data.categorySlug,
      tags: article.data.tags,
      body: remarkPluginFrontmatter?.excerpt ?? ''
    };
  }));
  return new Response(JSON.stringify(records), {
    headers: { 'Content-Type': 'application/json; charset=utf-8' }
  });
};
