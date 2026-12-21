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
