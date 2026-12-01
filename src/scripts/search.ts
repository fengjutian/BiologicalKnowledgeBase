import Fuse from 'fuse.js';
import { sitePath } from '../site-path';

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
      link.href = sitePath(item.href);

      const category = document.createElement('span');
      category.className = 'eyebrow';
      category.textContent = item.kind === 'term' ? `术语 · ${item.category}` : item.category;

      const title = document.createElement('h3');
      title.textContent = item.title;

      const description = document.createElement('p');
      description.textContent = item.description;

      link.append(category, title, description);
      results.append(link);
    }
  };

  const countLabel = () => {
    const terms = records.filter((record) => record.kind === 'term').length;
    const articles = records.length - terms;
    return `${articles} 篇文章、${terms} 条术语`;
  };

  /** 默认视图：先给两条术语（一个问题一条），再补文章。 */
  const overview = () => [
    ...records.filter((record) => record.kind === 'term').slice(0, 2),
    ...records.filter((record) => record.kind === 'article').slice(0, 4)
  ];

  const search = () => {
    const query = input.value.trim();
    if (!query) {
      status.textContent = `知识库共有 ${countLabel()}。输入关键词开始搜索。`;
      render(overview());
      return;
    }
    const matches = fuse.search(query).map((result) => result.item);
    status.textContent = `找到 ${matches.length} 条相关知识`;
    render(matches);
  };

  input.addEventListener('input', search);
  status.textContent = `搜索索引已就绪，共 ${countLabel()}。`;
  render(overview());
}
