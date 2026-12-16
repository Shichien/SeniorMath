"""Generate a Jupyter Book from the bookmarks of the freshly compiled handout."""
from html import escape
from pathlib import Path
from shutil import copy, copytree, rmtree
from subprocess import check_output, run
import json
import os
import re
from xml.etree import ElementTree as ET
import yaml

BOOK = Path(__file__).resolve().parent
ROOT = BOOK.parent
os.chdir(ROOT)
TEX = Path('output/tex')
SRC = Path('output/jupyter')
TEX.mkdir(parents=True, exist_ok=True)
run(['latexmk', '-xelatex', '-interaction=nonstopmode', '-halt-on-error',
     f'-outdir={TEX}', 'main.tex'], check=True)
if SRC.exists():
    rmtree(SRC)
SRC.mkdir()
copy(BOOK / '_config.yml', SRC)
static = SRC / '_static'
static.mkdir()
for name in ['reader.js', 'reader.css']:
    copy(BOOK / name, static)
copy('assets/seniormath.svg', static)
copy(TEX / 'main.pdf', static / 'SeniorMath.pdf')
pdfjs = BOOK / 'node_modules/pdfjs-dist'
for name in ['pdf.min.mjs', 'pdf.worker.min.mjs']:
    copy(pdfjs / 'build' / name, static)
copy(pdfjs / 'LICENSE', static / 'pdfjs-LICENSE.txt')

pdf = str(TEX / 'main.pdf')
info = check_output(['pdfinfo', pdf], env={**os.environ, 'LC_ALL': 'C'}, text=True)
count = int(re.search(r'^Pages:\s+(\d+)', info, re.M)[1])
# Poppler includes the complete bookmark tree even when exporting only the cover.
xml = check_output(['pdftohtml', '-xml', '-stdout', '-i', '-l', '1', pdf])
chapters = []


def collect(outline, level=1):
    for item in outline:
        if item.tag == 'outline':
            collect(item, level + 1)
        elif item.tag == 'item':
            page = int(item.get('page'))
            if level == 1:
                chapters.append((item.text, page, []))
            elif level <= 4:
                chapters[-1][2].append((level, item.text, page))


collect(ET.fromstring(xml).find('outline'))
first = chapters[0][1]
parts = []
index = []
# Repair formula fragments lost in hyperref's plain-text bookmarks.
fixes = {'22.2.1 A = (B+C)': '22.2.1 sin A = sin(B + C)',
         '33.6.1 常考构造 lnxx': '33.6.1 常考构造 (ln x) / x',
         '7.11 内角为60的菱形': '7.11 内角为60°的菱形',
         '21.3 y=x 的图像与性质': '21.3 y = sin x 的图像与性质',
         '21.4 y=x 的图像与性质': '21.4 y = cos x 的图像与性质',
         '21.5 y=A(x+) 的性质': '21.5 y = A sin(ωx + φ) 的性质'}
for i, (title, start, sections) in enumerate(chapters, 1):
    end = chapters[i][1] - 1 if i < len(chapters) else count
    slug = f'ch{i:02}'
    if i == 1 or '初高衔接' in title or '一轮闯关训练' in title:
        caption = '初中数学' if i == 1 else ('高中数学' if '初高衔接' in title else '专题训练')
        parts.append({'caption': caption, 'chapters': []})
    parts[-1]['chapters'].append({'file': slug})
    links = []
    for level, label, p in [(1, title, start), *sections]:
        label = fixes.get(label, label)
        n = p - first + 1
        index.append([slug, label, n, level])
        if level > 1:
            links.append(f'<a class="l{level}" href="#p{n}">{escape(label)} <small>{n}</small></a>')
    toc = '<details><summary>本章目录</summary>' + ''.join(links) + '</details>' if links else ''
    pages = '\n'.join(f'<div class="sheet" id="p{p-first+1}" data-pdf="{p}" aria-label="第 {p-first+1} 页"></div>' for p in range(start, end+1))
    (SRC / f'{slug}.md').write_text(f'''# {title}

```{{raw}} html
{toc}
<div class="tools"><label>第 <input type="number" min="1" max="{count-first+1}" value="{start-first+1}"> 页</label>
<button type="button" aria-label="缩小">−</button><button type="button" aria-label="放大">＋</button>
<a href="_static/SeniorMath.pdf#page={start}">打开 PDF</a></div>
<div class="sheets">
{pages}
</div>
```
''')
(static / 'topics.js').write_text('window.topics = ' + json.dumps(index, ensure_ascii=False) + ';')
(SRC / '_toc.yml').write_text(yaml.safe_dump({'format': 'jb-book', 'root': 'index', 'parts': parts}, allow_unicode=True))
(SRC / 'index.md').write_text(f'''# 初高中数学讲义

```{{raw}} html
<img src="_static/seniormath.svg" alt="SeniorMath · 初高中数学讲义">
<p class="intro">Shichien　·　{len(chapters)} 章　·　正文 {count-first+1} 页</p>
<p><a class="begin" href="ch01.html">开始阅读 →</a>　<a href="_static/SeniorMath.pdf" download>下载 PDF</a></p>
<label class="lookup">查找章节与知识点<input type="search" placeholder="例如：二次函数、椭圆、立体几何"></label>
<div id="results"></div>
```
''')
run(['jupyter-book', 'build', str(SRC), '--all'], check=True)
site = SRC / '_build/html'
assert (site / f'{slug}.html').exists()
copytree(site, 'production', dirs_exist_ok=True)
print(f'{len(chapters)} chapters, {len(index)} bookmarks, {count} pages')
