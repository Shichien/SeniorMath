# 初高中数学讲义网页版

[在线阅读](https://shichien.github.io/SeniorMath/) · [Markdown 目录](../docs/intro.md) · [章节顺序](../docs/_toc.yml)

## 编辑讲义

网页直接读取 `docs/` 里的 MyST Markdown。每章有一个首页，例如 `Chapter05.md`，各节有独立文件，例如 [斜率与截距](../docs/Chapter05Section01.md)。新增小节时在 `_toc.yml` 和章首页加入链接。图放在 `docs/images/`，显示公式用单独占行的 `$$` 包围，行内公式用 `$` 包围。

````markdown
# 斜率与截距

```{admonition} 定义
:class: important

形如 $y=kx+b$（$k\ne0$）的函数为一次函数。
```

```{admonition} 解答
:class: tip dropdown

这里写解题过程。
```
````

本版从 `main.tex` 当前启用的手稿一次性迁移，插图取自独立编译的 TikZ 图及原稿中的两张 PNG。后续 Markdown 与 LaTeX 分开维护，修改其中一份不会自动同步到另一份。网页公式使用随站点发布的 MathJax 3.2.2，许可证见 `docs/_static/MathJax-LICENSE.txt`。

## 构建和预览

在仓库根目录运行以下命令。推荐 Python 3.12。

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r book/requirements.txt
python book/build.py
python -m http.server 8000 --bind 127.0.0.1 --directory production
```

打开 <http://127.0.0.1:8000/>。`production/` 是生成目录，重新构建会替换里面的文件。发布分支为 `gh-pages`，从根目录提供静态站点，需保留 `.nojekyll`。旧版 `chXX.html` 链接会跳到对应章首页。

## 编号与交叉引用

构建时按 `_toc.yml` 的章顺序分别累计定义、定理、推论、引理、例题、习题、练习和行间公式的编号。标题写 `例题` 即可。连续四段以 `**A.**` 到 `**D.**` 开头的选项会自动分栏。

给需要引用的公式在上一行添加 `(my-equation)=`，在同页写 `式[（1）](#my-equation)`。网页构建时会将括号里的数字替换为实际编号。跨章节引用可参考 `Chapter29Section11.md` 中的余弦定理链接。建议给要长期分享的内容添加命名锚点，自动编号会随增删内容变化。

插图目录包含 542 幅由 TikZ 转出的 SVG 及两幅原始 PNG。修改插图时请同步更新相应的矢量文件。
