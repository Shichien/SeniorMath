"""Build the editable MyST sources and publish a clean, static site locally."""
from pathlib import Path
from shutil import copy, copytree, rmtree
from subprocess import run
import os
import re
import yaml
from layout import format_book

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
work = Path('output/md')
site = work / '_build/html'
if site.exists():
    rmtree(site)
run(['jupyter-book', 'build', 'docs', '--all', '--warningiserror', '--keep-going',
     '--path-output', str(work)], check=True)

# Jupyter Book adds a global MathJax script for sidebar formulas. Sphinx also
# inserts one on math pages. Keep the configured, deferred copy on those pages.
for page in site.glob('*.html'):
    html = page.read_text()
    if html.count('src="_static/tex-svg-full.js') > 1:
        html = re.sub(r'<script src="_static/tex-svg-full\.js[^"\n]*"></script>', '', html)
    if html.count('src="_static/tex-svg-full.js') > 1:
        raise ValueError(f'Duplicate MathJax script: {page}')
    page.write_text(html)

# Preserve links shared from the former paginated reader.
toc = yaml.safe_load(Path('docs/_toc.yml').read_text())
chapters = [c for part in toc['parts'] for c in part['chapters']]
format_book(site, chapters)
for i, chapter in enumerate(chapters, 1):
    href = chapter['file'] + '.html'
    (site / f'ch{i:02}.html').write_text(
        f'<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url={href}">'
        f'<a href="{href}">打开本章</a>')
    for item in [chapter, *chapter.get('sections', [])]:
        assert (site / (item['file'] + '.html')).is_file(), item
copy('LICENSE', site)
(site / '.nojekyll').touch()
production = ROOT / 'production'
if production.exists():
    previous = work / 'previous'
    if previous.exists():
        rmtree(previous)
    production.rename(previous)
copytree(site, production)
print('Built', len(chapters), 'chapters in', production)
