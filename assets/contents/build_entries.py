import json
from pathlib import Path
import pymupdf
root=Path(__file__).resolve().parents[2]
d=pymupdf.open(root/'main.pdf')
rows=[]
for level,title,p in d.get_toc():
    if level<=4:
        fixes={'22.2.1 A = (B+C)':'22.2.1 sin A = sin(B + C)','33.6.1 常考构造 lnxx':'33.6.1 常考构造 (ln x) / x','7.11 内角为60的菱形':'7.11 内角为60°的菱形','21.3 y=x 的图像与性质':'21.3 y = sin x 的图像与性质','21.4 y=x 的图像与性质':'21.4 y = cos x 的图像与性质','21.5 y=A(x+) 的性质':'21.5 y = A sin(ωx + φ) 的性质'}
        rows.append(dict(level=level,title=fixes.get(title,title),page=d[p-1].get_label() or str(p)))
(root/'assets/contents/entries.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
print('entries',len(rows),'chapters',sum(r['level']==1 for r in rows))
