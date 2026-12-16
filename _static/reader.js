// Use native disclosure controls so solutions work with keyboard and touch.
document.addEventListener('DOMContentLoaded', () => {
  for (const box of document.querySelectorAll('article .admonition.dropdown')) {
    const details = document.createElement('details');
    details.className = 'admonition tip';
    const title = document.createElement('summary');
    title.className = 'admonition-title';
    title.textContent = box.firstElementChild.textContent;
    box.firstElementChild.remove();
    details.append(title, ...box.childNodes);
    box.replaceWith(details);
  }
});
