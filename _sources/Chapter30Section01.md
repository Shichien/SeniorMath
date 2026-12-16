# 双曲线

## 双曲线的定义与标准方程

`````{admonition} 定义
:class: important

平面上两点 $F_1, F_2$ 的距离之差为常数的点的轨迹称为双曲线。

`````

`````{admonition} 定理
:class: important

双曲线的标准方程为 $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1 (a>0, b>0)$ 或 $\frac{y^2}{a^2} - \frac{x^2}{b^2} = 1 (a>0, b>0)$。

`````

`````{admonition} 例题 1
:class: note

已知曲线 $C: m x^2+n y^2=1$ ，下列结论正确的是 $\bigl(\qquad\bigr)$

- 若 $m>n>0$ ，则 $C$ 是椭圆，其焦点在 $y$ 轴上

- 若 $m>0>n$ ，则 $C$ 是双曲线，其焦点在 $x$ 轴上

- 若 $m=n$ ，则 $C$ 是圆

- 若 $m=0, n \neq 0$ ，则 $C$ 是两条直线

`````

## 含有参数的双曲线判断

`````{admonition} 例题 2
:class: note

＂ $1<k<5$＂是方程＂$\frac{x^2}{k-1}+\frac{y^2}{5-k}=1$ 表示椭圆＂的 $\bigl(\qquad\bigr)$

**A.** 充分不必要条件

**B.** 必要不充分条件

**C.** 充要条件

**D.** 既不充分又不必要条件

`````

`````{admonition} 例题 3
:class: note

当 $m<2$ 时，方程 $\frac{x^2}{5-m}+\frac{y^2}{2-m}=1$ 表示的曲线是$\bigl(\qquad\bigr)$

**A.** 焦点在 $x$ 轴的椭圆

**B.** 焦点在 $y$ 轴的椭圆

**C.** 双曲线

**D.** 圆

`````

`````{admonition} 例题 4
:class: note

曲线 $C: \frac{x^2}{m^2-1}-\frac{y^2}{m}=1$ 是焦点在 $x$ 轴上的双曲线，则 $m$ 的取值范围为 $\underline{\qquad\qquad}$。

`````

`````{admonition} 例题 5
:class: note

已知方程 $\frac{m x^2}{2-m}+\frac{y^2}{m-3}=1$ 所表示的曲线为双曲线，则 $m$ 的取值范围为 $\underline{\qquad\qquad}$。

`````

`````{admonition} 例题 6
:class: note

若双曲线 $\frac{x^2}{3-k}+\frac{y^2}{k-1}=1$ 的焦点在 $y$ 轴上，则实数 $k$ 的取值范围为 $\underline{\qquad\qquad}$。

`````

`````{admonition} 例题 7
:class: note

若方程 $m y^2+(2+m) x^2=1$ 表示焦点在 $x$ 轴上的双曲线，则实数 $m$ 的取值范围为 $\underline{\qquad\qquad}$。

`````

`````{admonition} 定理
:class: important

| **名称** | **焦点在 $x$ 轴上** | **焦点在 $y$ 轴上** |
| --- | --- | --- |
| 第一定义 | 平面内一动点 $P$ 与两定点 $F_1, F_2$ 距离之差为常数 (大于 $\vert F_1F_2\vert$) 的轨迹 |  |
| 第二定义 | 平面内一动点到定点与到准线的距离比是常数的点的轨迹 $e = \frac{MF}{d_1}$ |  |
| 焦点 | 焦点在 $x$ 轴上 |  |
| 标准方程 | $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1 (a>0, b>0)$ | $\frac{y^2}{a^2} - \frac{x^2}{b^2} = 1 (a>0, b>0)$ |
| 范围 | $x \le -a \text{ 或 } x \ge a, y \in \mathbb{R}$ | $y \le -a \text{ 或 } y \ge a, x \in \mathbb{R}$ |
| 顶点 | $A_1(-a,0), A_2(a,0)$ | $A_1(0,-a), A_2(0,a)$ |
| 轴长 | 虚轴长 $=2b$, 实轴长 $=2a$, 焦距 $=\vert F_1F_2\vert =2c$, $c^2=a^2+b^2$ |  |
| 焦点 | $F_1(-c,0), F_2(c,0)$ | $F_1(0,-c), F_2(0,c)$ |
| 焦半径 | $\vert PF\vert  = \vert a + ex_0\vert$ |  |
| 离心率 | $e = \frac{c}{a} = \sqrt{1 + \frac{b^2}{a^2}} (e>1)$ |  |
| 准线方程 | $x = \pm \frac{a^2}{c}$ | $y = \pm \frac{a^2}{c}$ |
| 渐近线 | $y = \pm \frac{b}{a}x$ | $y = \pm \frac{a}{b}x$ |
| 切线方程 | $\frac{x_0x}{a^2} - \frac{y_0y}{b^2} = 1$ | $\frac{y_0y}{a^2} - \frac{x_0x}{b^2} = 1$ |
| 通径 | 过双曲线焦点且垂直于对称轴的弦长 $\vert AB\vert  = \frac{2b^2}{a}$ (最短焦弦) |  |
| 焦点三角形 | (1) 由定义可知: $\vert \vert PF_1\vert  - \vert PF_2\vert \vert  = 2a$ |  |
|  | (2) 焦点直角三角形的个数为八个, 顶角为直角与直角为直角各四个; |  |
|  | (3) 焦点三角形面积: $S_{\triangle PFF_1} = b^2 + \tan \frac{\theta}{2} = e \cdot \vert y\vert$ |  |
|  | (4) 离心率: $e = \frac{\vert F_1F_2\vert }{\vert \vert PF_1\vert  - \vert PF_2\vert \vert } = \frac{\sin \theta}{\sin \alpha - \sin \beta}$ |  |

`````

## 双曲线的第二定义

`````{admonition} 定义 · 双曲线的第二定义
:class: important

原稿待补充。

`````

`````{admonition} 定理 · 双曲线的焦半径公式
:class: important

假设双曲线的方程是：

$$
\frac{x^2}{a^2}-\frac{y^2}{b^2}=1(a>0, b>0)
$$

$F_1(-c, 0)$、$F_2(c, 0)$ 分别为其左右焦点，$x=-\frac{a^2}{c}$、$x=\frac{a^2}{c}$ 分别为其左右准线， $P\left(x_0, y_0\right)$ 为双曲线上的一点，根据双曲线第二定义，若 P 为左支上的点：

$$
\begin{gathered} \left|P F_1\right|=e\left(-\frac{a^2}{c}-x_0\right)=-a-e x_0 \\ \left|P F_2\right|=e\left(\frac{a^2}{c}-x_0\right)=a-e x_0 \end{gathered}
$$

若 P 为右支上的点：

$$
\begin{aligned} & \left|P F_1\right|=e\left(x_0+\frac{a^2}{c}\right)=a+e x_0 \\ & \left|P F_2\right|=e\left(x_0-\frac{a^2}{c}\right)=e x_0-a \end{aligned}
$$

`````
