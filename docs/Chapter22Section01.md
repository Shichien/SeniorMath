# 正弦定理与余弦定理

`````{admonition} 定理 · 正弦定理
:class: important

在一个三角形中，各边和它所对角的正弦值的比值相等，且等于其外接圆的直径。

$$
\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C} = 2R
$$

其中 $R$ 是 $\triangle ABC$ 外接圆的半径。

- **应用场景：**  已知两角和任意一边（AAS, ASA）；已知两边和其中一边的对角（SSA）。

- **变形：**  $a = 2R \sin A$, $b = 2R \sin B$, $c = 2R \sin C$。边长比等于正弦比：$a:b:c = \sin A : \sin B : \sin C$。

`````

`````{admonition} 例题 1
:class: note

在 $\triangle ABC$ 中，已知 $A=45^\circ$, $B=60^\circ$, $a=6$，求边 $b$ 的长度。

`````

`````{admonition} 解答
:class: tip dropdown

根据正弦定理 $\frac{a}{\sin A} = \frac{b}{\sin B}$，我们有：

$$
\frac{6}{\sin 45^\circ} = \frac{b}{\sin 60^\circ}
$$

`````

`````{admonition} 定理 · 大边对大角
:class: important

当$\angle A$和$\angle B$都是锐角

![正弦定理与余弦定理 · 图 445](images/fig-445.svg)

$$
\frac{a}{\sin A} = \frac{b}{\sin B}
$$

在 $[0, \frac{\pi}{2}]$ 上 $\sin x$ 单增，$\therefore a < b$

当$\angle A$是锐角，$\angle B$是直角

![正弦定理与余弦定理 · 图 446](images/fig-446.svg)

直角边小于斜边，所以$a < b$

当$\angle A$是锐角，$\angle B$是钝角

![正弦定理与余弦定理 · 图 447](images/fig-447.svg)

过B点作BC的垂线BD，则：

$|BC| < |DC| < |AC|$，即得 $a < b$

`````

`````{admonition} 例题 2
:class: note

在 $\triangle ABC$ 中，若 $a=2\sqrt{3}$, $b=2\sqrt{2}$, $B=45^\circ$，求角 $A$ 的大小。

`````

`````{admonition} 解答
:class: tip dropdown

根据正弦定理 $\frac{a}{\sin A} = \frac{b}{\sin B}$，我们有：

$$
\frac{2\sqrt{3}}{\sin A} = \frac{2\sqrt{2}}{\sin 45^\circ}
$$

所以 $\sin A = \frac{\sqrt{3}}{2}$。
因为 $a=2\sqrt{3} \approx 3.46$ 且 $b=2\sqrt{2} \approx 2.82$，所以 $a > b$。

根据大边对大角的原则，应有 $A > B$。
所以 $A$ 可能为 $60^\circ$ 或 $120^\circ$。两种情况都满足 $A > 45^\circ$。

`````

`````{admonition} 例题 3
:class: note

在 $\triangle ABC$ 中，已知 $B=30^\circ$，$b=\sqrt{2}$，$c=2$，解这个三角形的三边和三角.

`````

(cosine-law)=
`````{admonition} 定理 · 余弦定理
:class: important

三角形任何一边的平方，等于其他两边平方的和减去这两边与它们夹角的余弦的积的两倍。

$$
\begin{cases} a^2 = b^2 + c^2 - 2bc \cos A \\ b^2 = a^2 + c^2 - 2ac \cos B \\ c^2 = a^2 + b^2 - 2ab \cos C \end{cases}
$$

- **应用场景：**  已知三边（SSS）；已知两边及其夹角（SAS）。

- **推论（用于求角）：**

$$
\cos A = \frac{b^2 + c^2 - a^2}{2bc}, \quad 2bc \cos A = b^2 + c^2 - a^2
$$

`````

`````{admonition} 例题 4
:class: note

在 $\triangle ABC$ 中，$a=7, b=5, C=60^\circ$，求边 $c$ 的长度和 $\triangle ABC$ 的面积 $S$。

`````

`````{admonition} 解答
:class: tip dropdown

根据余弦定理：

$$
c^2 = 7^2 + 5^2 - 2 \times 7 \times 5 \times \cos 60^\circ = 39
$$

所以 $c = \sqrt{39}$。
三角形面积公式 $S = \frac{1}{2}ab \sin C$：

$$
S = \frac{1}{2} \times 7 \times 5 \times \sin 60^\circ = \frac{1}{2} \times 35 \times \frac{\sqrt{3}}{2} = \frac{35\sqrt{3}}{4}
$$

`````

`````{admonition} 定理 · 三角形面积公式
:class: important

三角形的面积 $S$ 中，$a, b$ 是两边，$C$ 是它们夹角。

$$
S = \frac{1}{2}ab \sin C, \quad S = \frac{1}{2}bc \sin A, \quad S = \frac{1}{2}ac \sin B.
$$

`````

## 余弦定理判断三角形的形状

### 利用最大角判断三角形形状

`````{admonition} 例题 5
:class: note

在 $\triangle ABC$ 中，$a=5, b=7, c=8$，判断 $\triangle ABC$ 的形状。

`````

`````{admonition} 解答
:class: tip dropdown

由于 $c$ 是最长边，我们计算最大角 $C$ 的余弦值来判断三角形的形状。
根据余弦定理的推论：

$$
\cos C = \frac{a^2 + b^2 - c^2}{2ab} = \frac{5^2 + 7^2 - 8^2}{2 \times 5 \times 7} = \frac{25 + 49 - 64}{70} = \frac{10}{70} = \frac{1}{7}
$$

因为 $\cos C > 0$，所以角 $C$ 是一个锐角。
由于最大角 $C$ 是锐角，所以 $\triangle ABC$ 是一个锐角三角形。

`````

### 三角形边长关系与形状判定

`````{admonition} 定理 · 三角形边长关系
:class: important

在 $\triangle ABC$ 中，三边长 $a, b, c$ 满足以下关系：

- 若 $a^2+b^2>c^2$，则 $\triangle ABC$ 为锐角三角形

- 若 $a^2+b^2=c^2$，则 $\triangle ABC$ 为直角三角形

- 若 $a^2+b^2<c^2$，则 $\triangle ABC$ 为钝角三角形

上述关系适用于任意一组对应的边和角，即若 $c$ 为最长边（对应角 $C$），则该关系可用于判断角 $C$ 的类型。

本质是利用了余弦定理来判断三角形的形状。

`````

`````{admonition} 证明
:class: tip dropdown

根据余弦定理：$c^2 = a^2 + b^2 - 2ab\cos C$。整理可得：

$$
a^2 + b^2 - c^2 = 2ab\cos C
$$

由于 $a, b$ 为正值（三角形边长），因此：

- 当 $a^2+b^2>c^2$ 时，$\cos C > 0$，所以 $C < 90^\circ$，为锐角三角形

- 当 $a^2+b^2=c^2$ 时，$\cos C = 0$，所以 $C = 90^\circ$，为直角三角形

- 当 $a^2+b^2<c^2$ 时，$\cos C < 0$，所以 $C > 90^\circ$，为钝角三角形

`````

`````{admonition} 例题 6
:class: note

在 $\triangle ABC$ 中，若 $a=3, b=4, c=6$，则：

$$
a^2+b^2 = 3^2+4^2 = 9+16 = 25, \quad c^2 = 6^2 = 36
$$

由于 $a^2+b^2 < c^2$，所以 $\triangle ABC$ 是钝角三角形。

`````

`````{admonition} 提示
:class: tip

请使用最长边来判断。

`````
