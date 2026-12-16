# 隐圆与相似

`````{admonition} 定义
:class: important

如图，在$\triangle ABC$中，$\angle ADE=\angle C$，则$D,E,C,B$四点共圆，$\triangle ADE \sim \triangle ACB.$

根据相似，有结论$AD\cdot AB=AE\cdot AC$成立(割线定理)。

特别的，若点$E$和点$C$重合，则$AC$为$\triangle BDC$外接圆的切线，有结论$AD\cdot AB=AC^2$成立(切割线定理)。

`````

![隐圆与相似 · 图 188](images/fig-188.png)

![隐圆与相似 · 图 189](images/fig-189.png)

*反A字型*

`````{admonition} 习题 34
:class: note

点$P$是$\triangle ABC$中$AB$边上一点，过点$P$作直线(不与直线$AB$重合)截$\triangle ABC$，使得到的三角形与原三角形相似，满足条件的直线最多有多少条？

`````

`````{admonition} 习题 35
:class: note

如图，$\triangle ABC$中，$AB=AC$，$\angle ADE=\angle B,\angle ADF=\angle C,EF$交$AD$于$G$.

(1)求证：$AE=AF$;

(2)若$\frac{DF}{DE}=\frac{CF}{AE}$，求证：四边形$EBDF$为平行四边形。

`````

![隐圆与相似 · 图 190](images/fig-190.png)

*练习图*

`````{admonition} 习题 36
:class: note

如图(1)，$\triangle ABC$中，$CA^2=CD\cdot CB.$

(1)求证：$\frac{AD}{AB}=\frac{AC}{BC}$;

(2)如图(2)，延长$AC$，取$AE=AB$，联结$BE$，延长$AD$交$BE$于点$F$，求证：$\frac{EF}{BF}=\frac{AD}{BD}.$

`````

![隐圆与相似 · 图 191](images/fig-191.png)

*练习图*

`````{admonition} 定义
:class: important

如图，$\angle ABD=\angle ACD$，则$A,B,C,D$四点共圆，图中有若干对相似三角形，如下：

(1)$\triangle AOB \sim \triangle DOC (\angle ABO=\angle DCO, \angle AOB=\angle DOC)$

(2)$\triangle AOD \sim \triangle BOC \left(\triangle AOB \sim \triangle DOC \Rightarrow \frac{AO}{BO}=\frac{DO}{CO}, \angle AOB=\angle DOC\right)$

(3)$\triangle PDB \sim \triangle PAC (\angle DPB=\angle APC, \angle PBD=\angle PCA)$

(4)$\triangle PAD \sim \triangle PCB \left(\triangle PDB \sim \triangle PAC \Rightarrow \frac{PA}{PC}=\frac{PD}{PB}, \angle APD=\angle CPB\right)$

根据相似，可以推出如下结论：

(1)$PA\cdot PB=PD\cdot PC$(割线定理)

(2)$OA\cdot OC=OB\cdot OD$(相交弦定理)

根据同弧所对的圆周角相等，还可以推出如下结论：

(1)$\angle ADB=\angle ACB$

(2)$\angle DAC=\angle DBC$

(3)$\angle BAC=\angle BDC$

`````

![隐圆与相似 · 图 192](images/fig-192.png)

*四点共圆图*

`````{admonition} 例题 1
:class: note

如图，正方形$ABCD$边长为$a$，$E,F$为$BC,CD$上两动点，且满足$\angle EAF=45^\circ$，连$BD$交$AE,AF$于$M,N$.

(1)写出所有与$\triangle AMN$相似的三角形

(2)求证：$S_{\triangle AMN}=\frac{1}{2}S_{\triangle AFE}$

(3)求证：$AE$平分$\angle BEF$，$AF$平分$\angle DFE$

解

(1)$\triangle AMN \sim \triangle DMA \sim \triangle BAN \sim \triangle BME \sim \triangle DFN \sim \triangle AFE$

反A字型：$\triangle AMN \sim \triangle DMA \sim \triangle BAN(\angle MAN=\angle MDA=\angle ABN,\angle AMN=\angle DMA,\angle ANM=\angle BNA)$

蝴蝶型：$\triangle AMN \sim \triangle BME \sim \triangle DFN(\angle MAN=\angle MBE=\angle FDN,\angle AMN=\angle BME,\angle ANM=\angle DNF)$

证明$\triangle AMN \sim \triangle AFE$

$$
\triangle AMN\sim\triangle BME\Rightarrow\frac{AM}{BM}=\frac{MN}{ME}\Rightarrow\frac{AM}{NM}=\frac{MB}{ME},\angle AMB=\angle NME\Rightarrow\triangle AMB\sim\triangle NME\Rightarrow\angle MEN=\angle MBA=45^\circ
$$

$$
\triangle AMN\sim\triangle DFN\Rightarrow\frac{AN}{DN}=\frac{MN}{FN}\Rightarrow\frac{AN}{MN}=\frac{ND}{NF},\angle AND=\angle MNF\Rightarrow\triangle AND\sim\triangle MNF\Rightarrow\angle NFM=\angle NDA=45^\circ
$$

$\triangle ANE,\triangle AMF$均为等腰直角三角形，$\triangle ANE \sim \triangle AMF \Rightarrow \frac{AN}{AM}=\frac{AE}{AF} \Rightarrow \frac{AN}{AE}=\frac{AM}{AF},\angle MAN=\angle FAE\Rightarrow \triangle AMN \sim \triangle AFE$

证明(2)

$$
\frac{S_{\triangle AMN}}{S_{\triangle AFE}}=\frac{AN^2}{AE^2}=\frac{1}{2}
$$

证明(3)

$$
\triangle AFE \sim \triangle AMN \sim \triangle DFN \Rightarrow \angle AFE=\angle DFN
$$

$$
\triangle AFE \sim \triangle AMN \sim \triangle BME \Rightarrow \angle AEF=\angle BEM
$$

`````

![隐圆与相似 · 图 193](images/fig-193.png)

*半角模型*

`````{admonition} 习题 37
:class: note

如图，$\triangle ABC$中，$DE,BC$的延长线交于$F$，且$EF\cdot DF=BF\cdot CF$.

(1)求证：$AD\cdot AB=AE\cdot AC$;

(2)$AB=12,AC=9,AE=8$，求$BD$的长和$\frac{S_{\triangle ADE}}{S_{\triangle ECF}}$的值。

`````

![隐圆与相似 · 图 194](images/fig-194.png)

*练习图*

`````{admonition} 习题 38
:class: note

如图，$\angle BAC=\angle BDC=\angle DAE$，求证：

(1)$\triangle ABE \sim \triangle ACD$

(2)$BC\cdot AD=DE\cdot AC$

`````

![隐圆与相似 · 图 195](images/fig-195.png)

*练习图*

`````{admonition} 习题 39
:class: note

如图，$PA=PB,\angle APB=2\angle ACB,PB=4,PD=3$，求$AD\cdot DC$的值。

`````

![隐圆与相似 · 图 196](images/fig-196.png)

*练习图*
