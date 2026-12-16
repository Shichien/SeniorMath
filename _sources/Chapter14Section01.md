# 一次函数与二次函数

## 一次函数

`````{admonition} 定义
:class: important

一次函数是指形如 $f(x) = ax + b$ 的函数，其中 $a, b$ 为常数，且 $a \neq 0$。一次函数的图像是一条直线。

`````

`````{admonition} 定义
:class: important

$k=\frac{y_1-y_2}{x_1-x_2}$，$(x_1,y_1),(x_2,y_2)$为直线上两个不同的点

只需要联立即可解：

$$
\begin{cases} y_1 = k x_1 + b \\ y_2 = k x_2 + b \end{cases}
$$

这个式子还可以写为：

$k=\tan \alpha,\alpha$为直线与$x$轴正半轴的夹角。

![一次函数与二次函数 · 图 394](images/fig-394.png)

`````

`````{admonition} 定理 · 截距
:class: important

一次函数的图像与 $x$ 轴的交点为 $\left(-\frac{b}{a}, 0\right)$，与 $y$ 轴的交点为 $(0, b)$。

![一次函数与二次函数 · 图 395](images/fig-395.png)

`````

`````{admonition} 例题 1
:class: note

求函数 $f(x) = 2x + 3$ 在 $x$ 轴上的截距和在 $y$ 轴上的截距。

`````

`````{admonition} 注意
:class: warning

截距也有正负之分！

`````

`````{admonition} 例题 2
:class: note

求直线 $y= 3x - 4$ 在 $x$ 轴和 $y$ 轴上的截距。

`````

### 正比例函数

`````{admonition} 定义 · 正比例函数
:class: important

形如$y=kx+b(k\ne 0)$的函数为一次函数。（$b=0$时为正比例函数，正比例函数也是一次函数）。

`````

### 直线走势与斜率的关系

`````{admonition} 定理
:class: important

1. $|k|$越大，直线越陡峭，越接近$y$轴；

1. $|k|$越小，直线越平缓，越接近$x$轴。

1. $k>0$，$y$随着$x$增大而增大；$k<0$，$y$随着$x$增大而减小。

![一次函数与二次函数 · 图 396](images/fig-396.png)

`````

### 直线的单调性

`````{admonition} 定理
:class: important

若$x$取值范围为$x_1<x<x_2$

$k>0$时，$f(x_1)$为最小值，$f(x_2)$为最大值。

$k<0$时，$f(x_1)$为最大值，$f(x_2)$为最小值。

![一次函数与二次函数 · 图 397](images/fig-397.png)

`````

`````{admonition} 例题 3 · 线性换元
:class: note

若 $x \in [\frac{\pi}{3}, \frac{\pi}{4}]$，求：

1. $2x+\frac{\pi}{3}$ 的取值范围

1. $-2x-\frac{\pi}{4}$ 的取值范围

`````

### 直线的推论

`````{admonition} 推论
:class: note

- $k=1$时，直线与$x$轴正半轴夹角为$45^\circ$

- $k=-1$时，直线与$x$轴正半轴夹角为$135^\circ$

- $k=\frac{\sqrt3}{3}$时，直线与$x$轴正半轴夹角为$30^\circ$

- $k=-\frac{\sqrt3}{3}$时，直线与$x$轴正半轴夹角为$150^\circ$

- $k=\sqrt3$时，直线与$x$轴正半轴夹角为$60^\circ$

- $k=-\sqrt3$时，直线与$x$轴正半轴夹角为$120^\circ$

`````

`````{admonition} 推论
:class: note

$k=0\Leftrightarrow$直线垂直于$y$轴。$k\to \infty$ 不存在$\Leftrightarrow$直线垂直于$x$轴。

`````

### 一次函数所过的象限问题

*一次函数过的象限*

|  | $b>0$ | $b<0$ |
| --- | --- | --- |
| $k>0$ | 一三二 | 一三四 |
| $k<0$ | 二四一 | 二四三 |

`````{admonition} 例题 4
:class: note

一次函数$y=kx+b$在定义域$0\le x \le 2$内的最大值为$4$，最小值为$-2$，求一次函数的解析式。

`````

`````{admonition} 例题 5
:class: note

直线$y=kx+b$不经过第二象限，求$k$和$b$的取值范围。

`````

## 平移与对称

