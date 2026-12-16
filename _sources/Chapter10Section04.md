# *直线斜率与倾斜角正切值

`````{admonition} 定理
:class: important

直线$y=kx+b$上有两点$A(x_1,y_1),B(x_2,y_2)$，$k$称作直线的斜率，$x$轴正轴与直线向上方向的夹角记作$\alpha(0^\circ \le \alpha < 180^\circ,\alpha \ne 90^\circ)$，称作直线的倾斜角，
探究$\alpha$与$k$的关系：

$$
k=\frac{y_1-y_2}{x_1-x_2}=\frac{\Delta y}{\Delta x}=\tan \alpha
$$

当$\alpha=90^\circ$时，直线垂直于$y$轴，$y_1=y_2$，此时$k=0,\tan \alpha=0$;

当$0^\circ<\alpha<90^\circ$时，$k>0,\tan \alpha>0$;

当$90^\circ<\alpha<180^\circ$时，$k<0,\tan \alpha<0$;

注意：当$\alpha=90^\circ$时，直线垂直于$x$轴，$x_1=x_2$，此时$k$不存在，$\tan \alpha$也不存在。

总结：倾斜角不是$90^\circ$的直线，其倾斜角的正切值叫做这条直线的斜率，垂直于$x$轴的直线斜率不存在。

特别的，若直线$y=k_1x+b_1$与直线$y=k_2x+b_2$垂直(假设$k_1>0,k_2<0)$，倾斜角分别为$\alpha,\beta$，
则有$\beta = 90^\circ + \alpha$.
给出公式$\tan(90^\circ+\alpha)=\cot \alpha$，则有$k_1\cdot k_2=\tan\alpha\cdot \tan\beta=\tan\alpha\cdot \tan(90^\circ+\alpha)=-\tan\alpha\cdot \cot\alpha=-1$.

`````

`````{admonition} 定理
:class: important

现推导点到直线距离公式：假设直线$y=kx+b$，直线的倾斜角为$\alpha$，有点$P(x_1,y_1)$，则点$P$到直线的距离$d=\frac{|kx_1-y_1+b|}{\sqrt{1+k^2}}$.

证明：将直线平移，使其经过点$A$，则平移后的直线解析式为$y=k(x-x_1)+y_1$，设平移前的直线与$x$轴的交点坐标为$A\left(-\frac{b}{k},0\right)$，
平移后的直线与$x$轴的交点坐标为$B\left(\frac{kx_1-y_1}{k},0\right)$，两条直线的距离则为$AB\cdot \sin \alpha$或$AB\cdot \sin(180^\circ-\alpha)$.

当$0^\circ \le \alpha < 180 ^\circ$时，$\sin \alpha = \sin(180^\circ-\alpha)$，故$d=|\frac{kx_1-y_1+b}{k}|\cdot \sin \alpha$.

由$\tan \alpha = k$，推出$\sin \alpha = \frac{|k|}{\sqrt{1+k^2}}$，所以$d=\frac{|kx_1-y_1+b|}{\sqrt{1+k^2}}$.

`````
