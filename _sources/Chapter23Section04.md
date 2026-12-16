# 极化恒等式

当出现向量点乘（如 $\overrightarrow{PA} \cdot \overrightarrow{PB}$ 时），我们最简单想到 $\overrightarrow{PA} \cdot \overrightarrow{PB} = |\overrightarrow{PA}| \cdot |\overrightarrow{PB}| \cdot \cos(\theta)$，然而，当 $P$ 点为动点时，$\overrightarrow{PA}$ 和 $\overrightarrow{PB}$ 的模长是变化的，$\theta$ 也在变化，这样就很难处理了。此时极化恒等式应运而生，它是为了消除 $\theta$ 的影响，变为仅与模长有关的式子。

## 极化恒等式的定义

`````{admonition} 定义
:class: important

我们不妨取 $AB$ 的中点 $M$，可得 $\overrightarrow{PA} = \overrightarrow{PM} + \overrightarrow{MA}$，$\overrightarrow{PB} = \overrightarrow{PM} + \overrightarrow{MB}$.

根据中点，有 $\overrightarrow{MA} = -\overrightarrow{MB}$，则可以得到以下式子：

$$
\begin{aligned} \overrightarrow{PA} \cdot \overrightarrow{PB} & =(\overrightarrow{PM} + \overrightarrow{MA}) \cdot (\overrightarrow{PM} + \overrightarrow{MB}) = (\overrightarrow{PM} - \overrightarrow{MB}) \cdot (\overrightarrow{PM} + \overrightarrow{MB}) \\ & = |PM|^2 - |MB|^2 = |PM|^2 - \frac{1}{4}|AB|^2 \end{aligned}
$$

![极化恒等式 · 图 461](images/fig-461.png)

可简记为：$\text{中线}^2 - \frac{1}{4}\text{底边}^2$

注意上面提到的内容， **极化恒等式在动点问题中运用的是最频繁的** 。

`````

## 三角形极化恒等式的运用

`````{admonition} 例题 17
:class: note

在Rt $\triangle ABC$中，角$A, B, C$所对应的边为$a, b, c, A = \frac{\pi}{6}, C = \frac{\pi}{2}, c=2, P$是$\triangle ABC$外接圆上一点，则$\overrightarrow{PC} \cdot (\overrightarrow{PA} + \overrightarrow{PB})$的最大值是 (
)

**A.** $4$

**B.** $2+\sqrt{10}$

**C.** $3$

**D.** $1+\sqrt{10}$

`````

`````{admonition} 例题 18
:class: note

在矩形$ABCD$中，$AB=2, AD=3, P$为矩形$ABCD$所在平面内的动点，且$PA=1$，则$\overrightarrow{PB} \cdot \overrightarrow{PC}$的最大值是 (
)

**A.** $9$

**B.** $10$

**C.** $11$

**D.** $12$

`````

`````{admonition} 例题 19
:class: note

如图，已知边长为4的正方形$ABCD$的中心与半径为$3\sqrt{2}$的圆$O$的圆心重合，点$P$是圆$O$上的一点，则$\overrightarrow{PA} \cdot \overrightarrow{PC} + \overrightarrow{PB} \cdot \overrightarrow{PD}$的值为 (
)

![极化恒等式 · 图 462](images/fig-462.png)

**A.** $16$

**B.** $20$

**C.** $28$

**D.** $32$

`````

## 多选取值范围问题

`````{admonition} 例题 20
:class: note

如图，$\triangle ABC$是边长为$2\sqrt{3}$的正三角形，$P$是以$C$为圆心，半径为$1$的圆上任意一点，则$\overrightarrow{PA} \cdot \overrightarrow{PB}$的取值可能是$\bigl(\qquad\bigr)$

**A.** $0$

**B.** $1$

**C.** $6$

**D.** $13$

![极化恒等式 · 图 463](images/fig-463.png)

`````

