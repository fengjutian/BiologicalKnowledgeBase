import { defineConfig } from 'astro/config';

const base = process.env.GITHUB_ACTIONS === 'true' ? '/BiologicalKnowledgeBase' : '/';

function prefixFigureImages() {
  return (tree) => {
    function visit(node) {
      if (node.type === 'html' && base !== '/') {
        node.value = node.value.replace(/(<img\b[^>]*?\ssrc=["'])(\/images\/)/gi, '$1' + base + '$2');
      }
      node.children?.forEach(visit);
    }
    visit(tree);
  };
}

function prefixMarkdownUrls() {
  return (tree) => {
    function visit(node) {
      if (node.type === 'element') {
        for (const key of ['href', 'src']) {
          const value = node.properties[key];
          if (typeof value === 'string' && /^\/(?!\/)/.test(value) && base !== '/' && !value.startsWith(base + '/')) {
            node.properties[key] = base + value;
          }
        }
      }
      node.children?.forEach(visit);
    }
    visit(tree);
  };
}

export default defineConfig({
  output: 'static',
  site: 'https://fengjutian.github.io',
  base,
  vite: {
    optimizeDeps: {
      include: ['@shoelace-style/shoelace/dist/components/drawer/drawer.js', 'fuse.js']
    }
  },
  markdown: { remarkPlugins: [prefixFigureImages], rehypePlugins: [prefixMarkdownUrls] }
});
