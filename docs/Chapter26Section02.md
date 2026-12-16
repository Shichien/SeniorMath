# 直线相关的题型

## 直线过定点问题

`````{admonition} 定理
:class: important

直线恒过顶点，是让参数的影响消失。若直线方程含参数 $m$ ，将其化成：
$m \square+\Delta=0$ 的形式，其中 $\square$ 和 $\triangle$ 是不含 $m$ 的式子。

则方程组 $\left\{\begin{array}{l}\square=0 \\ \Delta=0\end{array}\right.$ 的解就是直线所过定点。

`````

`````{admonition} 例题 15
:class: note

- 求直线 $(m+1)x+my-2m-1=0$ 恒过的定点。

- 求直线 $y=kx+2k$ 过的定点。

`````

`````{admonition} 例题 16
:class: note

求直线所过的定点。

- 不论 $m$ 取何值，直线 $2 m x+(m+1)(x-y)+y-5=0$ 恒过定点。

- （2）直线 $(2 m+1) x+(m+1) y=7 m+4$ 恒过定点。

`````

`````{admonition} 例题 17
:class: note

求证：直线 $\left(2 m^2+8 m+3\right) x-\left(3 m^2+m-4\right) y+4 m^2-6 m-11=0$ ，无论$m$取何值，该直线恒过定点．

`````

`````{admonition} 例题 18
:class: note

已知函数 $f(x)=\mathrm{e}^x+a x+1$ ．
若函数 $f(x)$ 的图象恒过定点 $P$ ，且在定点 $P$ 处的切线方程与直线 $3 x+y+1=0$ 平行，求定点 $P$ 的坐标和实数 $a$ 的值；

`````

`````{admonition} 例题 19
:class: note

对任意的实数 $k$ ，直线 $y=k x+1$ 与圆 $x^2+y^2=2$ 的位置关系是$\bigl(\qquad\bigr)$

**A.** 相离

**B.** 相切

**C.** 相交但直线不过圆心

**D.** 相交且直线过园心

`````

`````{admonition} 例题 20
:class: note

已知直线 $l_1: x+(m+1) y+1=0, l_2:(m+1) x+y-1=0$ ．

- 若 $l_1 / / l_2$ ，求 $m$ 的值．

- 设直线 $l_1$ 过的定点为 $A$ ，直线 $l_2$ 过的定点 $B$ ，且当 $m=1$ 时，直线 $l_1$ 与 $l_2$ 交点为 $C$ ，求 $\triangle A B C$ 中 $B C$ 边上的高所在直线的方程．

`````

`````{admonition} 例题 21
:class: note

若关于 $t$ 的方程 $(t^2-1)x+ty+t=0$ 表示过定点的一簇直线，求该定点的坐标。

`````

`````{admonition} 解答
:class: tip dropdown

设定点坐标为 $(x_0,y_0)$，则对任意 $t$，有：

$$
(t^2-1)x_0+ty_0+t=0
$$

将上式展开并按 $t$ 的幂次整理：

$$
t^2x_0+t(y_0+1)-x_0=0
$$

由于该等式对任意 $t$ 成立，所以 $t$ 的各次幂系数必须为零：

$$
\begin{cases} x_0=0 \\ y_0+1=0 \\ -x_0=0 \end{cases}
$$

所以定点坐标为 $(0,-1)$。

`````

## 直线和线段有交点

`````{admonition} 定理
:class: important

可以直接求端点的斜率出来，也可以用线性规划的知识来解决。

![直线相关的题型 · 图 486](images/fig-486.png)

`````

`````{admonition} 例题 22
:class: note

已知直线 $k x-y+2=0$ 和以 $M(3,-2), ~ N(2,5)$ 为端点的线段相交，则实数 $k$ 的取值范围为 $\bigl(\qquad\bigr)$

**A.** $\left(-\infty,-\frac{4}{3}\right]$

**B.** $\left[\frac{3}{2},+\infty\right)$

**C.** $\left[-\frac{4}{3}, \frac{3}{2}\right]$

**D.** $\left(-\infty, \frac{4}{3}\right] \cup\left[\frac{3}{2},+\infty\right)$

`````

`````{admonition} 例题 23
:class: note

已知点 $A(-2,3), ~ B(3,-1)$ ，若直线 $l$ 过点 $P(0,-1)$ 且与线段 $A B$ 相交，则直线 $l$ 的斜率 $k$ 的取值范围是 $\underline{\qquad\qquad}$

`````

