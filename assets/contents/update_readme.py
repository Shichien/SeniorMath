"""Refresh the two marked README blocks and the searchable chapter index."""
import json
import re
from pathlib import Path

import pymupdf

here = Path(__file__).resolve().parent
root = here.parents[1]
entries = json.loads((here / 'entries.json').read_text(encoding='utf-8'))
topics = [
    (1, '初中数学', '方程、四边形、相似三角形、二次函数与圆'),
    (14, '初高衔接与函数', '集合、不等式、命题逻辑、幂指对函数与复数'),
    (21, '三角与向量', '三角函数、解三角形、向量'),
    (24, '立体几何', '空间几何与外接球'),
    (25, '数列', '等差、等比与数列求和'),
    (26, '解析几何', '直线与圆、椭圆、双曲线、抛物线与极点极线'),
    (33, '导数', '切线、极值点偏移、必要性探路与双切线放缩'),
    (34, '概率与统计', '概率模型、概率计算、排列组合与统计'),
    (37, '复习与竞赛拓展', '补考复习、鸽巢原理、高数公式、大学生数学竞赛试题'),
    (45, '数据分析与建模', '检验、聚类、优化、时间序列、主成分分析与机器学习'),
    (61, '立体几何一轮训练', '平行与垂直、夹角与距离、空间向量'),
]
with pymupdf.open(root / 'main.pdf') as book:
    marks = book.get_toc()
    labels = [p.get_label() for p in book]
    last = int(labels[-1])
with pymupdf.open(here / 'large-toc.pdf') as toc:
    assert len(toc) == 21
    pages = [''.join(p.get_text().split()) for p in toc]

index = ['# SeniorMath · 文字目录', '', '[返回专题导航](README.md#专题导航) · [阅读讲义](main.pdf) · [大字双栏目录](assets/contents/large-toc.pdf)', '', '用 `Ctrl + F` 或 `⌘ + F` 搜索。正文列对应页脚，PDF 列从封面算起。', '']
starts = {}
for i, (r, (level, _, physical)) in enumerate(zip(entries, marks, strict=True)):
    title = r['title'].strip()
    assert level == r['level'] and labels[physical - 1] == r['page'], title
    assert ''.join(title.split()) in pages[i // 42], title
    if level == 1:
        chapter = int(title.split()[0])
        starts[chapter] = int(r['page'])
        index.extend([f'## 第{chapter}章', '', '| 章节与知识点 | 正文 | PDF |', '| --- | ---: | ---: |'])
    title = title.replace('|', r'\|').replace('*', r'\*')
    if re.fullmatch(r'[\d.]+', title):
        title += '（原书签未命名）'
    if level <= 2:
        title = f'**{title}**'
    index.append(f"| {'　' * (level - 1)}{title} | {r['page']} | {physical} |")
    if i + 1 == len(entries) or entries[i + 1]['level'] == 1:
        index.append('')

assert list(starts) == list(range(1, 62))
nav = ['| 专题 | 内容选读 | 正文页码 |', '| --- | --- | ---: |']
for i, (chapter, name, text) in enumerate(topics):
    end = starts[topics[i + 1][0]] - 1 if i + 1 < len(topics) else last
    nav.append(f'| [{name}](CONTENTS.md#第{chapter}章) | {text} | {starts[chapter]}–{end} |')

gallery = []
for i, name in enumerate(['初中数学、初高衔接与函数', '对数、三角、向量、立体几何、数列与直线和圆', '圆锥曲线、导数、概率统计与高数公式', '高数公式、竞赛试题、数学建模与立体几何训练']):
    first = 5 * i + 1
    end = len(pages) if i == 3 else first + 4
    gallery.extend(['<details>', f'<summary>{name} · 目录第 {first}–{end} 页</summary>', ''])
    for n in range(first, end + 1):
        path = f'assets/contents/full-toc-{n}.png'
        assert (root / path).is_file()
        gallery.extend([f'[![双栏目录第 {n} 页]({path})]({path})', ''])
    gallery.extend(['</details>', ''])

readme = root / 'README.md'
s = readme.read_text(encoding='utf-8')
for tag, lines in [('topics', nav), ('gallery', gallery)]:
    a, b = f'<!-- {tag}:start -->', f'<!-- {tag}:end -->'
    assert s.count(a) == s.count(b) == 1 and s.index(a) < s.index(b)
    s = s[:s.index(a)] + '\n'.join([a, '', *lines, '', b]) + s[s.index(b) + len(b):]
(root / 'CONTENTS.md').write_text('\n'.join(index), encoding='utf-8')
readme.write_text(s, encoding='utf-8')
print(len(entries), 'entries,', len(starts), 'chapters,', len(topics), 'topics')
