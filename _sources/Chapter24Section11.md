# 计算空间距离

## 点到平面的距离

`````{admonition} 定理
:class: important

点 $P$ 到平面 $A B C$ 的距离可以通过以下公式计算：

$$
d = \frac{|\overrightarrow{n} \cdot \overrightarrow{A P}|}{|\overrightarrow{n}|}
$$

其中，$\overrightarrow{n}$ 是平面的法向量，$\overrightarrow{A P}$ 是从平面上一点 $A$ 到点 $P$ 的向量。

`````

## 线面角与点面距的计算

`````{admonition} 习题 3
:class: note

如图，在四棱柱 $A B C D-A_1 B_1 C_1 D_1$ 中，$A A_1 \perp$ 平面 $A B C D$ ，底面 $A B C D$ 是平行四边形，$A B=A D=B D=A A_1=2$ 。

(1)  求直线 $B D_1$ 与平面 $A C D_1$ 所成角的正弦值；

(2)  求点 $B_1$ 到平面 $A C D_1$ 的距离．

![计算空间距离 · 图 242](images/fig-242.svg)

`````

## 平行平面的距离

`````{admonition} 定理
:class: important

以上，直接转化为点到平面的距离就能算了。

`````

`````{admonition} 例题 27
:class: note

在棱长为 2 的正方体 $A B C D-A_1 B_1 C_1 D_1$ 中，求

1. 直线 $B C$ 与平面 $A B C_1 D_1$ 所成的角；

1. 求平面 $A_1 B D$ 与平面 $B_1 D_1 C$ 的距离；

1. 求三棱雉 $B_1-A_1 B D$ 外接球的表面积；

`````

![计算空间距离 · 图 243](images/fig-243.svg)

## 点到直线的距离

`````{admonition} 定理
:class: important

原稿待补充。

`````

## 异面直线的距离

`````{admonition} 定义
:class: important

两条异面直线之间的距离是指其中一条直线上任意一点到另一条直线距离的最小值。

`````

`````{admonition} 定理
:class: important

$AB$为异面直线 $a$、$b$ 的公垂线段，$\overrightarrow{n}$ 为直线$AB$的方向向量，$E$、$F$分别为直线 $a$、$b$ 上的任意一点，则

$$
|AB| = \frac{|\overrightarrow{EF} \cdot \overrightarrow{n}|}{|\overrightarrow{n}|}
$$

`````

![计算空间距离 · 图 478](images/fig-478.svg)

*异面直线公垂线段示意图*

`````{admonition} 证明
:class: tip dropdown

显然 $\overrightarrow{AB} = \overrightarrow{AE} + \overrightarrow{EF} + \overrightarrow{FB}$，
因为 $\overrightarrow{n}$ 是公垂线 $AB$ 的方向向量，所以 $\overrightarrow{n} \perp a$ 且 $\overrightarrow{n} \perp b$。
又因为 $\overrightarrow{AE}$ 在直线 $a$ 上，$\overrightarrow{FB}$ 在直线 $b$ 上，所以 $\overrightarrow{AE} \perp \overrightarrow{n}$，$\overrightarrow{FB} \perp \overrightarrow{n}$。
因此，它们的点积为零：

$$
\overrightarrow{AE} \cdot \overrightarrow{n} = 0, \quad \overrightarrow{FB} \cdot \overrightarrow{n} = 0
$$

所以，我们将 $\overrightarrow{AB}$ 与 $\overrightarrow{n}$ 作点积：

$$
\overrightarrow{AB} \cdot \overrightarrow{n} = (\overrightarrow{AE} + \overrightarrow{EF} + \overrightarrow{FB}) \cdot \overrightarrow{n}
$$

$$
\overrightarrow{AB} \cdot \overrightarrow{n} = \overrightarrow{EF} \cdot \overrightarrow{n}
$$

两边取绝对值：

$$
|\overrightarrow{AB} \cdot \overrightarrow{n}| = |\overrightarrow{EF} \cdot \overrightarrow{n}|
$$

$$
|AB| = \frac{|\overrightarrow{EF} \cdot \overrightarrow{n}|}{|\overrightarrow{n}|}
$$

`````