`````{admonition} 定理
:class: important

将一次函数$y=kx+b$沿着某个方向平移$a(a>0)$个单位。

向上平移后的解析式为$y=kx+b+a$

向下平移后的解析式为$y=kx+b-a$

向左平移后的解析式为$y=k(x+a)+b$

向右平移后的解析式为$y=k(x-a)+b$

口诀：左加右减，上加下减。

![一次函数与二次函数 · 图 398](images/fig-398.png)

`````

`````{admonition} 定理
:class: important

将一次函数$y=kx+b$沿着某个方向作对称变换。

沿着$x$轴对称后的解析式为$y=-kx-b$

沿着$y$轴对称后的解析式为$y=-kx+b$

关于原点对称后的解析式为$y=kx-b$

![一次函数与二次函数 · 图 399](images/fig-399.png)

`````

`````{admonition} 注意
:class: warning

对于所有的函数和方程，在图像上的平移都只针对 $x$ 或 $y$ 而言。

例如 $\sin \left(3x+\frac{\pi}{6}\right)$ 如果向左平移 $\frac6\pi$ 个单位长度呢？

`````

`````{admonition} 例题 6
:class: note

点$C$为直线$y=x$上与原点不重合的点，直线$y=2x+1$与$x$轴和$y$轴分别交于$A,B$两点，
将直线沿着射线$OC$方向平移$3\sqrt2$个单位，求平移后直线的解析式。

`````

`````{admonition} 例题 7
:class: note

将一次函数$y=-3x+4$向下平移$1$个单位相当于向$\underline{\qquad\qquad}$(填左或右)平移$\underline{\qquad\qquad}$个单位。

`````

## 垂直直线的斜率关系

`````{admonition} 定理
:class: important

若直线$y=k_1x+b_1$与直线$y=k_2x+b_2$相垂直，则有：

$$
k_1\cdot k_2=-1
$$

![一次函数与二次函数 · 图 400](images/fig-400.png)

`````

`````{admonition} 例题 8
:class: note

已知坐标系内两点$A(x_1,y_1),B(x_2,y_2)$，求线段$AB$垂直平分线的解析式。

`````

`````{admonition} 解答
:class: tip dropdown

设线段$AB$垂直平分线的解析式为$y=kx+b$，则有：

$$
\begin{cases}k\cdot \frac{y_1-y_2}{x_1-x_2}=-1 \\ \frac{y_1+y_2}{2}=k\cdot \frac{x_1+x_2}{2}+b \\ \end{cases}
$$

`````

`````{admonition} 推论
:class: note

点$(a,b)$关于直线$y=x$的对称点为$(b,a)$

点$(a,b)$关于直线$y=-x$的对称点为$(-b,-a)$

`````

`````{admonition} 例题 9
:class: note

在平面直角坐标系中，定义点$(-b,-a)$为点$(a,b)$的关联点。若一个点和它的关联点在同一个象限，判断该点所在的象限。

`````

`````{admonition} 例题 10
:class: note

在平面直角坐标系中，$A(0,3),B(4,0)$，点$C$在坐标轴上且满足$CA=CB$，求$C$点坐标。

`````

`````{admonition} 例题 11
:class: note

若直线$y_1=3x+2$与直线$y_2=kx+b$关于直线$y=x$对称，求直线$y_2$的解析式。

`````

## 直线交点与方程解的关系

`````{admonition} 定理
:class: important

已知直线$y=k_1x+b_1$和直线$y=k_2x+b_2$

若$k_1\ne k_2$，两条直线有唯一交点。

若$k_1 = k_2, b_1 \ne b_2$，两条直线平行，没有交点。

若$k_1 = k_2, b_1 = b_2$，两条直线重合，有无数个交点。

![一次函数与二次函数 · 图 401](images/fig-401.png)

`````

`````{admonition} 定理
:class: important

直线$y=k_1x+b_1$与直线$y=k_2x+b_2$的交点$(x_0,y_0)$是方程组

$$
\begin{cases} k_1x-y+b_1=0 \\ k_2x-y+b_2=0 \\ \end{cases}
$$

的解。

- 两条直线有唯一交点 $\Leftrightarrow$ 方程组有唯一解。

- 两条直线平行 $\Leftrightarrow$ 方程组无解。

- 两条直线重合 $\Leftrightarrow$ 方程组有无数解。

![一次函数与二次函数 · 图 402](images/fig-402.png)

`````

