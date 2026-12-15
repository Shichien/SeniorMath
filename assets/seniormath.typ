#set page(width: 1100pt, height: 340pt, margin: 0pt, fill: rgb("f8f7ef"))
#let ink = rgb("123c46")
#let sea = rgb("008781")
#let red = rgb("da6243")
#let gold = rgb("d59c35")
#set text(font: ("Libertinus Serif", "Source Han Serif SC"), fill: ink)
#let at(x,y,obj) = place(top+left, dx:x*1pt, dy:y*1pt, obj)
#let seg(x,y,u,v,s) = at(x,y,line(end: ((u - x)*1pt,(v - y)*1pt),stroke:s))
#for i in range(25) {seg(530+i*24,0,530+i*24,340,0.55pt+rgb("dce8e1"))}
#for i in range(15) {seg(530,i*24+2,1100,i*24+2,0.55pt+rgb("dce8e1"))}
#at(61,54,text(size:15pt,tracking:3pt,weight:"bold",fill:sea)[MATHEMATICS  /  NOTES])
#at(54,105,text(size:84pt,weight:"bold")[Senior#text(fill:sea)[Math]])
#seg(63,215,115,215,3pt+red)
#at(62,245,text(size:29pt,tracking:5pt,weight:"bold")[初高中数学讲义])
// a = 200, b = 120, c = 160, P = (120,96)
#at(610,50,ellipse(width:400pt,height:240pt,fill:rgb("bce6df55"),stroke:2.6pt+sea))
#seg(560,170,1060,170,1pt+ink)
#seg(810,18,810,318,1pt+ink)
#seg(930,74,930,170,(paint:sea,dash:"dashed",thickness:1pt))
#seg(650,170,930,74,2.4pt+red)
#seg(930,74,970,170,2.4pt+red)
#seg(835,31.25,1060,132.5,1.7pt+gold)
#for (x,y,col) in ((650,170,red),(970,170,red),(930,74,red),(810,170,ink)) { at(x - 5,y - 5,circle(radius:5pt,fill:col,stroke:white+1.2pt)) }
#for (x,y,t) in ((640,182,[$F_1$]),(960,182,[$F_2$]),(784,182,[$O$]),(924,42,[$P$]),(723,227,[$P F_1 + P F_2 = 2a$])) {at(x,y,text(size:22pt,t))}