`````{admonition} 例题 21
:class: note

如图，在$\triangle ABC$中，$AB \perp AC, \angle ABC = 30^\circ, AC=1, D$是$BC$的中点，$E$是以$B$为圆心，$BD$为半径的圆上任意一点，则$\overrightarrow{AD} \cdot \overrightarrow{AE}$的值可能为$\bigl(\qquad\bigr)$

![极化恒等式 · 图 464](images/fig-464.png)

**A.** $\frac{1}{2}$

**B.** $1$

**C.** $\frac{5}{2}$

**D.** $3$

`````

`````{admonition} 例题 22
:class: note

已知正六边形$ABCDEF$的边长为4，$P$为正六边形所在平面内一点，则$\overrightarrow{PA} \cdot (\overrightarrow{PC} + \overrightarrow{PE})$的最小值为 $\underline{\qquad\qquad}$.

`````

`````{admonition} 例题 23
:class: note

如图，已知正方形$ABCD$的边长为2，若动点$P$在以$AB$为直径的半圆$E$（正方形$ABCD$内部，含边界）上，则$\overrightarrow{PC} \cdot \overrightarrow{PD}$的取值范围为 $\underline{\qquad\qquad}$.

![极化恒等式 · 图 465](images/fig-465.png)

`````

`````{admonition} 例题 24
:class: note

如图，边长为2的菱形$ABCD$的对角线相交于点$O$，点$P$在线段$BO$上运动，若$\overrightarrow{AB} \cdot \overrightarrow{AO}=1$，则$\overrightarrow{PA} \cdot \overrightarrow{PB}$的最小值为 $\underline{\qquad\qquad}$.

![极化恒等式 · 图 466](images/fig-466.png)

`````

`````{admonition} 例题 25
:class: note

已知正$\triangle ABC$的边长为2，点$P$为$\triangle ABC$所在平面内的动点，且$PC=1$，则$\overrightarrow{PA} \cdot \overrightarrow{PB}$的取值范围为 $\underline{\qquad\qquad}$.

`````

`````{admonition} 例题 26
:class: note

已知圆$O$的半径为2，$AB$为圆$O$的弦，弦长$AB=2, C$为圆$O$上任意一动点，则$\overrightarrow{AC} \cdot \overrightarrow{BC}$的取值范围是 $\underline{\qquad\qquad}$.

`````

## 大题的书写

由于这是一个二级结论，在有用到极化恒等式的大题时，不能直接写

$$
= |PM|^2 - \frac{1}{4}|AB|^2
$$

我们需要熟背证明过程，照搬到答题卡上。

1. 在四边形$ABCD$中，$\angle B=60^\circ, AB=4, BC=8,$且$\overrightarrow{AD}=\lambda \overrightarrow{BC}, \overrightarrow{AD} \cdot \overrightarrow{AB} = -4$.

![极化恒等式 · 图 467](images/fig-467.png)

1. 求实数$\lambda$的值；

1. 若$M, N$是线段$BC$上的动点，且$|\overrightarrow{MN}|=2$，求$\overrightarrow{DM} \cdot \overrightarrow{DN}$的最小值.

1. 如图，在$\triangle ABC$中，$D$是$BC$的中点，$E, F$是$AD$上的两个三等分点.

![极化恒等式 · 图 468](images/fig-468.png)

1. 若 $AD = 5, BC = 4$, 求 $\overrightarrow{AB} \cdot \overrightarrow{AC}$;

1. 若 $\overrightarrow{AB} \cdot \overrightarrow{AC} = 4, \overrightarrow{FB} \cdot \overrightarrow{FC} = -1$, 求 $\overrightarrow{EB} \cdot \overrightarrow{EC}$;

`````{admonition} 提示
:class: tip

至此，我们已经学会了使用极化恒等式。但并非所有向量点乘的形式都直接使用极化恒等式，这是一种不明智的选择，当出现夹角时，使用最基本的公式，还有一种情况，使用投影。接下来我们往下看。

`````
