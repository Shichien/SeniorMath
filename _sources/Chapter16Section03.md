# 基本不等式

`````{admonition} 定理 · 基本不等式
:class: important

$a>0,b>0$那么有：

$$
\frac{a+b}{2}\geq\sqrt{ab}
$$

当且仅当$a=b$时不等式取等号。

`````

`````{admonition} 证明
:class: tip dropdown

方法一：

$$
\begin{aligned} \left(\sqrt{a}-\sqrt{b}\right)^2\geq0 \iff a+b-2\sqrt{ab}\geq0 \iff \frac{a+b}{2}\geq\sqrt{ab} \end{aligned}
$$

当且仅当$\sqrt{a}=\sqrt{b}$也即$a=b$时取等号。

`````

`````{admonition} 证明
:class: tip dropdown

方法二：

![基本不等式 · 图 422](images/fig-422.svg)

如图所示，在$\triangle ABC$的外接圆$\odot O$中，作$CH\perp AB$。如果设$BH=b,AH=a$，那么显然有外接圆半径

$$
OC=\frac{a+b}{2}
$$

并且由相似三角形$\triangle BCH \sim \triangle CAH$可得：

$$
\frac{BH}{CH}=\frac{CH}{AH}
$$

于是

$$
CH=\sqrt{BH\times AH}=\sqrt{ab}
$$

在$\triangle OCH$内，斜边大于直角边：$OC>CH$，也即基本不等式：

$$
\frac{a+b}{2}\geq \sqrt{ab}
$$

当且仅当$H$和$O$重合的时候$a=b$，有

$$
\frac{a+b}{2}=\sqrt{ab}
$$

`````

## 对勾函数

这里我们特别介绍一个函数：

$$
y=x+\frac{1}{x}
$$

它的图像为：

![基本不等式 · 图 423](images/fig-423.svg)

*$y=x+1/x$*

酷似两个对勾，因此俗称双钩函数。

根据基本不等式，在第一象限

$$
y=x+\frac{1}{x}\geq 2
$$

当且仅当$x=1$的时候取等号。

`````{admonition} 定义 · 渐近线
:class: important

并且$y=x+\frac{1}{x}$中，$1/x$随着$x$的增大快速减小，最终由$x$主导整个函数的取值，所以不难想象该函数图像会越来越向$y=x$靠近，这种行为我们称为渐进，$y=x$称为$y=x+\frac{1}{x}$的 **渐近线** 。

`````
