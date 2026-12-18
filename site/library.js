const form = document.querySelector('#filters');
const query = document.querySelector('#query');
const select = document.querySelector('#drawer');
const status = document.querySelector('#status');
const empty = document.querySelector('#empty');
const hero = document.querySelector('#hero');
const heading = document.querySelector('#library-head');
const gallery = document.querySelector('#gallery');
const entries = document.querySelector('#entries');
const resultTitle = document.querySelector('#result-title');
const back = document.querySelector('#back');
const clear = document.querySelector('#clear');
const catalog = document.querySelector('#catalog');
const routes = new Map();
const drawers = [...document.querySelectorAll('.drawer')].map(node => {
  routes.set(node.id, { drawer: node.id, target: node });
  const context = node.querySelector('h2').textContent;
  const nav = new Map([...node.querySelectorAll('.shelf-nav a')].map(link => [link.hash.slice(1), link]));
  const shelves = [...node.querySelectorAll('.shelf')].map(shelf => {
    routes.set(shelf.id, { drawer: node.id, target: shelf });
    const shelfTitle = shelf.querySelector('h3').textContent;
    return { node: shelf, link: nav.get(shelf.id), rows: [...shelf.querySelectorAll('.resource')].map(row => ({
      node: row,
      text: [context, shelfTitle, ...Array.from(row.querySelectorAll('a, small, p'), part => part.textContent)].join(' ').toLowerCase(),
    })) };
  });
  return { node, shelves };
});

function render() {
  const terms = query.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
  const isBrowsing = !select.value && !terms.length;
  hero.hidden = heading.hidden = gallery.hidden = !isBrowsing;
  entries.hidden = resultTitle.hidden = back.hidden = clear.hidden = isBrowsing;
  if (isBrowsing) return;

  let count = 0;
  let shown = 0;
  for (const { node, shelves } of drawers) {
    const inScope = !select.value || node.id === select.value;
    let hasResults = false;
    for (const shelf of shelves) {
      let any = false;
      for (const row of shelf.rows) {
        const visible = inScope && terms.every(term => row.text.includes(term));
        row.node.hidden = !visible;
        if (visible) { count++; any = true; }
      }
      shelf.node.hidden = shelf.link.hidden = !any;
      hasResults ||= any;
    }
    node.hidden = !hasResults;
    if (hasResults) shown++;
  }
  status.textContent = `${count} ${count === 1 ? 'resource' : 'resources'} · ${shown} ${shown === 1 ? 'drawer' : 'drawers'}`;
  empty.hidden = count > 0;
}

let currentURL;
function restore() {
  if (currentURL === location.href) return;
  currentURL = location.href;
  const params = new URLSearchParams(location.search);
  const route = routes.get(location.hash.slice(1));
  query.value = params.get('q') || '';
  select.value = route?.drawer || params.get('drawer') || '';
  if (select.selectedIndex < 0) select.value = '';
  render();
  if (route && route.target.getClientRects().length) {
    route.target.focus({ preventScroll: true });
    const target = route.target.id === route.drawer ? catalog : route.target;
    const href = location.href;
    // Native fragment navigation can scroll after the history event.
    requestAnimationFrame(() => { if (location.href === href) target.scrollIntoView(); });
  }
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
  currentURL = location.href;
  render();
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
window.addEventListener('hashchange', restore);
window.addEventListener('popstate', restore);
form.hidden = false;
restore();
