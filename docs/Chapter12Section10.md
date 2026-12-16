# *圆内接四边形与托勒密定理

`````{admonition} 定理
:class: important

若一个四边形四个顶点都在同一个圆上，则四边形叫做圆内接四边形，圆叫做四边形的外接圆。

圆内接四边形的对角互补。

圆内接四边形的一个外角等于它的内对角。

`````

`````{admonition} 定理
:class: important

托勒密定理

圆内接四边形$ABCD$，两条对角线的乘积等于两组对边乘积之和，即$AB\cdot CD+AD\cdot BC=AC\cdot BD$.

证明：作$\angle BAE=\angle CAD$交$BD$于$E$，易证$\triangle ABE\sim \triangle ACD,\triangle ABC \sim \triangle AED$.

$$
\triangle ABE \sim \triangle ACD \Rightarrow \frac{AB}{AC}=\frac{BE}{CD}=\frac{AE}{AD} \Rightarrow AB\cdot CD=AC\cdot BE
$$

$$
\triangle ABC \sim \triangle AED \Rightarrow \frac{AB}{AE}=\frac{BC}{ED}=\frac{AC}{AD} \Rightarrow AD\cdot BC=AC\cdot ED
$$

$$
AB\cdot CD+AD\cdot BC=AC(BE+ED)=AC\cdot BD
$$

`````

`````{admonition} 习题 4
:class: note

不使用托勒密定理，证明如下结论：

(1)如左图，$\triangle ABC$为等边三角形，求证：$BD=AD+CD$.

(2)如右图，$\triangle ABC$为等腰直角三角形，求证：$\sqrt{2}AD=BD+CD$.

`````
