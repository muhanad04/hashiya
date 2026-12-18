const form = document.querySelector('#filters');
const query = document.querySelector('#query');
const select = document.querySelector('#drawer');
const status = document.querySelector('#status');
const empty = document.querySelector('#empty');
const nav = new Map([...document.querySelectorAll('.index a')].map(link => [link.hash.slice(1), link.parentElement]));
const drawers = [...document.querySelectorAll('.drawer')].map(node => {
  const context = node.querySelector('.drawer-head').textContent;
  return { node, shelves: [...node.querySelectorAll('.shelf')].map(shelf => ({
    node: shelf,
    rows: [...shelf.querySelectorAll('.resource')].map(row => ({
      node: row,
      text: `${context} ${shelf.querySelector('h3').textContent} ${row.textContent}`.toLowerCase(),
    })),
  })) };
});

function update() {
  const terms = query.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
  let count = 0;
  let shown = 0;
  for (const { node, shelves } of drawers) {
    const inScope = !select.value || node.id === select.value;
    let matches = 0;
    for (const shelf of shelves) {
      let any = false;
      for (const row of shelf.rows) {
        const visible = inScope && terms.every(term => row.text.includes(term));
        row.node.hidden = !visible;
        if (visible) { matches++; any = true; }
      }
      shelf.node.hidden = !any;
    }
    node.hidden = matches === 0;
    const item = nav.get(node.id);
    item.hidden = node.hidden;
    item.querySelector('span').textContent = matches;
    count += matches;
    if (matches) shown++;
  }
  status.textContent = `${count} ${count === 1 ? 'resource' : 'resources'} · ${shown} ${shown === 1 ? 'drawer' : 'drawers'}`;
  empty.hidden = count > 0;
}

function restore() {
  const params = new URLSearchParams(location.search);
  query.value = params.get('q') || '';
  select.value = nav.has(params.get('drawer')) ? params.get('drawer') : '';
  update();
}

function filter() {
  const url = new URL(location.href);
  url.hash = '';
  for (const field of [query, select]) {
    const value = field.value.trim();
    if (value) url.searchParams.set(field.name, value);
    else url.searchParams.delete(field.name);
  }
  if (url.href !== location.href) history.replaceState(null, '', url);
  update();
}

form.addEventListener('input', filter);
form.addEventListener('submit', event => event.preventDefault());
form.addEventListener('reset', event => {
  event.preventDefault();
  query.value = '';
  select.value = '';
  filter();
  query.focus();
});
window.addEventListener('popstate', restore);
restore();
form.hidden = false;