`````{admonition} 例题 12
:class: note

设$b>a$，在同一直角坐标系下画出一次函数$y=bx+a$和一次函数$y=ax+b$的图像。

`````

`````{admonition} 例题 13
:class: note

直线$y=3x-1$与直线$y=x-k$的交点在第四象限，求$k$的取值范围。

`````

## 一次函数与不等式

`````{admonition} 定理
:class: important

若一次函数$y=kx+b$与$x$轴交点为$(x_0,0)$，则有：

方程$kx+b=0$的解为$x=x_0$.

- 若$k>0$，不等式$kx+b>0$的解集为$x>x_0$

- 若$k<0$，不等式$kx+b>0$的解集为$x<x_0$

![一次函数与二次函数 · 图 403](images/fig-403.png)

`````

`````{admonition} 定理
:class: important

若一次函数$y=k_1x+b_1$与一次函数$y=k_2x+b_2$相交于$(x_0,y_0)$，且$k_1>k_2$，则有：

- $k_1x+b_1>k_2x+b_2$的解集为$x>x_0$

- $k_1x+b_1<k_2x+b_2$的解集为$x<x_0$

![一次函数与二次函数 · 图 404](images/fig-404.png)

`````

`````{admonition} 定理
:class: important

如下图，若一次函数$y=k_1x+b_1$反比例函数$y=\frac{k_2}{x}$两支相交于$N(x_1,y_1),M(x_2,y_2)$两点，则有：

- $k_1x+b_1>\frac{k_2}{x} \Leftrightarrow x_1<x<0$或$x>x_2$

- $k_1x+b_1<\frac{k_2}{x} \Leftrightarrow x<x_1$或$0<x<x_2$

![一次函数与二次函数 · 图 405](images/fig-405.png)

`````

`````{admonition} 例题 14
:class: note

一次函数$y=kx+b$与$x$轴交于$(2,0)$，求不等式$kx+b>3k$的解集。

`````

`````{admonition} 例题 15
:class: note

一次函数$y=k_1x+b_1$和一次函数$y_2=k_2x+b_2$满足无论$x$取何值，$y_1>y_2$恒成立，判断$k_1$与$k_2$，$b_1$与$b_2$的关系。

`````

`````{admonition} 例题 16
:class: note

一次函数$y_1=3x+2$和一次函数$y_2=\frac{1}{3}x-\frac{2}{3}$满足$x>m$时，$y_1>y_2$恒成立，求$m$的取值范围。

`````

`````{admonition} 例题 17
:class: note

已知$f(x)=x-1,g(x)=\frac{2}{x}$，定义$h(x)=\max(f(x),g(x))$，
其中$\max(a,b)= \begin{cases} a & a \ge b \\ b & a<b \end{cases}$，即取两者的最大值。
求$h(x)$的最小值。

`````

## 一次函数中的坐标轴问题

`````{admonition} 例题 18
:class: note

直线$y=kx+5$与坐标轴围成的三角形的周长为30，求$k$的值。

`````

`````{admonition} 例题 19
:class: note

直线$y=kx-3$与坐标轴围成的三角形的面积为6，求$k$的值。

`````

`````{admonition} 例题 20
:class: note

直线$y=kx+b$图像经过点$P(3,2)$且与$x$轴正半轴和$y$轴正半轴分别交于$A,B$两点，且$OA+OB=12$，求一次函数的解析式。

`````

## 一次函数中的面积问题

`````{admonition} 定理
:class: important

如图，$\triangle ABC$面积可以表示为$\frac{1}{2}$水平宽·铅垂高。

设$A(x_1,y_1),B(x_2,y_2),C(x_3,y_3)$

根据$A,B$坐标算出直线的解析式，求出$D$点坐标$(x_4,y_4)$：

$$
S_{\triangle ABC}=\frac{1}{2}|x_2-x_1||y_3-y_4|
$$

![一次函数与二次函数 · 图 406](images/fig-406.png)

`````

## 一次函数过定点问题

`````{admonition} 例题 21
:class: note

求一次函数$y=(2-k)x+3k$过的定点。

`````

`````{admonition} 解答
:class: tip dropdown

一次函数过定点，说明存在一组点$(x,y)$满足无论$k$取何值，等式$y=(2-k)x+3k$恒成立。
说明$k$的所有系数为零。

根据：

$$
(3-x)k+2x-y=0
$$

可得：

$$
\begin{cases} 3-x=0 \\ 2x-y=0 \\ \end{cases} \Rightarrow x=3,y=6
$$

所以一次函数过定点(3,6)

`````

