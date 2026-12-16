document.addEventListener('DOMContentLoaded', async () => {
  const results = document.querySelector('#results');
  if (results) {
    const search = document.querySelector('.lookup input');
    function filter() {
      const term = search.value.trim().toLowerCase();
      results.replaceChildren();
      for (const [slug, title, n, level] of window.topics) {
        if (term ? !title.toLowerCase().includes(term) : level !== 1) continue;
        const link = document.createElement('a');
        link.href = `${slug}.html#p${n}`;
        link.textContent = title;
        const page = document.createElement('small');
        page.textContent = `第 ${n} 页`;
        link.append(page);
        results.append(link);
      }
      if (!results.childElementCount) results.textContent = '未找到匹配的知识点，请试试更短的关键词。';
    }
    search.oninput = filter;
    filter();
    return;
  }
  const sheets = document.querySelector('.sheets');
  if (!sheets) return;
  const field = document.querySelector('.tools input');
  const pdfLink = document.querySelector('.tools a');
  field.onchange = () => {
    if (!field.checkValidity() || !field.value) return;
    const n = Number(field.value);
    field.blur();
    const chapter = window.topics.findLast(t => t[3] === 1 && t[2] <= n);
    location.href = `${chapter[0]}.html#p${n}`;
  };
  function track() {
    const line = document.querySelector('.tools').getBoundingClientRect().bottom + 50;
    const current = [...sheets.children].find(page => page.getBoundingClientRect().bottom > line);
    if (!current) return;
    if (document.activeElement !== field) field.value = current.id.slice(1);
    pdfLink.hash = `page=${current.dataset.pdf}`;
  }
  window.addEventListener('scroll', track, {passive: true});
  window.addEventListener('resize', track);
  track();
  let zoom = 100;
  document.querySelectorAll('.tools button').forEach((button, i) => {
    button.onclick = () => {
      zoom = Math.min(300, Math.max(75, zoom + (i ? 25 : -25)));
      sheets.style.setProperty('--zoom', zoom + '%');
      document.getElementById('p' + field.value)?.scrollIntoView();
    };
  });
  if (location.protocol === 'file:') {
    sheets.innerHTML = '<p>请通过本地 HTTP 服务阅读，或点击上方「打开 PDF」。</p>';
    return;
  }
  try {
    const lib = await import('./pdf.min.mjs');
    lib.GlobalWorkerOptions.workerSrc = new URL('_static/pdf.worker.min.mjs', document.baseURI).href;
    const pdf = await lib.getDocument('_static/SeniorMath.pdf').promise;
    const render = new IntersectionObserver(entries => {
      for (const {target, isIntersecting} of entries) {
        target.replaceChildren();
        if (!isIntersecting) continue;
        const canvas = document.createElement('canvas');
        target.append(canvas);
        pdf.getPage(+target.dataset.pdf).then(page => {
          if (!canvas.isConnected) return;
          const viewport = page.getViewport({scale: 3});
          canvas.width = viewport.width;
          canvas.height = viewport.height;
          return page.render({canvasContext: canvas.getContext('2d'), viewport}).promise;
        }).catch(() => {target.textContent = '本页加载失败，请打开 PDF 阅读。';});
      }
    }, {rootMargin: '100% 0px'});
    track();
    for (const page of sheets.children) {
      render.observe(page);
    }
  } catch {
    sheets.innerHTML = '<p>无法加载正文，请点击上方「打开 PDF」。</p>';
  }
});
