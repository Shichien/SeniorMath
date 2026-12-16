# 绝对值

`````{admonition} 定义
:class: important

绝对值的代数意义：正数的绝对值是它本身，负数的绝对值是它的相反数， 0 的绝对值是 0 ，即：

$$
|a|= \begin{cases}a, & a>0 \\ 0, & a=0 \\ -a, & a<0\end{cases}
$$

绝对值的几何意义：一个数的绝对值，是数轴上表示它的点到原点的距离．

`````

`````{admonition} 定理 · 绝对值的性质
:class: important

- （1）$|a| \geqslant 0, \quad|a| \geqslant a, \quad|a| \geqslant-a$ ．

- （2）$|a|=|b| \Leftrightarrow a=b$ 或 $a=-b$ ．
（ $\Leftrightarrow$ 表示左边可以推出右边，右边也可以推出左边）

- （3）$|a|^2=\left|a^2\right|=a^2,|a \cdot b|=|a| \cdot|b|,\left|\frac{a}{b}\right|=\frac{|a|}{|b|}(b \neq 0)$ ．

`````

`````{admonition} 注意
:class: warning

$|a|>|b| \Leftrightarrow a^2>b^2$ ．要注意很多错误的认识，如 $a>b \Leftrightarrow a^2>b^2$.

`````

## 数轴上的距离

`````{admonition} 定理 · 数轴上的距离
:class: important

在数轴上，如何求实数 $a, b$ 对应点 $A, B$ 之间的距离 $A B$ ？由于两个数的大小关系不明确，我们需要分类讨论：

若 $a \geqslant b$ ，则 $A B=a-b$ ；若 $a<b$ ，则 $A B=b-a$ ．所以：

$$
A B= \begin{cases}a-b, & a \geqslant b \\ b-a, & a<b\end{cases}
$$

另一方面，对于 $|a-b|$ ，我们可以分情况讨论去掉绝对值符号：

$$
|a-b|= \begin{cases}a-b, & a \geqslant b \\ b-a, & a<b \end{cases}
$$

因此，在数轴上两点间的距离可以用绝对值表示：$AB = |a-b|$。

![绝对值 · 图 410](images/fig-410.png)

`````

`````{admonition} 例题 40
:class: note

若数轴上的两点分别表示实数 $\boldsymbol{a}, \boldsymbol{b}$ ，那么这两点之间的距离表示 $|a-b|$.

1. 数轴上表示 -1 和 $x$ 的两点之间的距离是 $\underline{\qquad\qquad}$.

1. 若数轴上一点表示 $\boldsymbol{x}$ ，则当代数式 $|x+1|+|x-1|$ 取最小值时，满足条件的整数 $\boldsymbol{x}$ 的值可以是 $\underline{\qquad\qquad}$.

`````

`````{admonition} 定理 · 数轴上的中点
:class: important

$\frac{a+b}{2}$ 表示数轴上数 $a, b$ 对应的两点的中点所对应的数．

`````

`````{admonition} 例题 41
:class: note

若在 $[0,3\pi]$ 上，方程 $\sin x = m (m > 0)$ 有四个解，分别为 $x_1, x_2, x_3, x_4$，请求 $x_1x_2x_3x_4$ 的最大值。

`````

## 零点分段法

在讨论含有绝对值的式子时，我们可以根据不同的零点来讨论：

`````{admonition} 例题 42
:class: note

化简：$|2 x+1|-|x-3|$ ．

`````

`````{admonition} 解答
:class: tip dropdown

当 $x \geqslant 3$ 时，原式 $=(2 x+1)-(x-3)=x+4$；

当 $-\frac{1}{2} \leqslant x<3$ 时，原式 $=(2 x+1)+(x-3)=3 x-2$；

当 $x<-\frac{1}{2}$ 时，原式 $=-(2 x+1)+(x-3)=-x-4$ ．

最后我们需要写成分段函数的形式：

$$
|2 x+1|-|x-3|= \begin{cases} x+4, & x \geqslant 3 \\ 3 x-2, & -\frac{1}{2} \leqslant x<3 \\ -x-4, & x<-\frac{1}{2} \end{cases}
$$

`````

`````{admonition} 例题 43
:class: note

解方程：$|x-2|+|x+1|=5$

`````

## 讨论法解简单的绝对值不等式

`````{admonition} 定理 · 简单的绝对值不等式
:class: important

这里采用 $|a| < 5$ 作示例，应该变为：

$$
-5 < a < 5
$$

也就是 $a$ 的取值范围是 $(-5, 5)$.

如果里面是其他的整体，一样代换即可：

$$
|2x+4| < 6
$$

`````

`````{admonition} 例题 44
:class: note

求 $|x^2+4x-4| < 5$ 的解集.

`````

## 利用两边平方求解绝对值不等式

`````{admonition} 定理 · 两边平方解绝对值不等式
:class: important

平方保证了绝对值的非负性，绝对值之后得到的方程是一元二次方程。恰好符合绝对值不等式有两解的情况。

`````

`````{admonition} 例题 45
:class: note

求下列不等式的解集：

- (1) $x(x+1) \leq 2 x+12$;

- (2) $|2 x-1|>x+3$;

`````

## 利用绝对值的解集确定参数的值

`````{admonition} 例题 46
:class: note

已知函数 $f(x)=|x-a|-|2 x+1|, a \in \mathbf{R}$ ．

- 若 $f(x) \geq 0$ 的解集为 $\left[-3, \frac{1}{3}\right]$ ，求 $a$ 的值；

`````