`````{admonition} 例题 22
:class: note

若$(2k-1)x-(k-3)y-(k-4)=0$是$y$关于$x$的一次函数，求$k$的取值范围，并求出当$k$满足取值范围时，一次函数恒过的定点。

`````

`````{admonition} 例题 23
:class: note

平面直角坐标系有两点$A(4,5),B(6,9)$，若一次函数$y=kx-2k+3$与线段$AB$有交点，求$k$的取值范围。

`````

## 一次函数与将军饮马问题

`````{admonition} 定理
:class: important

如图，在直线$l$上找一点$P$，使得以下结论成立.

1. $PB+PA$最小，作$B$关于$l$的对称点$B'$，$P$为$AB'$与$l$的交点。最小值为$|AB'|$

1. $|PA-PB|$最小，$P$为线段$AB$垂直平分线与$l$的交点。最小值为0

1. $|PA-PB|$最大，$P$为$AB$延长线与$l$的交点。最大值为$|AB|$

![一次函数与二次函数 · 图 407](images/fig-407.png)

`````

`````{admonition} 例题 24
:class: note

已知平面直角坐标系两点$A(2,3),B(4,5)$，$C$在$x$轴上，求满足下列条件的$C$的坐标以及相应的最值。

- $CA+CB$最小

- $|CA-CB|$最小

- $|CA-CB|$最大

`````

## 两点之间的距离构造

`````{admonition} 定理 · 两点间的距离公式
:class: important

在平面直角坐标系中，已知两点$A(x_1,y_1),B(x_2,y_2)$，则有：

- $AB=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$

`````

`````{admonition} 例题 25
:class: note

- 求根式$\sqrt{x^2-4x+13}+\sqrt{x^2-8x+41}$的最小值，并求出取最小值时$x$的取值。

- 求根式$\sqrt{x^2-8x+41}-\sqrt{x^2-4x+13}$的最大值，并求出取最大值时$x$的取值。

`````

`````{admonition} 例题 26
:class: note

已知平面直角坐标系两点$A(4,6),B(6,4)$，$C$在$y$轴上，$D$在$x$轴上，求使得四边形$ABCD$周长最小的$D$点坐标。

`````

## 一次函数几何综合

`````{admonition} 例题 27
:class: note

已知一次函数$y=-2x+4$的图像与$x$轴、$y$轴分别交于点$B,A$，以$AB$为边在第一象限内作等腰直角三角形$ABC$，且$\angle ABC=90^\circ$，
$BA=BC$，作$OB$的垂直平分线$l$交直线$AB$于点$E$，交$x$轴于点$G$.

1. 求点$C$的坐标。

1. 在$OB$垂直平分线$l$上有一点$M$，且点$M$与点$C$位于直线$AB$的同侧，使得$2S_{\triangle ABM}=S_{\triangle ABC}$,求点$M$的坐标。

1. 在 (2) 的条件下，联结$CE,CM$, 判断$\triangle CEM$的形状，并给予证明。

`````

![一次函数与二次函数 · 图 219](images/fig-219.png)

## 一次函数图像分析

`````{admonition} 例题 28
:class: note

甲、乙两人在笔直的湖边公路上同起点、同终点、同方向匀速步行2400米，先到终点的人原地休息。
已知甲先出发4分钟，在整个步行过程中，甲、乙两人间的距离（米）与甲出发的时间（分）之间的关系如图中折线
$OA-AB-BC-CD$所示。

- 求线段$AB$的表达式，并写出自变量$x$的取值范围。

- 求乙的步行速度。

- 求点$C,D$的坐标。

`````

![一次函数与二次函数 · 图 220](images/fig-220.png)

*练习图*

## 一次函数与实际应用

`````{admonition} 例题 29
:class: note

某自来水公司每月用水收费标准如下：每月固定水处理费$a$元，若当月用水量未超过$b$升，每升水价格为$c$元。
若超过$b$升，超过的部分每升水的单价为$1.5c$元。已知当月有三户人家用水量与计价如下表所示，求$a,b,c$的值。

`````

*用户用水量*

| 用户 | 用水量(升) | 价格(元) |
| --- | --- | --- |
| A | 6 | 16 |
| B | 8 | 20 |
| C | 16 | 42 |
