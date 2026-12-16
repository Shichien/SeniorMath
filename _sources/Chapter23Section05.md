# 投影

投影，和投影向量是不一样的。投影指的是投影下来的向量的长度（ **模长** ）。而投影向量是指投影下来的 **向量** 。

`````{admonition} 定义
:class: important

设$a, b$是两个非零向量，它们的夹角是$\theta$，$e$是与$b$方向相同的单位向量。

$\vec{AB}=\textbf{a}, \vec{CD} = \textbf{b}$。从起点$A$和终点$B$，分别作所在直线的垂线，垂足分别为$A1$，$B1$，得到，我们称上述变换为向量$a$向向量$b$投影，叫做向量$a$在向量$b$上的投影向量．记为：

$$
\begin{aligned} \varphi(\vec{a}) = |\vec{a}| \cos \theta \, \vec{e} = \frac{\vec{a} \cdot \vec{b}}{|\vec{b}|^2} \vec{b} \end{aligned}
$$

![投影 · 图 469](images/fig-469.svg)

单独考察投影向量的题目很简单，但有一部分题会将向量的投影结合到数量积中考察，这种考题在初学时出现的比较多。

下面，我们会循序渐进地介绍投影向量的性质和应用。

`````

`````{admonition} 例题 27
:class: note

如图，已知 $O$ 的半径为 $2$，该点的长度为 $b$，则 $AD - AB =$ $\underline{\qquad\qquad}$。

`````

`````{admonition} 例题 28
:class: note

如图，在矩形 $ABCD$ 中，$AB = 3$, $AD = 2$，$\Delta BCE$, $\Delta ADF$ 均为边长的等边三角形，$P$ 为六边形 $ABCDF$ 边上的顶点（含端点），则 $AB - AB$ 的取值范围为$\bigl(\qquad\bigr)$

**A.** $[-6, 15]$

**B.** $[-5\sqrt{5}, 9 + 5\sqrt{5}]$

**C.** $[-6, 9 + 5\sqrt{5}]$

**D.** $[-5\sqrt{5}, 15]$

`````

`````{admonition} 例题 29
:class: note

（最终）是顺差天池中间关于万象变化的古老经典。如图所示的是《易经》中记载的几何图形——八卦图图中正八边形代表八卦，中间的圆代表阴阳太极图。其余八卦图形相等的图形代表八卦图，已知正八边形 $ABCDEFGH$ 的边长为 $4$，点 $D$ 是正八边形 $ABCDEFGH$ 的两面（包含边界）任一点，则 $DF - EF$ 的取值范围是$\bigl(\qquad\bigr)$

**A.** $[-8\sqrt{2}, 16 + 8\sqrt{2}]$

**B.** $[-16 - 8\sqrt{2}, 8\sqrt{2}]$

**C.** $[-16 - 8\sqrt{2}, 16 + 8\sqrt{2}]$

**D.** $[-8\sqrt{2}, 8\sqrt{2}]$

`````

`````{admonition} 例题 30
:class: note

在 $\triangle ABC$ 中，$AD$ 为中线，$AD = 4$, $BC = 6$，作 $AH \perp AC$，则 $AH - AC$ 等于$\bigl(\qquad\bigr)$

**A.** $7$

**B.** $6\sqrt{2}$

**C.** $4\sqrt{5}$

**D.** $9$

`````

`````{admonition} 例题 31
:class: note

设四边形长为 $2$，$APP$ 及其内部的点构成的集合，点 $P$ 是 $APP$ 的中心，集合 $S = \{ P \mid PE D, | PFB |, | PFI |, i = 1, 2, 3 \}$，则 $PFB - PFI$ 的取值范围为$\bigl(\qquad\bigr)$

**A.** $[3, 15]$

**B.** $[\frac{3}{2}, -\frac{15}{2}]$

**C.** $[2, 12]$

**D.** $[1, 6]$

`````

`````{admonition} 例题 32
:class: note

八卦是中国文化的基本哲学概念。如图1是八卦模型图，其平面图形应为图中由正八边形 $ABCDEFGH$，其中 $OA = 2$，则下列结论中正确的是$\bigl(\qquad\bigr)$

**A.** $OB - OB = -\sqrt{2}$

**B.** $OA + OC = -\sqrt{2} OP$

**C.** $OA + OC = -\sqrt{2} OP$

**D.** $OA + OC = -\sqrt{2} OP$

`````

`````{admonition} 例题 33
:class: note

若点 $P$ 为正八边形边上的一个顶点，则 $DF - AF$ 的取值范围为$\bigl(\qquad\bigr)$

**A.** $RO = 2\pi R$

**B.** $RO = 2\pi R$

**C.** $RO = 2\pi R$

**D.** $RO = 2\pi R$

`````

`````{admonition} 例题 34
:class: note

若点 $P$ 为正八边形边上的一个顶点，则 $DF - AF$ 的取值范围为$\bigl(\qquad\bigr)$

**A.** $RO = 2\pi R$

**B.** $RO = 2\pi R$

**C.** $RO = 2\pi R$

**D.** $RO = 2\pi R$

`````

`````{admonition} 例题 35
:class: note

若点 $P$ 为正八边形边上的一个顶点，则 $DF - AF$ 的取值范围为$\bigl(\qquad\bigr)$

`````
