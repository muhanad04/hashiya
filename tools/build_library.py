"""Publish the drawer tables as browsable HTML and a JSON catalog."""

import argparse
from html import escape
import json
from pathlib import Path
import re
from shutil import copyfile
from string import Template
from urllib.parse import quote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REPO = 'https://github.com/muhanad04/momoReference'
LINK = re.compile(r'\[([^\]]+)\]\(([^\s)]+)\)')
ROW = re.compile(r'\| (\[[^|]+\]\([^|]+\)) \| ([^|]+) \|')


def slug(text):
    return re.sub(r'[^\w -]', '', text.lower()).replace(' ', '-')


def parse_drawer(path):
    lines = path.read_text(encoding='utf-8').splitlines()
    if not lines or not lines[0].startswith('# '):
        raise ValueError(f'{path}: missing drawer title')
    drawer = {'id': path.stem, 'title': lines[0][2:], 'shelves': []}
    shelf = None
    for number, line in enumerate(lines[1:], 2):
        for label, key in [('Open for', 'scope'), ('Know first', 'concepts'), ('Agent', 'agent')]:
            if line.startswith(f'**{label}:** '):
                value = line.split('** ', 1)[1]
                drawer[key] = [concept(path, *match) for match in LINK.findall(value)] if key == 'concepts' else value
        if line.startswith('## '):
            title = line[3:]
            if title == 'Leads':
                break  # Unreviewed sources are not published in the catalog.
            shelf = {'id': f'{path.stem}-{slug(title)}', 'title': title, 'resources': []}
            drawer['shelves'].append(shelf)
        if line.startswith('|') and not line.startswith(('| Open |', '| --- |')):
            row = ROW.fullmatch(line)
            match = LINK.fullmatch(row[1]) if row else None
            url = urlsplit(match[2]) if match else None
            if not shelf or not match or url.scheme != 'https' or not url.hostname or url.username or not row[2].strip():
                raise ValueError(f'{path}:{number}: expected | [Title](https://source) | Description |')
            shelf['resources'].append({'title': match[1], 'url': match[2], 'note': row[2]})
    if not all(drawer.get(key) for key in ('scope', 'concepts', 'agent', 'shelves')):
        raise ValueError(f'{path}: drawer needs Open for, Know first, Agent, and a shelf')
    shelves = drawer['shelves']
    if len({s['id'] for s in shelves}) != len(shelves) or any(not s['resources'] for s in shelves):
        raise ValueError(f'{path}: shelf names must be unique and each shelf needs a resource')
    return drawer


def concept(path, title, url):
    file, _, anchor = url.partition('#')
    target = (path.parent / file).resolve()
    if not target.is_relative_to(ROOT / 'topics') or not target.is_file():
        raise ValueError(f'{path}: unknown concept {url}')
    if anchor and anchor not in {slug(h) for h in re.findall(r'^#{1,6} (.+)$', target.read_text(encoding='utf-8'), re.M)}:
        raise ValueError(f'{path}: unknown concept anchor {url}')
    return {'title': title, 'path': target.relative_to(ROOT).as_posix() + (f'#{anchor}' if anchor else '')}


