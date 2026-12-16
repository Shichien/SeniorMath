# 椭圆的推导

(ellipse-definition)=
`````{admonition} 定义 · 第一定义
:class: important

**椭圆** 是平面内一动点 $P$ 与两定点 $F_1, F_2$ 距离之和为常数（大于 $|F_1F_2|$）的轨迹。

`````

`````{admonition} 定理 · 椭圆方程的推导过程
:class: important

已知两定点 $(c,0)$ 和 $(-c,0)$，动点 $A(x,y)$ 到这两点的距离之和为 $2a$，其中 $a>c$。求点 $A$ 的轨迹方程。

根据题意，得到下面方程：

(ellipse-1)=
$$
\sqrt{(x-c)^2+y^2}+\sqrt{(x+c)^2+y^2}=2a
$$

将式[（1）](#ellipse-1)两边同时乘以

$$
\sqrt{(x+c)^2+y^2}-\sqrt{(x-c)^2+y^2}
$$

利用平方差公式化简，得：

(ellipse-2)=
$$
\frac{2cx}{a}=\sqrt{(x+c)^2+y^2}-\sqrt{(x-c)^2+y^2}
$$

将式[（1）](#ellipse-1)与式[（2）](#ellipse-2)相加，得：

$$
2 a+\frac{2 c x}{a}=2 \sqrt{(x+c)^2+y^2}
$$

两侧平方，得：

$$
a^2+2 c x+\frac{x^2 c^2}{a^2}=(x+c)^2+y^2
$$

记 $b^2=a^2-c^2$，移项后得到：

$$
\frac{x^2}{a^2}+\frac{y^2}{b^2}=1\qquad \bigl(a>b>0\bigr)
$$

`````

`````{admonition} 定义 · 椭圆的焦点
:class: important

椭圆定义中的两个定点称为椭圆的**焦点**。设椭圆的方程为

$$
\frac{x^2}{a^2}+\frac{y^2}{b^2}=1\qquad \bigl(a>b>0\bigr)
$$

则焦点坐标为 $(\pm c, 0)$，其中 $c=\sqrt{a^2-b^2}$。

`````

`````{admonition} 定理 · 椭圆的图像
:class: important

![椭圆的推导 · 图 512](images/fig-512.svg)

![椭圆的推导 · 图 513](images/fig-513.svg)

`````

`````{admonition} 例题 1
:class: note

分别写出满足下列条件的动点 $P$ 的轨迹方程：

1. 点 $P$ 到点 $F_1(-3,0)$、$F_2(3,0)$ 的距离之和为 $10$；

1. 点 $P$ 到点 $F_1(0,-2)$、$F_2(0,2)$ 的距离之和为 $12$；

1. 点 $P$ 到点 $F_1(-4,0)$、$F_2(4,0)$ 的距离之和为 $8$。

`````

`````{admonition} 例题 2
:class: note

（判断正误）方程 $\frac{x^2}{m}+\frac{y^2}{n}=1\;\bigl(m>0, n>0\bigr)$ 不一定表示椭圆 $\bigl(\qquad\bigr)$．

`````

`````{admonition} 例题 3
:class: note

从集合 $\{3,5,7,9,11\}$ 任取两个数作为 $a, b$，可以得到不同的焦点在 $x$ 轴上的椭圆方程 $\frac{x^2}{a^2}+\frac{y^2}{b^2}=1$ 的个数为 $\bigl(\qquad\bigr)$

**A.** $25$

**B.** $20$

**C.** $10$

**D.** $16$

`````
