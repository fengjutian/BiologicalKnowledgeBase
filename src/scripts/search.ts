import Fuse from 'fuse.js';
import { sitePath } from '../site-path';

type SearchRecord = {
  id: string;
  title: string;
  description: string;
  category: string;
  categorySlug: string;
  tags: string[];
  body: string;
};

const input = document.querySelector<HTMLInputElement>('#knowledge-search');
const results = document.querySelector<HTMLDivElement>('#search-results');
const status = document.querySelector<HTMLDivElement>('#search-status');

if (input && results && status) {
  const response = await fetch(sitePath('/search.json'));
  const records = await response.json() as SearchRecord[];
  const fuse = new Fuse(records, {
    keys: [
      { name: 'title', weight: 0.45 },
      { name: 'description', weight: 0.2 },
      { name: 'tags', weight: 0.2 },
      { name: 'body', weight: 0.15 }
    ],
    threshold: 0.35,
    ignoreLocation: true,
    includeScore: true
  });

  const render = (items: SearchRecord[]) => {
    results.replaceChildren();
    for (const item of items) {
      const link = document.createElement('a');
      link.className = 'article-card';
      link.href = sitePath(`/knowledge/${item.id}/`);

      const category = document.createElement('span');
      category.className = 'eyebrow';
      category.textContent = item.category;

      const title = document.createElement('h3');
      title.textContent = item.title;

      const description = document.createElement('p');
      description.textContent = item.description;

      link.append(category, title, description);
      results.append(link);
    }
  };

  const search = () => {
    const query = input.value.trim();
    if (!query) {
      status.textContent = `知识库共有 ${records.length} 篇文章。输入关键词开始搜索。`;
      render(records.slice(0, 6));
      return;
    }
    const matches = fuse.search(query).map((result) => result.item);
    status.textContent = `找到 ${matches.length} 条相关知识`;
    render(matches);
  };

  input.addEventListener('input', search);
  status.textContent = `搜索索引已就绪，共 ${records.length} 篇文章。`;
  render(records.slice(0, 6));
}