## 点到直线的距离公式

`````{admonition} 定理 · 点到直线的距离公式
:class: important

点 $P(x_0, y_0)$ 到直线 $Ax + By + C = 0$ 的距离 $d$ 为

$$
d = \frac{|Ax_0 + By_0 + C|}{\sqrt{A^2 + B^2}}.
$$

其中 $A, B$ 不同时为 $0$，且 $A^2 + B^2 \neq 0$.

`````

`````{admonition} 例题 24
:class: note

求点 $P(3,4)$ 到直线 $2x - y + 5 = 0$ 的距离。

`````

`````{admonition} 解答
:class: tip dropdown

将 $P(3,4)$ 和直线 $2x - y + 5 = 0$ 的系数代入，得：

$$
d = \frac{|2 \cdot 3 - 1 \cdot 4 + 5|}{\sqrt{2^2 + (-1)^2}} = \frac{|6 - 4 + 5|}{\sqrt{5}} = \frac{7}{\sqrt{5}} = \frac{7\sqrt{5}}{5}
$$

`````

`````{admonition} 例题 25
:class: note

求点 $P(2,-1)$ 到直线 $x - 2y + 3 = 0$ 的距离，并求点 $P$ 在该直线上的投影点坐标。

`````

`````{admonition} 例题 26
:class: note

曲线 $y=x^2$ 上的点到直线 $x-y-1=0$ 的最短距离是 $\underline{\qquad\qquad}$

````{admonition} 提示
:class: tip

设曲线上的点为 $(x_0, x_0^2)$. 直接带入点到直线的距离公式。

````

`````

## 平行直线间的距离公式

`````{admonition} 定理
:class: important

平行直线 $Ax + By + C_1 = 0$ 和 $Ax + By + C_2 = 0$ 之间的距离为

$$
d = \frac{|C_2 - C_1|}{\sqrt{A^2 + B^2}}.
$$

![直线相关的题型 · 图 487](images/fig-487.png)

`````

`````{admonition} 例题 27
:class: note

已知直线 $l_1: 2x - 3y + 4 = 0$ 和 $l_2: 2x - 3y - 6 = 0$ ，求它们之间的距离。

`````

## 直线到曲线上点距离的最小值

`````{admonition} 定理
:class: important

本质就是曲线上一点的切线和已知直线平行时，这两条直线之间的距离。

`````

`````{admonition} 定理 · 直线到曲线上点距离的最小值
:class: important

设曲线 $C$ 的方程为 $f(x,y) = 0$，直线 $L$ 的方程为 $Ax + By + C = 0$。
当曲线上一点 $P$ 的切线与直线 $L$ 平行时，点 $P$ 到直线 $L$ 的距离就是直线到曲线的最短距离。

![直线相关的题型 · 图 488](images/fig-488.png)

`````

`````{admonition} 例题 28
:class: note

求直线 $y=x-5$ 上的点到曲线 $y=x^2$ 的最短距离。

`````

## 两直线方程组的解关系

`````{admonition} 例题 29
:class: note

直线 $l_1: A_1 x+B_1 y+C_1=0$ 和直线 $l_2: A_2 x+B_2 y+C_2=0$ 的位置关系如表所示：

| 方程组 $\left\{\begin{array}{l}A_1 x+B_1 y+C_1=0, \\ A_2 x+B_2 y+C_2=0\end{array}\right.$ 的解 | 一组 | 无数组 | 无解 |
| --- | --- | --- | --- |
| 直线 $l_1$ 与 $l_2$ 的公共点个数 | 1 |  | 零个 |
| 直线 $l_1$ 与 $l_2$ 的位置关系 | $\underline{\qquad\qquad}$ | 重合 | $\underline{\qquad\qquad}$ |

`````

## 点关于直线对称

`````{admonition} 定理 · 点关于直线的对称
:class: important

若两点 $A(x_1, y_1), B(x_2, y_2)$ 关于直线 $ax+by+c=0$ 对称，则线段 $AB$ 的中点在直线上，且直线 $AB$ 与该直线垂直。

$$
\begin{cases} a \cdot \frac{x_1+x_2}{2} + b \cdot \frac{y_1+y_2}{2} + c = 0, \\ \frac{y_2-y_1}{x_1-x_2} \cdot k_l= -1. \end{cases}
$$

`````

