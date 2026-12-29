{
const $ = id => document.getElementById(id);

// Label table cells for the stacked phone layout
for (const t of document.querySelectorAll('table.stack')) {
  const heads = [...t.rows[0].cells].map(c => c.textContent);
  for (const r of [...t.tBodies[0].rows]) [...r.cells].forEach((c, i) => { c.dataset.l = heads[i] || ''; });
}

// Footer year
if ($('yr')) $('yr').textContent = new Date().getFullYear();

// Mobile menu
const nav = $('nav'), menu = $('menu');
if (nav && menu) {
  menu.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    menu.setAttribute('aria-expanded', open);
  });
  // Groups expand on small screens; the current page's group starts open
  const small = matchMedia('(max-width: 900px)');
  nav.querySelectorAll('.dd').forEach(dd => {
    const head = dd.firstElementChild;
    if (dd.classList.contains('on')) dd.classList.add('x');
    head.setAttribute('aria-expanded', dd.classList.contains('x'));
    head.addEventListener('click', e => {
      if (!small.matches) return;
      e.preventDefault();
      head.setAttribute('aria-expanded', dd.classList.toggle('x'));
    });
  });
}

// Purchased items: search and filter
const table = $('items');
if (table) {
  const rows = [...table.tBodies[0].rows];
  const q = $('q'), cat = $('cat'), count = $('count');
  const run = () => {
    const term = q.value.trim().toLowerCase();
    const c = cat ? cat.value : '';
    let n = 0;
    for (const r of rows) {
      const show = (!c || r.dataset.c === c) && (!term || r.textContent.toLowerCase().includes(term));
      r.hidden = !show;
      if (show) n++;
    }
    count.textContent = n === 1 ? '1 item' : n + ' items';
  };
  q.addEventListener('input', run);
  if (cat) cat.addEventListener('change', run);
  addEventListener('claude:export', e => e.detail.setRows('#items', rows.map(r => ({
    'No.': r.cells[0].textContent, 'Serial no.': r.cells[1].textContent, 'Name of item': r.cells[2].textContent,
    'Coding no.': r.cells[3].textContent
  }))));
}

// Contact form (not wired to email yet)
const form = $('f');
if (form) {
  form.addEventListener('submit', e => {
    e.preventDefault();
    if (!$('name').value.trim() || !$('email').value.includes('@') || !$('message').value.trim()) {
      $('sent').textContent = 'Please fill in your name, email and message.';
      return;
    }
    $('sent').textContent = 'Thanks. This form is not connected to email yet, so please also call or email us.';
    form.reset();
  });
}
}

// Photo viewer
{
  const zs = document.querySelectorAll('.zoom');
  if (zs.length) {
    const d = document.createElement('dialog');
    d.id = 'lb';
    d.innerHTML = '<button type="button" aria-label="Close">Close</button><img alt="">';
    document.body.appendChild(d);
    const img = d.querySelector('img');
    d.querySelector('button').addEventListener('click', () => d.close());
    d.addEventListener('click', e => { if (e.target === d) d.close(); });
    for (const z of zs) z.addEventListener('click', () => {
      img.src = z.dataset.src;
      img.alt = z.querySelector('img').alt;
      d.showModal();
    });
  }
}

// Motion: reveals, counters, hero slideshow, rotating word, sticky header, step line
{
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const de = document.documentElement;
  de.classList.add('js');
  // Auto-reveal sections on inner pages
  document.querySelectorAll('main > section:not(.hx):not(.hero2):not(.marq) > .wrap > *').forEach((el, i) => {
    if (!el.closest('.rv') && !el.querySelector('.rv')) { el.classList.add('rv'); }
  });
  const count = el => {
    const n = +el.dataset.n, sx = el.dataset.s || '';
    if (still) { el.textContent = n + sx; return; }
    const t0 = performance.now(), dur = 1400;
    const step = t => {
      const k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3);
      el.textContent = Math.round(n * e) + sx;
      if (k < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    e.target.classList.add('in');
    e.target.querySelectorAll?.('[data-n]').forEach(count);
    io.unobserve(e.target);
  }), { rootMargin: '0px 0px -8% 0px' });
  document.querySelectorAll('.rv, .flow4').forEach(el => io.observe(el));
  requestAnimationFrame(() => de.classList.add('ready'));

  if (!still) {
    const cycle = (sel, ms) => {
      const box = document.querySelector(sel); if (!box) return;
      const kids = [...box.children]; let i = 0;
      setInterval(() => { kids[i].classList.remove('on'); i = (i + 1) % kids.length; kids[i].classList.add('on'); }, ms);
    };
    cycle('.hx-bg', 6000);
    cycle('.rot', 2200);
  }
  const top = document.querySelector('.top');
  const onScroll = () => top && top.classList.toggle('scrolled', scrollY > 10);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
}
