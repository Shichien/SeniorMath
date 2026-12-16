# 中线和角平分线模型

`````{admonition} 定理 · 中线模型
:class: important

处理中线问题时，通常对中线分割出的两个小三角形分别使用余弦定理，利用互补角（如 $\angle ADB + \angle ADC = 180^\circ$）的余弦值互为相反数来建立联系。当然，还有一个重要的结论：

`````

`````{admonition} 定理 · 阿波罗尼奥斯定理
:class: important

和中线长有关。$b^2+c^2 = 2(m_a^2 + \left(\frac{a}{2}\right)^2)$，其中 $m_a$ 是边 $a$ 上的中线。

`````

`````{admonition} 例题 26
:class: note

在 $\triangle ABC$ 中，$AB=4$, $AC=6$, $BC$ 边上的中线 $AD= \sqrt{10}$，求 $BC$ 的长度。

`````

![中线和角平分线模型 · 图 450](images/fig-450.png)

`````{admonition} 解答
:class: tip dropdown

设 $D$ 是 $BC$ 的中点，$\angle ADB = \theta$，则 $\angle ADC = 180^\circ - \theta$。根据 $BD = DC$，分别对两个子三角形列余弦定理即可求解。下面给出用阿波罗尼奥斯定理的证明过程：

`````

`````{admonition} 证明
:class: tip dropdown

在 $\triangle ABD$ 中，由余弦定理：

$$
AB^2 = AD^2 + BD^2 - 2 AD \cdot BD \cos\theta
$$

在 $\triangle ACD$ 中，由余弦定理：

$$
AC^2 = AD^2 + CD^2 - 2 AD \cdot CD \cos(180^\circ - \theta)
$$

因为 $D$ 是中点，所以 $BD=CD$。又因为 $\cos(180^\circ - \theta) = -\cos\theta$，所以第二个式子变为：

$$
AC^2 = AD^2 + BD^2 + 2 AD \cdot BD \cos\theta
$$

将两个式子相加，消去含 $\cos\theta$ 的项：

$$
AB^2 + AC^2 = 2(AD^2 + BD^2)
$$

代入已知数据：

$$
4^2 + 6^2 = 2(\left(\sqrt{10}\right)^2 + BD^2)
$$

`````

`````{admonition} 定理 · 角平分线模型
:class: important

处理角平分线问题时，最常用的方法是面积法，即大三角形的面积等于角平分线分割出的两个小三角形面积之和。

`````

`````{admonition} 例题 27
:class: note

在 $\triangle ABC$ 中，$AB=3$, $AC=2$, $\angle BAC = 120^\circ$。若 $AD$ 是 $\angle BAC$ 的角平分线，求线段 $AD$ 的长度。

`````

`````{admonition} 解答
:class: tip dropdown

设 $AD$ 的长度为 $x$。
利用面积法：$S_{\triangle ABC} = S_{\triangle ABD} + S_{\triangle ACD}$。
根据面积公式 $S = \frac{1}{2}ab \sin C$：

$$
S_{\triangle ABC} = \frac{1}{2} AB \cdot AC \sin 120^\circ = \frac{1}{2} AB \cdot AD \sin 60^\circ + \frac{1}{2} AC \cdot AD \sin 60^\circ.
$$

所以，我们有方程：

$$
\frac{3\sqrt{3}}{2} = \frac{3\sqrt{3}}{4}x + \frac{\sqrt{3}}{2}x
$$

解得线段 $AD$ 的长度为 $\frac{6}{5}$。

`````

`````{admonition} 习题 2
:class: note

$\triangle A B C$ 的内角 $A, B, C$ 的对边分别为 $a, b, c$ ，其面积为 $\frac{\sqrt{3}}{4}\left(c^2-a^2-b^2\right)$ ．

1. （1）求角 $C$ ；

1. （2）若 $C$ 的角平分线交 $A B$ 于点 $D$ ，且 $C D=\sqrt{3}, B D=3 A D$ ，求 $c$ 的值．

`````