`````{admonition} 例题 30
:class: note

(1)  已知点 $A(2,3)$ 关于直线 $l: 3x+4y-10=0$ 的对称点为 $B$. 求点 $B$ 的坐标.

(2)  已知点 $P(1,2)$ 关于某直线 $l$ 对称得到点 $Q(-3,4)$. 求直线 $l$ 的方程.

`````

## 线段的垂直平分线

`````{admonition} 例题 31
:class: note

线段的垂直平分线问题：

（1）  已知两点 $A(7,-4), ~ B(-5,6)$ 求线段 $A B$ 的垂直平分线的方程．

（2）  求经过两条直线 $2 x+y-8=0$ 和 $x-2 y+1=0$ 的交点，且平行于直线 $4 x-3 y-7=0$ 的方程．

`````

## 直线关于直线对称

`````{admonition} 定理
:class: important

转化为点到直线的对称问题即可。

![直线相关的题型 · 图 489](images/fig-489.png)

`````

`````{admonition} 例题 32
:class: note

已知直线 $l_1: 2x-y+3=0$ 关于直线 $l_2: x+2y-4=0$ 对称，得到直线 $l_3$。求直线 $l_3$ 的方程。

`````

`````{admonition} 例题 33
:class: note

已知直线 $l_1: x-y+3=0$ ，直线 $l: x-y-1=0$ ，若直线 $l_1$ 关于直线 $l$ 的对称直线为 $l_2$ ，则直线 $l_2$ 的方程为 $\underline{\qquad\qquad}$ ．

`````

`````{admonition} 例题 34
:class: note

若动点 $\mathrm{A}, \mathrm{B}$ 分别在直线 $l_1: x+y-7=0$ 和 $l_2: x+y-5=0$ 上移动，则 AB 的中点 $M$ 到原点的距离的最小值为

**A.** $3 \sqrt{2}$

**B.** $2 \sqrt{2}$

**C.** $3 \sqrt{3}$

**D.** $4 \sqrt{2}$

`````

`````{admonition} 例题 35
:class: note

直线 $x-2 y-1=0$ 关于直线 $y-x=0$ 对称的直线方程是$\bigl(\qquad\bigr)$

**A.** $2 x-y+1=0$

**B.** $2 x+y-1=0$

**C.** $2 x+y+1=0$

**D.** $x+2 y+1=0$

`````

## 直线关于点对称

`````{admonition} 定理 · 直线关于点对称
:class: important

如果直线 $l_1: Ax + By + C_1 = 0$ 关于点 $P(x_0, y_0)$ 对称得到直线 $l_2$，则 $l_2$ 与 $l_1$ 平行。

![直线相关的题型 · 图 490](images/fig-490.png)

`````

`````{admonition} 例题 36
:class: note

与直线 $3 x-4 y+5=0$ 关于坐标原点对称的直线方程为 $\underline{\qquad\qquad}$

`````

## 点到直线的最大距离

`````{admonition} 定理
:class: important

点到直线的最大距离等于点到直线的垂直距离。

![直线相关的题型 · 图 491](images/fig-491.png)

`````

`````{admonition} 例题 37
:class: note

已知点 $A(-1,0)$ 和点 $B$ 关于直线 $l: x+y-1=0$ 对称。

若直线 $l_1$ 过点 $B$ ，且使得点 $A$ 到直线 $l_1$ 的距离最大，求直线 $l_1$ 的方程．

`````

## 斜率构造

`````{admonition} 定理
:class: important

形如 $\frac{y-k}{x-h}$ 的式子可以构造为平面上一点 $(x,y)$ 与点 $(h,k)$ 形成的斜率。

`````

`````{admonition} 例题 38
:class: note

在平面直角坐标系 $x O y$ 中，动点 $M(x, y)$ 到 $A(-1,0)$、$B(1,0)$ 两点的距离的平方和为 $10$ ，则 $\frac{y+2}{x-1}$ 的取值范围为 $\underline{\qquad\qquad}$

`````

`````{admonition} 例题 39
:class: note

已知坐标平面内三点 $A(-2,-4), B(2,0), C(-1,1)$ ．

(1)  若 $A, B, C, D$ 可以构成平行四边形，且点 $D$ 在第一象限，求点 $D$ 的坐标；

(2)  若 $E(m, n)$ 是线段 $A C$ 上一动点，求 $\frac{n}{m-2}$ 的取值范围．

`````

`````{admonition} 例题 40
:class: note

已知点 $P$ 在直线 $x-2 y+1=0$ 上，点 $Q$ 在直线 $x-2 y+3=0$ 上，线段 $P Q$ 的中点为 $M\left(x_0, y_0\right)$ ，
且 $-1 \leqslant x_0 \leqslant 2$ ，则 $\frac{y_0}{x_0}$ 的取值范围是 $\underline{\qquad\qquad}$ ．

`````

