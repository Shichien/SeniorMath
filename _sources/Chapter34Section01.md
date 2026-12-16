# 概率模型

## 古典概型

`````{admonition} 例题 1
:class: note

从 $\dfrac14,\dfrac12,\dfrac34$ 中等可能地取一个数，记为 $x$，放回后再独立地取一次，记为 $y$．求 $x+y<\dfrac32$ 的概率．

`````

先不急着算．两次取出的数的和只有 $\dfrac12,\dfrac34,1,\dfrac54,\dfrac32$ 这五种可能，只有最后一种不满足要求，答案是不是 $\dfrac45$ 呢？

`````{admonition} 解答
:class: tip dropdown

我们把第一次取出的数放在横轴上，第二次取出的数放在纵轴上．每取两次，就得到图中的一个点．

![概率模型 · 图 535](images/fig-535.svg)

看蓝色虚线，和为 $1$ 有 $\left(\dfrac14,\dfrac34\right),\left(\dfrac12,\dfrac12\right),\left(\dfrac34,\dfrac14\right)$ 三种取法，而和为 $\dfrac32$ 只有一种取法．所以这五个和出现的可能性并不相同．

等可能的是图中的 $9$ 个点，去掉右上角的红点即可．故 $P\left(x+y<\dfrac32\right)=1-\dfrac19=\dfrac89$．

`````

`````{admonition} 定义 · 古典概型
:class: important

如果一次试验的基本事件只有有限个，并且每个基本事件发生的可能性相同，则称这种概率模型为古典概型．设基本事件共有 $n$ 个，事件 $A$ 包含其中的 $m$ 个，则

$$
P(A)=\frac{m}{n}.
$$

`````

`````{admonition} 提示
:class: tip

列举的时候，先问自己一句：我数出来的这几种情况，真的等可能吗？

`````

`````{admonition} 例题 2 · 变式
:class: note

把上题中的“放回”改为“不放回”，求 $x+y=1$ 的概率．

`````

`````{admonition} 解答
:class: tip dropdown

不放回，第二次就不能再取第一次取过的数．把图中 $x=y$ 的三个点去掉，蓝色虚线上还剩两个点，故所求概率为 $\dfrac{2}{9-3}=\dfrac13$．

`````

`````{admonition} 例题 3 · 再想一想
:class: note

仍从这三个数中有放回地独立等可能取两次．若不区分先后顺序，共有六种搭配，其中两数不同的有三种．能否据此说两数不同的概率是 $\dfrac36$？

`````

`````{admonition} 解答
:class: tip dropdown

不能．比如 $\dfrac14$ 和 $\dfrac12$ 可以交换顺序，两个 $\dfrac14$ 却只能对应一个点．与其把九个点合并，还不如反过来数：两数相同的点恰好在直线 $y=x$ 上，共有三个，故两数不同的概率为 $1-\dfrac39=\dfrac23$．

`````

## 几何概型

还是求 $x+y<\dfrac32$ 的概率．如果不再限于刚才那三个数，而是在 $(0,1)$ 内任意取数，上图中的九个点就变成了整个单位正方形的内部．这时怎么数呢？

`````{admonition} 定义 · 几何概型
:class: important

在一个长度、面积或体积有限且大于零的区域 $\Omega$ 内均匀随机取一点，若事件 $A$ 对应的区域为 $D$，则

$$
P(A)=\frac{D\text{ 的几何度量}}{\Omega\text{ 的几何度量}}.
$$

这里的几何度量，在线段上指长度，在平面图形中指面积，在空间几何体中指体积．

`````

`````{admonition} 例题 4
:class: note

在区间 $(0,1)$ 内独立、均匀地随机取两个数 $x,y$，则两数之和小于 $\dfrac32$ 的概率为$\bigl(\qquad\bigr)$

**A.** $\dfrac18$

**B.** $\dfrac38$

**C.** $\dfrac58$

**D.** $\dfrac78$

`````

`````{admonition} 解答
:class: tip dropdown

令 $x=1$，得 $y=\dfrac12$；令 $y=1$，得 $x=\dfrac12$．连接这两点就画出了直线 $x+y=\dfrac32$ 在正方形内的部分．

要求的是直线下方五边形的面积，直接算不太方便，反过来看，右上角不就是一个等腰直角三角形吗？

$$
P\left(x+y<\frac32\right)=1-\frac12\times\frac12\times\frac12=\frac78.
$$

故选 D．

![概率模型 · 图 536](images/fig-536.svg)

`````

`````{admonition} 提示
:class: tip

把“小于”改为“小于或等于”，前面放回取数的题要多算一个红点，概率由 $\dfrac89$ 变为 $1$．这道题多算的是一条线段，它的面积为 $0$，概率仍为 $\dfrac78$．

`````

1. 如图（1），在等边 $\triangle ABC$ 中，$D,E,F$ 分别是 $AB,BC,CA$ 的中点．在 $\triangle ABC$ 内均匀随机取一点，此点落在阴影部分的概率为 $\underline{\qquad\qquad}$．

1. 如图（2），$\triangle ABC$ 是一个小型花园，阴影部分为与三边相切的圆形水池，$AB=10\,\mathrm{m}, AC=8\,\mathrm{m}, BC=6\,\mathrm{m}$．若一片树叶在花园内的落点均匀分布，则落入水池的概率为 $\underline{\qquad\qquad}$．（$\pi$ 取 $3$）

![概率模型 · 图 537](images/fig-537.svg)

`````{admonition} 解答
:class: tip dropdown

第 1 题，连接三边中点，原三角形恰好分成四个全等的小三角形，阴影占其中一个，故所求概率为 $\dfrac14$．

第 2 题，水池的半径从哪里来？把圆心与三个顶点分别连接，得到的三个小三角形以原三角形的三边为底，高恰好都是半径 $r$．由面积相等得

$$
\frac12(6+8+10)r=\frac12\times6\times8,\quad r=2.
$$

所以落入水池的概率为 $\dfrac{\pi\times 2^2}{24}=\dfrac{\pi}{6}$，按题意取 $\pi=3$，得 $\dfrac12$．

`````
