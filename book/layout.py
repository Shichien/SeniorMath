"""Add readable labels, equation links, and choice grids to Jupyter Book HTML."""

from collections import Counter
import re
from bs4 import BeautifulSoup

KINDS = {
    "定义": "definition",
    "定理": "theorem",
    "推论": "corollary",
    "引理": "lemma",
    "例题": "example",
    "习题": "problem",
    "练习": "exercise",
}


def format_page(page, chapter, counters, equation_map):
    html = page.read_text()
    start = html.index('<article class="bd-article">')
    end = html.index("</article>", start) + len("</article>")
    article = BeautifulSoup(html[start:end], "html.parser")
    for box in article.select(".admonition"):
        title = box.find(class_="admonition-title", recursive=False)
        if not title:
            continue
        match = re.match(
            r"^(定义|定理|推论|引理|例题|习题(?!组)|练习)(?: +\d+)?", title.get_text()
        )
        if not match:
            continue
        kind = KINDS[match[1]]
        counters[kind] += 1
        number = f"{chapter}.{counters[kind]}"
        box["class"].append("book-" + kind)
        box["id"] = box.get("id", f"{kind}-{number.replace('.', '-')}")
        label = article.new_tag(
            "a", href="#" + box["id"], attrs={"class": "book-label"}
        )
        label.string = f"{match[1]} {number}"
        first = title.contents[0]
        first.replace_with(label, str(first)[match.end() :])

    for eq in article.select("div.math"):
        counters["equation"] += 1
        number = f"{chapter}.{counters['equation']}"
        eq_id = eq.get("id", "eq-" + number.replace(".", "-"))
        eq["id"] = eq_id
        equation_map[(page.name, eq_id)] = number
        label = article.new_tag("a", href="#" + eq_id, attrs={"class": "eq-number"})
        label.string = f"({number})"
        row = article.new_tag("div", attrs={"class": "equation-row"})
        eq.wrap(row)
        row.append(label)

    for first in article.select("p > strong:first-child"):
        if first.get_text() != "A." or first.parent.find_parent(class_="dropdown"):
            continue
        options = [first.parent]
        for letter in "BCD":
            nxt = options[-1].find_next_sibling()
            if (
                not nxt
                or nxt.name != "p"
                or not nxt.strong
                or not nxt.get_text().startswith(letter + ".")
            ):
                break
            options.append(nxt)
        if len(options) == 4:
            grid = article.new_tag("div", attrs={"class": "choices", "role": "list"})
            options[0].insert_before(grid)
            for option in options:
                option["role"] = "listitem"
                grid.append(option)
    page.write_text(html[:start] + str(article) + html[end:])


def format_book(site, chapters):
    equation_map = {}
    pages = []
    for number, chapter in enumerate(chapters, 1):
        counters = Counter()
        for item in [chapter, *chapter.get("sections", [])]:
            page = site / (item["file"] + ".html")
            pages.append(page)
            format_page(page, number, counters, equation_map)
    for page in pages:
        html = page.read_text()
        if not re.search(
            r'class="reference internal" href="[^" ]*#[^" ]+">（\d+）', html
        ):
            continue
        start = html.index('<article class="bd-article">')
        end = html.index("</article>", start) + len("</article>")
        article = BeautifulSoup(html[start:end], "html.parser")
        for link in article.select("a.reference.internal[href]"):
            path, _, anchor = link["href"].partition("#")
            number = equation_map.get((path or page.name, anchor))
            if number and re.fullmatch(r"（\d+）", link.get_text()):
                link.string = f"（{number}）"
        page.write_text(html[:start] + str(article) + html[end:])
