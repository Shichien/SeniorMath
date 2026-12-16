# 初高中数学讲义网页版

在仓库根目录运行以下命令。需要 Python 3.12、Node.js、npm、包含 XeLaTeX 和 latexmk 的 TeX Live，以及 Poppler 的 pdfinfo 和 pdftohtml。

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r book/requirements.txt
npm ci --prefix book --omit=optional
python book/build.py
python -m http.server 8000 --bind 127.0.0.1 --directory production
```

浏览器打开 <http://127.0.0.1:8000/>。发布时将 `production/` 整个目录交给静态网站服务器，确保 `.mjs` 使用 JavaScript MIME 类型。直接双击 HTML 时浏览器会限制 PDF.js 加载，可以离线阅读 `production/_static/SeniorMath.pdf`。

`main.tex` 决定收录哪些章节。脚本在 `output/tex/` 编译讲义，从 PDF 书签生成 `output/jupyter/` 下的 MyST 页面、四级索引和 `_toc.yml`，再由 Jupyter Book 1 构建 HTML。正文使用 PDF.js 按需显示，保留原稿的分页、公式和 TikZ 图。首页可查章节与知识点，页码框使用纸面正文页码。根目录 `main.pdf` 和原版目录不受构建影响。

修改封面后，可运行 `typst compile --font-path fonts assets/seniormath.typ assets/seniormath.svg` 再构建。