`````{admonition} 习题 3
:class: note

在 $\triangle A B C$ 中，内角 $A, B, C$ 所对的边分别为 $a, ~ b, ~ c$ ，其外接圆的半径为 $\sqrt{3}$ ，且 $\sin ^2 A+\sin ^2 C=\sin ^2 B-\sin A \sin C$.

- （1）求 $B$；

- （2）若 $B$ 的角平分线交 $A C$ 于点 $D, ~ B D=\frac{\sqrt{3}}{2}$ ，点 $E$ 在线段 $A C$ 上，$E C=2 E A$ ，求 $\triangle B D E$ 的面积．

`````

`````{admonition} 习题 4
:class: note

在 $\triangle A B C$ 中，$a, b, c$ 分别是角 $A, B, C$ 的对边，$b=2 \sqrt{3},(a+c)^2-b^2=a c$ ．

1. 求角 $B$ 的大小；

1. 若 $A D$ 是 $\angle B A C$ 的内角平分线，当 $\triangle A B C$ 面积最大时，求 $A D$ 的长．

`````

## 张角定理

`````{admonition} 定理 · 张角定理
:class: important

在 $\triangle \mathrm{ABC}$ 中， D 是 BC 上的一点，连结 AD ，则有：

$$
\frac{\sin \angle B A C}{A D}=\frac{\sin \angle B A D}{A C}+\frac{\sin \angle C A D}{A B}
$$

![中线和角平分线模型 · 图 451](images/fig-451.png)

`````

## 中线衍生出的向量模型

`````{admonition} 定理 · 中线向量
:class: important

在三角形 $\triangle ABC$ 中：

- 设 $D$ 是 $BC$ 边的中点，则 $\overrightarrow{AD} = \frac{1}{2}(\overrightarrow{AB}+\overrightarrow{AC})$

这一结论可以用于求解中线长度及其与其他量之间的关系。

![中线和角平分线模型 · 图 452](images/fig-452.png)

`````

`````{admonition} 例题 28
:class: note

已知 $B = \frac{\pi}{3}$，设 $D$ 为 $A C$ 的中点，$b=2$ ；求 $B D$ 的最大值．

`````

## 回顾：交叉相乘成比例

`````{admonition} 定理 · 三点共线定理
:class: important

设 $A, B, C$ 是平面上三点，对于直线 $BC$ 上任意一点 $D$，若存在实数 $\lambda, \mu$ 满足 $\lambda + \mu = 1$，使得 $\overrightarrow{AD} = \lambda\overrightarrow{AB} + \mu\overrightarrow{AC}$，则 $B, C, D$ 三点共线。

反之，若点 $D$ 在直线 $BC$ 上，则一定存在实数 $\lambda, \mu$ 满足 $\lambda + \mu = 1$，使得 $\overrightarrow{AD} = \lambda\overrightarrow{AB} + \mu\overrightarrow{AC}$。

特别地，当 $D$ 是 $BC$ 的中点时，有 $\overrightarrow{AD} = \frac{1}{2}\overrightarrow{AB} + \frac{1}{2}\overrightarrow{AC}$。

这个定理提供了用向量表示共线点的一种方式，在三角形中点问题、线性组合问题中非常有用。

![中线和角平分线模型 · 图 453](images/fig-453.png)

`````

`````{admonition} 例题 29
:class: note

已知 $a, ~ b, ~ c$ 分别为 $\triangle A B C$ 三个内角 $A, ~ B, ~ C$ 的对边，$(\sin B-\sin C)^2=\sin ^2(B+C)-\sin B \sin C$ ，且 $\triangle A B C$ 的面积为 $2 \sqrt{3}$ ．

1. 求 $A$ ；

1. 若点 $D$ 在边 $BC$ 上，且 $\overrightarrow{BD}=2 \overrightarrow{DC}$ ，求 $A D$ 的最小值．

`````

`````{admonition} 例题 30
:class: note

已知 $\triangle A B C$ 中，三个内角分别为 $A, B, C, \cos A+2 \sin \left(\frac{3 \pi}{4}+A\right) \cos \left(\frac{3 \pi}{4}+A\right)=1$ ，且 $A \neq \frac{\pi}{2}$ ．

1. 若 $B C=1$ ，求 $\triangle A B C$ 的外接圆面积；

1. 若 $\overrightarrow{B D}=4 \overrightarrow{C D}, \angle D A B=90^{\circ}, \triangle A B D$ 的面积为 $2 \sqrt{3}$ ，求 $\triangle A B C$ 的周长．

`````