def render_drawer(drawer, source):
    e = escape
    key = e(drawer['id'], quote=True)
    concepts = ''.join(f'<li><a href="{e(source + c["path"])}">{e(c["title"])}</a></li>' for c in drawer['concepts'])
    shelves = []
    for shelf in drawer['shelves']:
        rows = []
        for item in shelf['resources']:
            domain = urlsplit(item['url']).hostname.removeprefix('www.')
            rows.append(f'<li class="resource"><div><a href="{e(item["url"])}">{e(item["title"])}</a>'
                        f'<small>{e(domain)}</small></div><p>{e(item["note"])}</p></li>')
        shelves.append(f'<section class="shelf" id="{e(shelf["id"])}" tabindex="-1"><h3>{e(shelf["title"])}</h3>'
                       f'<ul class="resources">{"".join(rows)}</ul></section>')
    shelf_links = ''.join(f'<a href="#{e(s["id"])}">{e(s["title"])}</a>' for s in drawer['shelves'])
    return (f'<article class="drawer" id="{key}" tabindex="-1"><header class="drawer-head"><h2>{e(drawer["title"])}</h2>'
            f'<div class="source"><a href="{e(source)}drawers/{key}.md">Markdown</a>'
            f'<a href="catalog/{key}.json">JSON</a></div><p>{e(drawer["scope"])}</p></header>'
            f'<nav class="shelf-nav" aria-label="{e(drawer["title"])} shelves">{shelf_links}</nav>'
            f'<details class="concepts"><summary>Concepts &amp; agent notes</summary><p>{e(drawer["agent"])}</p>'
            f'<ul>{concepts}</ul></details>{"".join(shelves)}</article>')


def build(output, ref):
    drawers = sorted((parse_drawer(p) for p in (ROOT / 'drawers').glob('*.md')), key=lambda d: d['title'])
    version = (ROOT / 'VERSION').read_text(encoding='utf-8').strip()
    if not drawers or not re.fullmatch(r'\d+\.\d+', version):
        raise ValueError('Expected at least one drawer and a numeric major.minor VERSION')
    counts = {}
    urls = set()
    for drawer in drawers:
        counts[drawer['id']] = 0
        for shelf in drawer['shelves']:
            for resource in shelf['resources']:
                key = resource['url'].rstrip('/')
                if key in urls:
                    raise ValueError(f'Duplicate catalog URL: {key}')
                urls.add(key)
                counts[drawer['id']] += 1
    source = f'{REPO}/blob/{quote(ref, safe="")}/'
    gallery = sorted(drawers, key=lambda d: (d['id'] != 'web-design', d['title']))
    cards = ''.join(
        f'<li><a class="drawer-card" href="#{escape(d["id"])}">'
        f'<span class="card-top"><span class="card-number">No. {i:02d}</span><span>{counts[d["id"]]} resources</span></span>'
        f'<strong class="card-title">{escape(d["title"])}</strong>'
        f'<span class="card-scope">{escape(d["scope"])}</span>'
        '<span class="card-action" aria-hidden="true">Open drawer '
        '<span class="card-handle"><svg class="icon"><use href="#icon-forward"/></svg></span></span></a></li>'
        for i, d in enumerate(gallery, 1)
    )
    options = ''.join(f'<option value="{escape(d["id"])}">{escape(d["title"])}</option>' for d in drawers)
    template = Template((ROOT / 'site/index.html').read_text(encoding='utf-8'))
    plate = (ROOT / 'site/cabinet-plate.svg').read_text(encoding='utf-8')
    page = template.substitute(version=escape(version), resource_count=len(urls), drawer_count=len(drawers),
                               plate=plate, cards=cards, options=options, drawers=''.join(render_drawer(d, source) for d in drawers))
    output.mkdir(parents=True, exist_ok=True)
    (output / 'index.html').write_text(page, encoding='utf-8')
    metadata = {'version': version, 'source': source}
    write_json(output / 'catalog.json', {**metadata, 'drawers': drawers})
    scoped = output / 'catalog'
    scoped.mkdir(exist_ok=True)
    for drawer in drawers:
        write_json(scoped / f'{drawer["id"]}.json', {**metadata, 'drawer': drawer})
    (output / '.nojekyll').touch()
    for asset in ('library.css', 'library.js', 'cabinet-plate.svg'):
        copyfile(ROOT / 'site' / asset, output / asset)
    print(f'Built v{version}: {len(drawers)} drawers, {len(urls)} resources at {output}')


def write_json(path, payload):
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--output', type=Path, default=ROOT / '_site')
    cli.add_argument('--ref', default='main', help='GitHub source ref for snapshot links')
    args = cli.parse_args()
    try:
        build(args.output, args.ref)
    except (ValueError, OSError) as error:
        cli.exit(1, f'{error}\n')
