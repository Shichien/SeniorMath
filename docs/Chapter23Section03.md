# 向量的坐标表示

直观地说，我们可以把向量放在平面直角坐标系坐标系中，在有大小方向的量和二元坐标之间建立一一对应的关系。

数学上，我们有向量基本定理：

`````{admonition} 定理
:class: important

如果$\overrightarrow{e_1}, \overrightarrow{e_2}$是平面内两个不共线的向量，那么该平面内任何一个向量都可以被他们俩 **唯一地** 线性表示：

$$
\overrightarrow{a} = x\overrightarrow{e_1} + y \overrightarrow{e_2}
$$

我们称$\overrightarrow{e_1}, \overrightarrow{e_2}$是平面内的一组基。称二元组$(x,y)$是$\overrightarrow{a}$在这组基下的坐标。

特别地，如果它们的都是单位向量，并且夹角是$\pi / 2$，称为单位正交基。

`````

`````{admonition} 例题 10
:class: note

已知向量 $\overrightarrow{a}, \overrightarrow{b}$ 满足 $|\overrightarrow{a}|=1, \overrightarrow{b}=\left(-1, \sqrt{2}\right)$ ，且 $\overrightarrow{a}, \overrightarrow{b}$ 的夹角为 $\frac{\pi}{6}$ ，则 $|2 \overrightarrow{a}-\overrightarrow{b}|=$ $\bigl(\qquad\bigr)$

**A.** $\sqrt{2}$

**B.** $1$

**C.** $2$

**D.** $4$

`````

`````{admonition} 定理 · Cauchy不等式
:class: important

$$
-|\overrightarrow{a}||\overrightarrow{b}| \le \overrightarrow{a} \cdot \overrightarrow{b} \le |\overrightarrow{a}||\overrightarrow{b}|
$$

使用坐标表示则是：

$$
-\sqrt{x_1^2+y_1^2}\sqrt{x_2^2+y_2^2} \le x_1x_2 + y_1y_2 \le \sqrt{x_1^2+y_1^2}\sqrt{x_2^2+y_2^2}
$$

更一般的，实际上这个结论对$n$维向量都成立，这也就是我们之前证明的Cauchy不等式。

`````

`````{admonition} 定理 · 定比分点
:class: important

设 $A$、$B$ 不重合，$C$ 是直线 $AB$ 上动点，并且

$$
\frac{\overrightarrow{AC}}{\overrightarrow{AB}} = \lambda
$$

那么：

$$
\overrightarrow{PC} = (1-\lambda) \overrightarrow{PA} + \lambda \overrightarrow{PB}
$$

还可以改写为：

$$
\overrightarrow{PC} = \mu \overrightarrow{PA} + \lambda \overrightarrow{PB}, \quad \mu + \lambda = 1
$$

![向量的坐标表示 · 图 459](images/fig-459.png)

*定比分点示意图*

这是前述的向量基本定理的一个应用。A、B不重合的条件下，PA、PB显然构成一组基，那么PC一定可以用PA、PB线性表示，而这个定理给出了该表示的坐标。

````{admonition} 提示
:class: tip

如果将其改写，就能写成交叉相乘成比例。

````

`````

## 三点共线定理

`````{admonition} 定理 · 三点共线定理
:class: important

平面向量和三点共线定理： P 是直线 AB 外一点， C 是平面 PAB 内一点，根据平面向量基本定理，有且仅有一对实数 $x, y$ ，使得 $\overrightarrow{P C}=x \overrightarrow{P A}+y \overrightarrow{P B}$ ，以下两个命题互为充要条件：

$$
\boldsymbol{Q} 1 \Longleftrightarrow \boldsymbol{Q} 2
$$

1. Q1：A、B、C 三点共线

1. Q2：$x+y=1$

`````

`````{admonition} 例题 11
:class: note

设 $\vec{a}, \vec{b}$ 不共线， $\overrightarrow{A B}=2 \vec{a}+p \vec{b}, \overrightarrow{B C}= \vec{a}+\vec{b}, \overrightarrow{C D}=\vec{a}-2 \vec{b}$ ，若 $A, B, D$ 三点共线，则实数 $p$ 的值为 $\underline{\qquad\qquad}$.

`````

`````{admonition} 例题 12
:class: note

如图所示，在 $\triangle \mathrm{ABC}$ 中，点 $O$ 是 BC 的中点，过点 $O$ 的直线分别交直线 $\mathrm{AB}$、$\mathrm{AC}$ 于不同的两点 $M, N$ ，若 $\overrightarrow{A B}=m \overrightarrow{A M}, \overrightarrow{A C}=n \overrightarrow{A N}$ ，则 $m+n$ 的值为 $\underline{\qquad\qquad}$.

![向量的坐标表示 · 图 460](images/fig-460.png)

`````

`````{admonition} 例题 13
:class: note

如图，在 $\triangle A B C$ 中，点 $O$ 是 $B C$ 的中点，过点 $O$ 的直线分别交直线 $A B, ~ A C$ 于不同的两点 $M, N$, 若 $\overrightarrow{A B}=m \overrightarrow{A M}, \overrightarrow{A C}=n \overrightarrow{A N}, m>0, n>0$ ，则 $\frac{2}{m}+\frac{8}{n}$ 的最小值为$\bigl(\qquad\bigr)$

**A.** $2$

**B.** $9$

**C.** $10$

**D.** $18$

`````

![向量的坐标表示 · 图 223](images/fig-223.png)

`````{admonition} 例题 14
:class: note

如图，正方形 $A B C D$ 中， $\overrightarrow{D E}=2 \overrightarrow{E C}, ~ P$ 是线段 $B E$ 上的动点，且 $\overrightarrow{A P}=x \overrightarrow{A B}+y \overrightarrow{A D}(x>0, y>0)$ ，则 $\frac{1}{x}+\frac{1}{y}$ 的最小值为 $\underline{\qquad\qquad}$.

`````

