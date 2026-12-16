![SeniorMath · 初高中数学讲义，椭圆上的点到两个焦点的距离之和为定值](assets/seniormath.svg)

[在线阅读初高中数学讲义](https://shichien.github.io/SeniorMath/)　·　[Markdown 源码](docs/intro.md)　·　[编辑与构建](book/README.md)


<p align="center">
  <strong><a href="main.pdf">阅读完整讲义</a>　·　<a href="CONTENTS.md">搜索知识点</a>　·　<a href="assets/contents/large-toc.pdf">大字双栏目录</a>　·　<a href="#讲义预览">看样张</a></strong>
</p>

<p align="center">
  <img alt="595 页" src="https://img.shields.io/badge/Pages-595-008781?style=flat-square">
  <img alt="61 章" src="https://img.shields.io/badge/Chapters-61-24667a?style=flat-square">
  <img alt="LaTeX 与 TikZ" src="https://img.shields.io/badge/LaTeX-TikZ-123c46?style=flat-square">
  <a href="LICENSE"><img alt="CC BY-NC-SA 4.0" src="https://img.shields.io/badge/CC-BY--NC--SA%204.0-b56b35?style=flat-square"></a>
</p>

这份讲义是我备课、讲课时一点点写出来的。讲到哪儿，就整理到哪儿。有些题换个画法，思路就清楚了。比如同一条三角形中线，在几何图里把三角形分成面积相等的两半，换成向量来写，又能直接看出中点和两个端点的关系。[第 218 页](assets/samples/triangle-vector-models.png)把几种写法放在了一起。

各章详略不一，有些还只是提纲。建议从手头那道题出发，按专题查阅。想自己动手画图或改题，也可以直接看 [LaTeX 源码](chapters/)。

## 专题导航

<!-- topics:start -->

| 专题 | 内容选读 | 正文页码 |
| --- | --- | ---: |
| [初中数学](CONTENTS.md#第1章) | 方程、四边形、相似三角形、二次函数与圆 | 1–142 |
| [初高衔接与函数](CONTENTS.md#第14章) | 集合、不等式、命题逻辑、幂指对函数与复数 | 143–197 |
| [三角与向量](CONTENTS.md#第21章) | 三角函数、解三角形、向量 | 198–232 |
| [立体几何](CONTENTS.md#第24章) | 空间几何与外接球 | 233–246 |
| [数列](CONTENTS.md#第25章) | 等差、等比与数列求和 | 247–277 |
| [解析几何](CONTENTS.md#第26章) | 直线与圆、椭圆、双曲线、抛物线与极点极线 | 278–342 |
| [导数](CONTENTS.md#第33章) | 切线、极值点偏移、必要性探路与双切线放缩 | 343–364 |
| [概率与统计](CONTENTS.md#第34章) | 概率模型、概率计算、排列组合与统计 | 365–378 |
| [复习与竞赛拓展](CONTENTS.md#第37章) | 补考复习、鸽巢原理、高数公式、大学生数学竞赛试题 | 379–453 |
| [数据分析与建模](CONTENTS.md#第45章) | 检验、聚类、优化、时间序列、主成分分析与机器学习 | 454–506 |
| [立体几何一轮训练](CONTENTS.md#第61章) | 平行与垂直、夹角与距离、空间向量 | 507–575 |

<!-- topics:end -->

[打开文字目录](CONTENTS.md)，用 `Ctrl + F` 或 `⌘ + F` 搜索“焦半径”“切线方程”“ARIMA”等关键词。**正文页码看页脚**。如果阅读器从封面开始计数，请用目录里的 PDF 页码，例如正文第 329 页对应 PDF 第 349 页。

<details>
<summary>展开内容地图，查看各专题之间的联系</summary>

![SeniorMath 内容地图](assets/architecture.png)

</details>

## 讲义预览

绿色框标出定义，金色框给出定理，蓝色提示条点出解题思路。点击图片可以放大查看。

**椭圆第三定义 · 第 329 页**　连接 MB 以后，两条直线的斜率之积为什么变成了常数？

[![椭圆第三定义、辅助线与斜率推导](assets/samples/ellipse-third-definition.png)](assets/samples/ellipse-third-definition.png)

**幂函数与指数函数 · 第 178 页**　把六组曲线放在一起，比较指数或底数变化时图像怎么变。

[![幂函数和指数函数图像、定义与运算性质](assets/samples/power-exponential-functions.png)](assets/samples/power-exponential-functions.png)

<details>
<summary>初中几何 · 内角为 60° 的菱形 · 第 45 页</summary>

[![菱形中的辅助线与例题](assets/samples/rhombus.png)](assets/samples/rhombus.png)

</details>

<details>
<summary>解三角形 · 张角定理与中线向量 · 第 218 页</summary>

[![张角定理、中线向量和三点共线](assets/samples/triangle-vector-models.png)](assets/samples/triangle-vector-models.png)

</details>

<details>
<summary>解析几何 · 椭圆焦点与开普勒定律 · 第 320 页</summary>

[![椭圆焦点与卫星轨道](assets/samples/ellipse-kepler-orbits.png)](assets/samples/ellipse-kepler-orbits.png)

</details>

<details>
<summary>导数 · 从图像读出切线斜率 · 第 345 页</summary>

[![函数曲线和切线](assets/samples/tangents.png)](assets/samples/tangents.png)

</details>

<details>
<summary>数据建模 · K-means 与单位超球面聚类 · 第 460 页</summary>

[![聚类散点图、代码和参数表](assets/samples/clusters.png)](assets/samples/clusters.png)

</details>

<details>
<summary>立体几何 · 空间中的平行关系 · 第 520 页</summary>

[![空间平行关系的图示与解答](assets/samples/parallel-lines.png)](assets/samples/parallel-lines.png)

</details>

## 完整目录

[大字双栏 PDF](assets/contents/large-toc.pdf) 适合逐页浏览或打印。[文字目录](CONTENTS.md) 保留章、节、小节和细目四级，共 882 条。

<!-- gallery:start -->

<details>
<summary>初中数学、初高衔接与函数 · 目录第 1–5 页</summary>

[![双栏目录第 1 页](assets/contents/full-toc-1.png)](assets/contents/full-toc-1.png)

[![双栏目录第 2 页](assets/contents/full-toc-2.png)](assets/contents/full-toc-2.png)

[![双栏目录第 3 页](assets/contents/full-toc-3.png)](assets/contents/full-toc-3.png)

[![双栏目录第 4 页](assets/contents/full-toc-4.png)](assets/contents/full-toc-4.png)

[![双栏目录第 5 页](assets/contents/full-toc-5.png)](assets/contents/full-toc-5.png)

</details>

<details>
<summary>对数、三角、向量、立体几何、数列与直线和圆 · 目录第 6–10 页</summary>

[![双栏目录第 6 页](assets/contents/full-toc-6.png)](assets/contents/full-toc-6.png)

[![双栏目录第 7 页](assets/contents/full-toc-7.png)](assets/contents/full-toc-7.png)

[![双栏目录第 8 页](assets/contents/full-toc-8.png)](assets/contents/full-toc-8.png)

[![双栏目录第 9 页](assets/contents/full-toc-9.png)](assets/contents/full-toc-9.png)

[![双栏目录第 10 页](assets/contents/full-toc-10.png)](assets/contents/full-toc-10.png)

</details>

<details>
<summary>圆锥曲线、导数、概率统计与高数公式 · 目录第 11–15 页</summary>

[![双栏目录第 11 页](assets/contents/full-toc-11.png)](assets/contents/full-toc-11.png)

[![双栏目录第 12 页](assets/contents/full-toc-12.png)](assets/contents/full-toc-12.png)

[![双栏目录第 13 页](assets/contents/full-toc-13.png)](assets/contents/full-toc-13.png)

[![双栏目录第 14 页](assets/contents/full-toc-14.png)](assets/contents/full-toc-14.png)

[![双栏目录第 15 页](assets/contents/full-toc-15.png)](assets/contents/full-toc-15.png)

</details>

<details>
<summary>高数公式、竞赛试题、数学建模与立体几何训练 · 目录第 16–21 页</summary>

[![双栏目录第 16 页](assets/contents/full-toc-16.png)](assets/contents/full-toc-16.png)

[![双栏目录第 17 页](assets/contents/full-toc-17.png)](assets/contents/full-toc-17.png)

[![双栏目录第 18 页](assets/contents/full-toc-18.png)](assets/contents/full-toc-18.png)

[![双栏目录第 19 页](assets/contents/full-toc-19.png)](assets/contents/full-toc-19.png)

[![双栏目录第 20 页](assets/contents/full-toc-20.png)](assets/contents/full-toc-20.png)

[![双栏目录第 21 页](assets/contents/full-toc-21.png)](assets/contents/full-toc-21.png)

</details>


<!-- gallery:end -->

## 源码与编译

从 [主文件](main.tex) 的 `\input` 找到对应章节。比如想改椭圆例题，可以从 [椭圆源码](chapters/Senior/圆锥曲线/椭圆.tex) 入手。公共命令和排版设置见 [导言区](additional.tex) 与 [文档类](elegantbook.cls)。

<details>
<summary>在本地用 XeLaTeX 编译讲义</summary>

安装包含 XeLaTeX 和 latexmk 的完整 TeX Live，确保系统能识别 [项目字体](fonts/)。在仓库根目录运行以下命令，生成的 PDF 和中间文件会放在 `build/` 下。

```sh
latexmk -xelatex -interaction=nonstopmode -file-line-error -halt-on-error -outdir=build main.tex
```

仓库的 [自动编译配置](.github/workflows/compiler.yml) 列出了触发条件和编译参数。首页的 [横幅](assets/seniormath.typ) 和 [双栏目录](assets/contents/large-toc.typ) 用 Typst 单独排版。

</details>

## 勘误与许可

发现公式、答案或图形标注有误，欢迎 [提交勘误](https://github.com/Shichien/SeniorMath/issues/new)。请附上正文页码、章节或题号，并说明哪一步有疑问。如果有自己的解法，也欢迎一起贴出来。

本项目采用 [CC BY-NC-SA 4.0](LICENSE) 许可。分享或改编时请注明出处和所做修改，限非商业使用，改编作品须以相同方式共享。
