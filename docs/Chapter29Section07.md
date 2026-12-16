# 椭圆中的最值问题

`````{admonition} 定理 · 椭圆的范围
:class: important

在椭圆 $\frac{x^2}{a^2}+\frac{y^2}{b^2}=1(a>b>0)$ 上的点可以改写成 $x^2=a^2 \left(1-\frac{y^2}{b^2}\right)$，因此 $x$ 的取值范围是 $[-a, a]$，$y$ 的取值范围是 $[-b, b]$。

`````

`````{admonition} 例题 37
:class: note

已知椭圆的标准方程为 $\frac{x^2}{4}+\frac{y^2}{3}=1$ ，下列说法正确的是 $\bigl(\qquad\bigr)$

**A.** 椭圆的长轴长为 2

**B.** 椭圆的焦点坐标为 $\left(\sqrt{7}, 0\right),\left(-\sqrt{7}, 0\right)$

**C.** 椭圆关于直线 $y=x$ 对称

**D.** 当点 $\left(x_0, y_0\right)$ 在椭圆上时，$\left|y_0\right| \leq \sqrt{3}$

`````

`````{admonition} 例题 38
:class: note

已知全集 $U=\mathbf{R}$ ，集合 $M=\left\{x \left\lvert\, \frac{x^2}{4}+y^2=1\right.\right\}, N=\left\{x \left\lvert\, \frac{x-3}{x+1} \leq 0\right.\right\}$ ，则集合 $P=\{x| | 2 x+3 \mid \leq 1\}$ 可表示为 $\bigl(\qquad\bigr)$

**A.** $M \cap N$

**B.** $M \cap \bar{N}$

**C.** $M \cup N$

**D.** $\bar{M} \cap N$

`````

`````{admonition} 注意
:class: warning

圆锥曲线的本质是二元函数，出题人很喜欢和函数最值结合起来考察。

`````

`````{admonition} 提示
:class: tip

若问椭圆上的点到某个定点（一般是在坐标轴上，否则不好做）的距离，可以将椭圆上的这个点设为 $(x_0,y_0)$ 直接用两点间的距离公式。但代入后，会出现两个变量，此时最好的方案是利用点在椭圆上，即满足：$\frac{x_0^{2}}{a^2}+\frac{y_0^{2}}{b^2}=1$，联立两个式子消元，转化为函数最值问题。

`````

`````{admonition} 例题 39
:class: note

已知椭圆 $C: \frac{x^{2}}{4}+y^{2}=1$ ，则椭圆 $C$ 上的点到点 $B(0,1)$ 的距离的最大值是

**A.** $2$

**B.** $\frac{16}{3}$

**C.** $\frac{4 \sqrt{3}}{3}$

**D.** $\sqrt{5}$

`````

`````{admonition} 提示
:class: tip

此时构造出的函数多为二次函数，注意函数由两个部分组成：解析式和定义域，缺一不可。

`````

`````{admonition} 例题 40
:class: note

已知点 $P\left(x_0, y_0\right)$ 是椭圆 $C: \frac{x^2}{5}+y^2=1$ 上的动点，若 $A(1,0)$ ，则 $|P A|$ 的最小值为 $\underline{\qquad\qquad}$.

`````

`````{admonition} 定理 · 定一动一
:class: important

有一个特殊情况，和圆结合起来考。这类问题常被描述为具有两个动点，求最值时，可以考虑将其中一个点定下来。求最小值，就是点到圆心的距离减去半径（$PO-r$），最大值则为（$PO+r$）。

`````

`````{admonition} 例题 41
:class: note

设 $P, Q$ 分别为圆 $x^{2}+(y-6)^{2}=2$ 和椭圆 $\frac{x^{2}}{10}+y^{2}=1$ 上的点，则 $P, Q$ 两点间的最大距离是

**A.** $5 \sqrt{2}$

**B.** $\sqrt{46}+\sqrt{2}$

**C.** $7+\sqrt{2}$

**D.** $6 \sqrt{2}$

`````

## 与直线距离相关的最值

`````{admonition} 提示
:class: tip

实际上，绘制一个椭圆，再随意绘制一条不和椭圆相交的直线，大致摆弄一下，就能看出当某个点的切线和外面这条直线平行时，距离是最小的。那距离最大也比较容易考虑了。

`````

`````{admonition} 例题 42
:class: note

已知椭圆 $C: \frac{x^{2}}{9}+\frac{y^{2}}{4}=1$ ，则椭圆 $C$ 上的点到直线 $l: x+2 y-25=0$ 的距离的最大值为

**A.** $3 \sqrt{5}$

**B.** $4 \sqrt{5}$

**C.** $5 \sqrt{5}$

**D.** $6 \sqrt{5}$

`````

`````{admonition} 习题 2
:class: note

已知直线 $4x+3y-12=0$ 与 $x$ 轴、 $y$ 轴交于 $A, B$ 两点，点 $P$ 为圆 $C:(x-3)^{2}+(y-4)^{2}=4$ 上的动点，则

- 直线 $AB$ 与圆 $C$ 相离

- $\triangle ABC$ 的面积为 $12$

- 当 $\angle PBA$ 最小时，$|PB|=\sqrt{5}$

- 点 $P$ 到直线 $AB$ 距离的最大值为 $\frac{32}{5}$

`````
