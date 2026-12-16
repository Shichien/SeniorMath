document.addEventListener('DOMContentLoaded', () => {
  const article = document.querySelector('article.bd-article');
  if (!article) return;
  for (const box of article.querySelectorAll('.admonition.dropdown')) {
    const details = document.createElement('details');
    details.className = 'admonition tip book-answer';
    if (box.id) details.id = box.id;
    const title = document.createElement('summary');
    title.className = 'admonition-title';
    title.append(...box.firstElementChild.childNodes);
    box.firstElementChild.remove();
    details.append(title, ...box.childNodes);
    box.replaceWith(details);
  }

  function revealTarget() {
    const target = document.getElementById(location.hash.slice(1));
    if (!target || !article.contains(target)) return;
    for (let el = target; el; el = el.parentElement) {
      if (el.tagName === 'DETAILS') el.open = true;
    }
    target.scrollIntoView({block:'start'});
  }
  window.addEventListener('hashchange', revealTarget);

  // Measure the actual text and rendered SVGs, including fractions and radicals.
  const grids = [...article.querySelectorAll('.choices')];
  function arrange() {
    for (const grid of grids) grid.classList.add('measuring');
    const columns = grids.map(grid => {
      const gap = parseFloat(getComputedStyle(grid).columnGap);
      const limit = grid.clientWidth;
      const widest = Math.max(...[...grid.children].map(p => p.scrollWidth));
      if (limit >= 460 && 4 * widest + 3 * gap <= limit) return 4;
      return 2 * widest + gap <= limit ? 2 : 1;
    });
    grids.forEach((grid, i) => {
      grid.classList.remove('measuring');
      grid.style.setProperty('--columns', columns[i]);
    });
  }
  const ready = window.MathJax?.startup?.promise || Promise.resolve();
  Promise.all([ready, document.fonts.ready]).then(() => {
    arrange();
    revealTarget();
    let width = article.clientWidth;
    new ResizeObserver(() => {
      if (width !== article.clientWidth) {
        width = article.clientWidth;
        arrange();
      }
    }).observe(article);
  });
  article.addEventListener('toggle', arrange, true);
  window.addEventListener('load', arrange);
});
