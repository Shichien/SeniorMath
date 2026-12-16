# 二级结论

## 阿基米德三角形

`````{admonition} 定义
:class: important

如图，$\triangle A H B$ 称为阿基米德三角形。

设：$A\left(x_1, y_1\right) 、 B\left(x_2, y_2\right), A B$ 中点 $G\left(x_0, y_0\right)$ ，直线 $A B: x=t y+\frac{p}{2}$ ．则：

`````

![二级结论 · 图 256](images/fig-256.png)

`````{admonition} 定理
:class: important

（1）第一焦半径公式：$|A F|=|A N|=x_1+\frac{p}{2}$ ，即：$|A F|=x_1+\frac{p}{2}$ ，同理有：$|B F|=x_2+\frac{p}{2}$.

$$
|A B|=|A F|+|B F|=x_1+x_2+p=2\left(x_0+\frac{p}{2}\right)
$$

（2）第二焦半径公式：设直线 $A B$ 的倾斜角为 $\alpha$ ，则有：$|A F|=\frac{p}{1-\cos \alpha}$、$|B F|=\frac{p}{1+\cos \alpha}$（长减短加）

$$
|A B|=|A F|+|B F|=\frac{2 p}{1-\cos ^2 \alpha}=\frac{2 p}{\sin ^2 \alpha}
$$

另外，这两条焦半径的长度还可以得到倒数关系：

$$
\frac{1}{|F A|}+\frac{1}{|F B|}=\frac{1-\cos \alpha}{p}+\frac{1+\cos \alpha}{p}=\frac{2}{p}
$$

（3）抛物线的坐标平均性：$\left\{\begin{array}{l}x=t y+\frac{p}{2} \\ y^2=2 p x\end{array} \Longrightarrow y^2-2 p t y-p^2=0 \Longrightarrow\left\{\begin{array}{l}y_1 y_2=-p^2 \\ x_1 x_2=\frac{p^2}{4}\end{array}\right.\right.$

（4）$\because G$ 到准线距离 $d=x_0+\frac{p}{2}=\frac{1}{2}|A B|$ ，可知：以 $A B$ 为直径的圆与准线 $l$ 相切

（5）$\angle H A G=\angle A H G \Longrightarrow\left\{\begin{array}{l}\triangle A N H \cong \triangle A H F \Longrightarrow F H \perp A B \\ G H / / A N / / S B / / x \text{ 轴 }\end{array}\right.$

（6）$H A$、$H B$ 为抛物线的两条切线

`````

`````{admonition} 例题 11
:class: note

点 $F$ 为抛物线 $C: y^2=4 x$ 的焦点，过 $F$ 的直线 $l$ 与 $C$ 交于 $A, B$ 两点，则 $|A F|+2|B F|$ 的最小值为（
）

**A.** $2 \sqrt{2}$

**B.** $4$

**C.** $3+2 \sqrt{2}$

**D.** $6$

`````

## 焦点定值

根据 $y_1 y_2 = - p^2$ 和 $x_1 x_2 = \frac{p^2}{4}$，可以得到一些特殊关系。

`````{admonition} 定理 · 斜率和点乘定值
:class: important

1. $k_{OA} \times k_{OB} = -4$

1. $\overrightarrow{OA} \cdot \overrightarrow{OB} = -\frac34p^2$

`````

`````{admonition} 证明
:class: tip dropdown

$$
\overrightarrow{OA} \cdot \overrightarrow{OB} = x_1 x_2 + y_1 y_2 = -\frac34p^2
$$

`````

`````{admonition} 证明
:class: tip dropdown

$$
k_{OA} \times k_{OB} = \frac{y_1}{x_1} \times \frac{y_2}{x_2} = \frac{y_1 y_2}{x_1 x_2} = \frac{-p^2}{\frac{p^2}{4}} = -4
$$

`````
