import type { CollectionEntry } from 'astro:content';

export type KnowledgeNodeKind = 'article' | 'term' | 'concept';
export interface KnowledgeNode { id: string; label: string; kind: KnowledgeNodeKind; href?: string; category?: string; }
export interface KnowledgeEdge { source: string; target: string; type: 'mentions' | 'links' | 'related-term' | 'related-article'; label: string; }
export interface KnowledgeGraph { nodes: KnowledgeNode[]; edges: KnowledgeEdge[]; }

type Article = CollectionEntry<'biology'>;
type Term = CollectionEntry<'glossary'>;
const articleId = (id: string) => `article:${id}`;
const termId = (id: string) => `term:${id}`;
const conceptId = (name: string) => `concept:${name.trim().toLocaleLowerCase()}`;

export function buildKnowledgeGraph(articles: Article[], terms: Term[]): KnowledgeGraph {
  const nodes = new Map<string, KnowledgeNode>();
  const edges = new Map<string, KnowledgeEdge>();
  const termNames = new Map<string, Term>();
  for (const term of terms) {
    nodes.set(termId(term.id), { id: termId(term.id), label: term.data.term, kind: 'term', href: `/glossary/${term.id}/`, category: term.data.category });
    for (const name of [term.data.term, term.data.en, term.data.abbr, ...term.data.aliases]) if (name) termNames.set(name.trim().toLocaleLowerCase(), term);
  }
  for (const article of articles) nodes.set(articleId(article.id), { id: articleId(article.id), label: article.data.title, kind: 'article', href: `/knowledge/${article.id}/`, category: article.data.category });
  const addEdge = (edge: KnowledgeEdge) => { if (edge.source !== edge.target) edges.set(`${edge.source}|${edge.target}|${edge.type}`, edge); };
  for (const article of articles) {
    const source = articleId(article.id);
    for (const tag of article.data.tags) {
      const term = termNames.get(tag.trim().toLocaleLowerCase());
      const target = term ? termId(term.id) : conceptId(tag);
      if (!nodes.has(target)) nodes.set(target, { id: target, label: tag, kind: 'concept' });
      addEdge({ source, target, type: 'mentions', label: '提及概念' });
    }
    const linkPattern = /\]\((?:https?:\/\/[^)]*)?\/knowledge\/([^/)#?]+(?:\/[^/)#?]+)?)\/?(?:#[^)]*)?\)/g;
    for (const match of (article.body ?? '').matchAll(linkPattern)) {
      const target = articleId(decodeURIComponent(match[1]));
      if (nodes.has(target)) addEdge({ source, target, type: 'links', label: '引用文章' });
    }
  }
  for (const term of terms) {
    const source = termId(term.id);
    for (const related of term.data.relatedTerms) if (nodes.has(termId(related))) addEdge({ source, target: termId(related), type: 'related-term', label: '相关术语' });
    for (const related of term.data.relatedArticles) if (nodes.has(articleId(related))) addEdge({ source, target: articleId(related), type: 'related-article', label: '延伸阅读' });
  }
  return { nodes: [...nodes.values()], edges: [...edges.values()] };
}

export function focusKnowledgeGraph(graph: KnowledgeGraph, rootId: string, depth = 1): KnowledgeGraph {
  const included = new Set([rootId]);
  for (let step = 0; step < depth; step++) {
    const previous = new Set(included);
    for (const edge of graph.edges) {
      if (previous.has(edge.source)) included.add(edge.target);
      if (previous.has(edge.target)) included.add(edge.source);
    }
  }
  return { nodes: graph.nodes.filter((node) => included.has(node.id)), edges: graph.edges.filter((edge) => included.has(edge.source) && included.has(edge.target)) };
}