## 直线与坐标轴形成的三角形

`````{admonition} 定理
:class: important

直线与坐标轴形成的三角形面积等于 $\frac{1}{2}$ 乘以直线与 $x$ 轴、$y$ 轴的截距的绝对值之积。

`````

`````{admonition} 例题 41
:class: note

已知直线 $l: 2 x+3 y-6=0$ 与坐标轴围成的三角形面积为 $\underline{\qquad\qquad}$

`````

`````{admonition} 例题 42
:class: note

已知直线 $l_1$ 的方程为 $y=-2 x+3$ ．

1. 若直线 $l_2$ 与 $l_1$ 平行，且过点 $(-1,3)$ ，求直线 $l_2$ 的方程；

1. 若直线 $l_2$ 与 $l_1$ 垂直，且 $l_2$ 与两坐标轴围成的三角形面积为 4 ，求直线 $l_2$ 的方程

`````

## 直线与最值问题

`````{admonition} 例题 43
:class: note

求过 $(1,2)$ 的直线和 $X$ 轴、$Y$ 轴正半轴形成的三角形的面积最小值。

`````

`````{admonition} 例题 44
:class: note

如图，某房地产公司要在荒地 ABCDE 上划出一块长方形土地（不改变方向）建造一幢 8 层的公寓，如何设计才能使公寓占地面积最大？

`````

![直线相关的题型 · 图 492](images/fig-492.png)

## 直线和对称光学

`````{admonition} 例题 45
:class: note

光线从点 $A(2,3)$ 射出，若镜面的位置在直线 $l: x+y+1=0$ 上，反射光线经过 $B$ $(1,1)$ ，求入射光线和反射光线所在直线的方程，并求光线从 $A$ 到 $B$ 所走过的路线长．

`````

`````{admonition} 提示
:class: tip

求出点 $\boldsymbol{A}$ 关于 $\boldsymbol{l}$ 的对称点，就可以求出反射光线的方程，进一步求得入射点的坐标，从而可求入射光线方程，可求光线从 $\boldsymbol{A}$ 到 $\boldsymbol{B}$ 所走过的路线长．

`````

`````{admonition} 定理 · 斜率与半角公式
:class: important

设已知直线的倾斜角为 $\alpha$，斜率为 $k_1$，则 $k_1=\tan\alpha$。所求直线的倾斜角为 $\beta = \alpha/2$，斜率为 $k_2 = \tan\beta$。利用正切的半角公式 $\tan\alpha = \frac{2\tan(\alpha/2)}{1-\tan^2(\alpha/2)}$ 建立关于 $k_2$ 的方程并求解，然后写出直线方程。

`````

`````{admonition} 例题 46
:class: note

若直线过点 $(-2,3)$ ，且倾斜角是直线 $3 x+4 y-5=0$ 的倾斜角的一半，则直线 l 的方程为 $\underline{\qquad\qquad}$

`````

## 直线方程的综合辨析

`````{admonition} 例题 47
:class: note

下列四个选项中，说法错误的是（
）

- 坐标平面内的任何一条直线均有倾斜角和斜率

- 直线 $a x+2 y+6=0$ 与直线 $x+(a-1) y+a^2-1=0$ 互相平行，则 $a=-1$

- 过 $\left(x_1, y_1\right),\left(x_2, y_2\right)$ 两点 $\left(x_1 \neq x_2, y_1 \neq y_2\right)$ 的所有直线的方程为 $\frac{y-y_1}{y_2-y_1}=\frac{x-x_1}{x_2-x_1}$

- 经过点 $(1,1)$ 且在 $x$ 轴和 $y$ 轴上截距都相等的直线方程为 $x+y-2=0$ ．

`````

`````{admonition} 例题 48
:class: note

下列说法正确的是

（1）  直线 $y=a x-2 a+4(a \in \mathrm{R})$ 恒过定点 $(2,4)$

（2）  直线 $y+1=3 x$ 在 $y$ 轴上的截距为 1

（3）  直线 $x+\sqrt{3} y+1=0$ の倾斜角为 $150^{\circ}$

（4）  已知直线 $l$ 过点 $P(2,4)$ ，且在 $x, y$ 轴上截距相等，则直线 $l$ 的方程为 $x+y-6=0$

`````
