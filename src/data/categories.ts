export const categories = [
  { slug: 'basic-biology', name: '基础生物学', description: '生命现象、遗传与进化的基础概念', icon: 'sprout' },
  { slug: 'cell-biology', name: '细胞生物学', description: '细胞结构、功能与信号调控', icon: 'cell' },
  { slug: 'molecular-biology', name: '分子生物学', description: 'DNA、RNA、基因表达与调控', icon: 'dna' },
  { slug: 'biochemistry', name: '生物化学', description: '酶、蛋白质、代谢与生物分子', icon: 'flask' },
  { slug: 'biotechnology', name: '生物技术', description: '基因工程、分子克隆与实验技术', icon: 'microscope' },
  { slug: 'sequencing', name: 'DNA 测序', description: 'Sanger、NGS 与 Nanopore 技术', icon: 'test-tube' },
  { slug: 'bioinformatics', name: '生物信息学', description: '序列分析、基因组学与数据分析', icon: 'chart-network' },
  { slug: 'microbiology', name: '微生物学', description: '细菌、病毒与微生物生态', icon: 'biohazard' }
] as const;
