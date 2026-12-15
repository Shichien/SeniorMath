#set page(width: 760pt, height: 1040pt, margin: 30pt, fill: white)
#set text(font: ("Source Han Serif SC", "SimSun"), size: 17pt, fill: rgb("#263644"), lang: "zh")
#set par(leading: 5pt)
#let entries = json("entries.json")
#let chunks = entries.chunks(21)
#for i in range(0, chunks.len(), step: 2) {
  if i > 0 { pagebreak() }
  text(size: 28pt, weight: "bold", fill: rgb("#087f8c"))[SeniorMath · 完整目录]
  h(1fr)
  text(size: 15pt)[#(i / 2 + 1)]
  v(8pt)
  text(size: 13pt, fill: rgb("#667682"))[章 / 节 / 小节 / 细目 · 保留全部层级 · 页码对应讲义]
  v(12pt)
  line(length: 100%, stroke: 1pt + rgb("#c8dce0"))
  v(12pt)
  grid(columns: (1fr, 1fr), gutter: 26pt,
    ..chunks.slice(i, calc.min(i + 2, chunks.len())).map(items => [
      #for r in items {
        block(width: 100%, above: 0pt, below: 10pt)[
          #if r.level == 1 {
            block(width: 100%, fill: rgb("#e8f4f5"), inset: 7pt, radius: 3pt)[
              #grid(columns: (1fr, 28pt), gutter: 6pt,
                text(size: 19pt, weight: "bold", fill: rgb("#087f8c"), r.title),
                align(right, text(size: 14pt, r.page)))
            ]
          } else {
            pad(left: (r.level - 2) * 13pt)[
              #grid(columns: (1fr, 30pt), gutter: 8pt,
                text(size: 17pt, weight: if r.level == 2 { "bold" } else { "regular" }, r.title),
                align(right, text(size: 15pt, fill: rgb("#667682"), r.page)))
            ]
          }
        ]
      }
    ])
  )
}
