# 求椭圆的离心率

## 根据等式求椭圆的离心率

`````{admonition} 定理
:class: important

除了最基础的定义，还要知道以下形式：

$$
e = \sqrt{\frac{c^2}{a^2}} = \sqrt{1 - \frac{b^2}{a^2}}
$$

这个式子在警示我们，一旦知道椭圆中 $a$、$b$、$c$ 其中两个满足的等式关系，就能求出离心率，换言之，只要化简出：

$$
x_1a^{n_1} + x_2b^{n_2} + x_3b^{n_3} = 0
$$

其中，$x_1$、$x_2$、$x_3$ 这些都是常数，是可以取 $0$ 的。这个式子不需要记，只是向你展现这三个变量可以写成一个等式，那么就能求离心率。建立起了 $a$、$b$、$c$ 之间的关系，就能求出离心率的值。特别地，在等式关系里，我们可以根据定义 $e = \frac{c}{a}$，直接令 $a=1$，解出 $c$ 的值，就刚好是离心率。

`````

`````{admonition} 例题 30
:class: note

从椭圆 $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$（$a > b > 0$），上一点 $P$ 向 $x$ 轴作垂线，垂足恰为左焦点$F_1$，$A$是椭圆与$x$轴正半轴的交点，$B$是椭圆与$y$轴正半轴的交点，且 $AB$ // $OP$ （$O$ 是坐标原点），则椭圆的离心率为 $\underline{\qquad\qquad}$.

`````

`````{admonition} 提示
:class: tip

这一道题如果把通径背下来，找到 $P$ 点的坐标的时间就能大大减少。

`````

`````{admonition} 例题 31
:class: note

设椭圆 $\frac{x^2}{a^2}+\frac{y^2}{b^2}=1(a>b>0)$ 的焦距为 $2 c$ ，且 $2 b^2=3 a c$ ，则该椭圆的离心率 $e=$ $\underline{\qquad\qquad}$.

`````

## 已知角度求离心率

`````{admonition} 定理
:class: important

注意到离心率中 $e = \frac{c}{a}$，我们变换成 $e = \frac{2c}{2a}$，这就能把式子成和定义相关的形式：$e = \frac{|F_1F_2|}{|PF_1 PF_2|}$，使用正弦定理转换：

在三角形中，$\angle PF_1F_2 = \alpha, \angle PF_2F_1 = \beta$，则椭圆的离心率为：

$$
e = \frac{\sin(\alpha + \beta)}{\sin \alpha + \sin \beta}
$$

`````

`````{admonition} 例题 32
:class: note

已知$F_1$、$F_2$是椭圆C的两个焦点，$P$是C上的一点，若$P F_1 \perp P F_2$，且$\angle P F_2 F_1 = 60^\circ$，则$C$的离心率为

**A.** $1- \dfrac{\sqrt{3}}{2}$

**B.** $2 - \sqrt{3}$

**C.** $\dfrac{\sqrt{3} - 1}{2}$

**D.** $\sqrt{3} - 1$

`````

## 找几何关系求离心率

`````{admonition} 提示
:class: tip

本质是找到 $a$、$b$、$c$ 的关系。

一般采用余弦定理、勾股定理、相似三角形等几何关系构建等式。

`````

`````{admonition} 例题 33
:class: note

已知椭圆 $C: \frac{x^{2}}{a^{2}}+\frac{y^{2}}{b^{2}}=1\;(a>b>0)$ 的上顶点为 $A$ ，左、右焦点分别为 $F_{1}, F_{2}$ ，连接 $A F_{2}$并延长交椭圆 $C$ 于另一点 $B$ ，若 $|F_{1} B|:|A B|=4:5$ ，则椭圆 $C$ 的离心率为

**A.** $\frac{\sqrt{3}}{3}$

**B.** $\frac{\sqrt{5}}{5}$

**C.** $\frac{\sqrt{7}}{7}$

**D.** $\frac{1}{3}$

`````

`````{admonition} 例题 34
:class: note

已知 $F$ 为椭圆 $C: \frac{x^{2}}{a^{2}}+\frac{y^{2}}{b^{2}}=1\;(a>b>0)$ 的右焦点，$O$ 为原点， $A$ 为 $C$ 上一点， $|OA|=|OF|$ ，若 $|AF|=\frac{2a}{3}$ ，则 $C$ 的离心率为 $\underline{\qquad\qquad}$.

`````

`````{admonition} 例题 35
:class: note

已知椭圆 $E: \frac{x^2}{a^2}+\frac{y^2}{b^2}=1(a>b>0)$ 的左、右焦点分别为 $F_1$、$F_2$ ，点 $P$ 为椭圆 $E$ 上位于第一象限内的一点，若 $\left|P F_1\right|=3\left|P F_2\right|,|O P|=\left|O F_2\right|$ （ $O$ 为坐标原点），则椭圆 $E$ 的离心率为 $\bigl(\qquad\bigr)$

**A.** $\frac{\sqrt{5}}{4}$

**B.** $\frac{\sqrt{6}}{4}$

**C.** $\frac{\sqrt{2}}{2}$

**D.** $\frac{\sqrt{10}}{4}$

`````

`````{admonition} 例题 36
:class: note

已知椭圆 $C$ 的左右焦点分别为 $F_1 、 F_2$ ，过点 $F_2$ 的直线与椭圆 $C$ 交于点 $A, ~ B$ ，若 $\left|A F_1\right|=|A B|=5,\left|F_1 B\right|=6$ ，则椭圆 $C$ 的离心率为 $\underline{\qquad\qquad}$ ．

`````

## 代入点获得离心率

`````{admonition} 定理
:class: important

知道一点的坐标，可以代入椭圆方程中，可以获得一个关系。

如下题，请尝试代入点 $M$ 的坐标，得到一个关于 $a$、$b$、$c$ 的关系式。

`````

`````{admonition} 习题 1
:class: note

已知 $O$ 为坐标原点，椭圆 $C: \frac{x^2}{a^2}+\frac{y^2}{b^2}=1(a>b>0)$ 的右顶点为 $A$ ，以 $O A$ 为直径的圆与椭圆 $C$ 的三个公共点分别为 $A, ~ M, ~ N$ ，若以 $O$ ，$M$ ，$A$，$N$ 为顶点的四边形是正方形，则椭圆 $C$ 的离心率为（
）

**A.** $\frac{2}{3}$

**B.** $\frac{\sqrt{6}}{3}$

**C.** $\frac{\sqrt{3}}{3}$

**D.** $\frac{-1+\sqrt{5}}{2}$

`````