![向量的坐标表示 · 图 224](images/fig-224.png)

`````{admonition} 例题 15
:class: note

如图，已知点 $G$ 是 $\triangle A B C$ 的重心，过点 $G$ 作直线分别与 $A B, ~ A C$ 两边交于 $M, N$ 两点，设 $\overrightarrow{A B}=x \overrightarrow{A M}, \overrightarrow{A C}=y \overrightarrow{A N}$ ，则 $x+y$ 的值为$\bigl(\qquad\bigr)$

`````

![向量的坐标表示 · 图 225](images/fig-225.png)

`````{admonition} 例题 16
:class: note

如图，在 $\triangle A B C$ 中， $\overrightarrow{B O}=2 \overrightarrow{O C}$ ，过点 $O$ 的直线分别交直线 $A B, A C$ 于不同的两点 $M, N$ ，设 $\overrightarrow{A B}=x \overrightarrow{A M}, \overrightarrow{A C}=y \overrightarrow{A N}$ ，则 $\frac{1}{x}+\frac{4}{y}$ 的最小值为 $\underline{\qquad\qquad}$.

`````

![向量的坐标表示 · 图 226](images/fig-226.png)

## 三角形五心的向量表示

以下设$a,b,c$是三角形ABC的三边长。O是三角形所在平面的一点。

`````{admonition} 定理
:class: important

O是外心$\iff |\overrightarrow{OA}| = |\overrightarrow{OB}| = |\overrightarrow{OC}|$

`````

`````{admonition} 证明
:class: tip dropdown

这是显然的，OA、OB、OC就是外接圆半径，长度自然相等。

`````

`````{admonition} 定理
:class: important

O是重心$\iff \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = \overrightarrow{0}$

`````

`````{admonition} 证明
:class: tip dropdown

设M是AB中点，根据定比分点，$\overrightarrow{OA} + \overrightarrow{OB} = 2 \overrightarrow{OM}$，结合我们的条件也就是：

$$
2 \overrightarrow{OM} = -\overrightarrow{OC}
$$

也就是说O是CM的靠近M的三等分点，这显然就是重心。

`````

`````{admonition} 定理
:class: important

O是垂心$\iff \overrightarrow{OA} \cdot \overrightarrow{OB} = \overrightarrow{OA} \cdot \overrightarrow{OC} = \overrightarrow{OC} \cdot \overrightarrow{OB}$

`````

`````{admonition} 证明
:class: tip dropdown

这是显然的：

$$
\overrightarrow{OA} \cdot \overrightarrow{OB} = \overrightarrow{OA} \cdot \overrightarrow{OC} \iff \overrightarrow{OA} \cdot \overrightarrow{CB} = 0 \iff OA \perp CB
$$

`````

`````{admonition} 定理
:class: important

O是内心$\iff a\overrightarrow{OA} + b\overrightarrow{OB} + c\overrightarrow{OC} = \overrightarrow{0}$

`````

`````{admonition} 证明
:class: tip dropdown

这是比较容易的：

$$
\begin{aligned} & a\overrightarrow{OA} + b\overrightarrow{OB} + c\overrightarrow{OC} = \overrightarrow{0} \\ \implies & (a+b+c)\overrightarrow{OA} +b\overrightarrow{AB}+c\overrightarrow{AB} = \overrightarrow{0} \\ \implies & \overrightarrow{AO} = \frac{1}{a+b+c}(b\overrightarrow{AB}+c\overrightarrow{AC}) \\ \implies & \overrightarrow{AO} = \frac{bc}{a+b+c}\left(\frac{1}{c}\overrightarrow{AB}+\frac{1}{b}\overrightarrow{AC}\right) \end{aligned}
$$

其中

$$
\frac{1}{c}\overrightarrow{AB}, \quad \frac{1}{b}\overrightarrow{AC}
$$

分别是AB、AC方向的单位向量，根据平行四边形定则（这里由于都是单位向量，因此是一个菱形），它们相加得到的AO就一定在角平分线上了。

$\implies$：这就不那么显然了。

我们首先介绍两个引理

````{admonition} 引理 · 角平分线
:class: note

在三角形ABC中，D在BC上，设AD是角A的平分线，那么：

$$
\frac{DB}{DC} = \frac{c}{b}
$$

此引理使用正弦定理很容易证明。

````

````{admonition} 引理 · 内心
:class: note

在三角形ABC中，D在BC上，设AD是角A的平分线，O是内心那么：

$$
\frac{OD}{OA} = \frac{a}{b+c}
$$

此引理使用正弦定理很容易证明。

````

那么我们就有

$$
\begin{aligned} & a\overrightarrow{OA} + b\overrightarrow{OB} + c\overrightarrow{OC} \\ \implies & a\overrightarrow{OA} +b(\overrightarrow{OD}+\overrightarrow{DB})+c(\overrightarrow{OD}+\overrightarrow{DC}) \\ \implies & a\overrightarrow{OA} + (b+c)\overrightarrow{OD} + b\overrightarrow{DB}+c\overrightarrow{DC} \end{aligned}
$$

根据第一个引理：

$$
b\overrightarrow{DB}+c\overrightarrow{DC} = \overrightarrow{0}
$$

根据第二个引理：

$$
a\overrightarrow{OA} + (b+c)\overrightarrow{OD} = \overrightarrow{0}
$$

至此原命题证毕。

`````

`````{admonition} 定理
:class: important

O是关于A的旁心$\iff a\overrightarrow{OA} = b\overrightarrow{OB} + c\overrightarrow{OC}$

`````

`````{admonition} 证明
:class: tip dropdown

证明不做要求。

`````
