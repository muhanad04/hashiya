"""Check the library in skills/hashiya and build the site from it.

    pip install -r tools/requirements.txt
    python tools/build.py            # check, then write _site/
    python tools/build.py --check    # check only
"""

import argparse
from html import escape
import json
import os
from pathlib import Path
import re
from shutil import copytree, copyfile, rmtree
from string import Template
import sys

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/hashiya'
SITE = ROOT / 'site'
# GitHub Actions sets this, so links and commands follow the repository's real name.
REPOSITORY = os.environ.get('GITHUB_REPOSITORY', 'muhanad04/hashiya')

GROUPS = {
    'components': 'Components',
    'interface': 'Interface',
    'engineering': 'Engineering',
    '': 'Across everything',
}
MAX_WORDS = 1000
MAX_DESCRIPTION = 1024  # Agent Skills specification
STRENGTHS = ('Must', 'Should', 'Tune')

md = MarkdownIt('commonmark', {'html': False}).enable('table')


def slug(text):
    text = re.sub(r'[`*]', '', text).lower()
    return re.sub(r'[^\w -]', '', text).strip().replace(' ', '-')


class Page:
    def __init__(self, path):
        self.path = path
        self.key = path.relative_to(SKILL).with_suffix('').as_posix()
        self.group = path.parent.name if path.parent != SKILL else ''
        self.text = path.read_text(encoding='utf-8')
        self.title = re.search(r'^# (.+)$', self.text, re.M)[1]
        after = self.text.split(f'# {self.title}\n', 1)[1].strip()
        self.lead = after.split('\n\n', 1)[0]
        self.headings = re.findall(r'^#{2,3} (.+)$', self.text, re.M)
        self.rules = re.findall(r'^### (.+)$', self.text, re.M)

    @property
    def depth(self):
        return self.key.count('/')


def load():
    pages = [Page(p) for p in sorted(SKILL.rglob('*.md')) if p.name != 'SKILL.md']
    order = {g: i for i, g in enumerate(GROUPS)}
    return sorted(pages, key=lambda p: (order[p.group], p.title))


# --- checks ---------------------------------------------------------------

def check(pages):
    problems = []
    router = (SKILL / 'SKILL.md').read_text(encoding='utf-8')
    front = re.match(r'---\n(.*?)\n---\n', router, re.S)
    fields = dict(line.split(': ', 1) for line in front[1].splitlines()) if front else {}
    if fields.get('name') != SKILL.name:
        problems.append(f'SKILL.md: name must be "{SKILL.name}", the folder name')
    if not 0 < len(fields.get('description', '')) <= MAX_DESCRIPTION:
        problems.append(f'SKILL.md: description must be 1 to {MAX_DESCRIPTION} characters')

    routed = set(re.findall(r'\]\(([\w/-]+)\.md\)', router))
    for page in pages:
        if page.key not in routed:
            problems.append(f'{page.key}.md: SKILL.md does not link to it')
        words = len(page.text.split())
        if words > MAX_WORDS:
            problems.append(f'{page.key}.md: {words} words, the limit is {MAX_WORDS}')
        if page.group == 'components':
            for need in ('## Choose', '## Accept when', '## Sources'):
                if need not in page.text:
                    problems.append(f'{page.key}.md: missing "{need}"')
        elif page.group:
            for part in re.split(r'^### ', page.text, flags=re.M)[1:]:
                title = part.split('\n', 1)[0]
                if page.key.endswith('platform') or title == 'Which tool':
                    continue  # tables of facts, not rules
                if not re.search(r'^> \*\*(%s)' % '|'.join(STRENGTHS), part, re.M):
                    problems.append(f'{page.key}.md: "{title}" has no Must, Should or Tune')

    anchors = {p.key: {slug(h) for h in p.headings} for p in pages}
    for path in SKILL.rglob('*.md'):
        for label, target in re.findall(r'\[([^\]]+)\]\(([^)\s]+)\)', re.sub(r'`[^`\n]+`', '', path.read_text(encoding='utf-8'))):
            if target.startswith('https://'):
                continue
            file, _, anchor = target.partition('#')
            found = (path.parent / file).resolve()
            if not found.is_file():
                problems.append(f'{path.relative_to(ROOT)}: broken link {target}')
            elif anchor and anchor not in anchors.get(found.relative_to(SKILL).with_suffix('').as_posix(), ()):
                problems.append(f'{path.relative_to(ROOT)}: no heading for {target}')
    return problems


# --- pages ----------------------------------------------------------------

def to_pages(html):
    """Point links between Markdown files at the built pages."""
    return re.sub(r'href="(?!https?:)([^"#]+)\.md(#[^"]*)?"', lambda m: f'href="{m[1]}.html{m[2] or ""}"', html)


def summary(lead, limit=130):
    """The first sentences of a lead, without the ones that only point elsewhere."""
    kept = ''
    for sentence in re.split(r'(?<=[.!?]) ', lead):
        if '](' in sentence or (kept and len(kept) + len(sentence) > limit):
            break
        kept = f'{kept} {sentence}'.strip()
    return kept


def render(text, label='Table'):
    """Markdown to HTML for the site. A wide table scrolls in a region named after its heading."""
    html = to_pages(md.render(text))
    html = html.replace('<table>', f'<div class="scroll" tabindex="0" role="region" aria-label="{escape(label, quote=True)}"><table>')
    html = html.replace('</table>', '</table></div>').replace('<pre>', '<pre tabindex="0">')
    return re.sub(r'<li>\[ \] ', '<li>', html)


def gloss(html):
    """The quoted lines after a rule are its note in the margin."""
    for word in STRENGTHS:
        html = html.replace(f'<strong>{word}', f'<strong class="{word.lower()}">{word}', 1)
    html = html.replace('\n<strong>Check:</strong>', '</p><p class="check"><strong>Check:</strong>')
    return html.replace('<blockquote>', '<aside class="gloss">').replace('</blockquote>', '</aside>')


def heading(level, text):
    name = slug(text)
    inner = md.renderInline(text)
    return f'<h{level} id="{name}"><a class="anchor" href="#{name}">{inner}</a></h{level}>'


def body(page):
    """Split a file at its headings. Each part is a text column and a margin."""
    after = page.text.split(f'# {page.title}\n', 1)[1].strip()
    if '\n\n' in after:
        after = after.split('\n\n', 1)[1]
    parts = re.split(r'^(#{2,3}) (.+)$', after, flags=re.M)
    out = [f'<section class="part">{render(parts[0])}</section>'] if parts[0].strip() else []
    accept = ''
    for marks, title, text in zip(parts[1::3], parts[2::3], parts[3::3]):
        level = max(2, len(marks) - 1) if page.group != 'components' and '\n## ' not in page.text else len(marks)
        if title == 'Accept when':
            accept = f'<aside class="gloss accept">{heading(2, title)}{render(text)}</aside>'
            continue
        quote = re.search(r'(^>.*(?:\n>.*)*)', text, re.M)
        note = gloss(render(quote[1])) if quote else ''
        text = text.replace(quote[1], '') if quote else text
        out.append(f'<section class="part"><div>{heading(level, title)}{render(text, title)}</div>{note}</section>')
    if accept:
        return f'<div class="with-accept"><div>{"".join(out)}</div>{accept}</div>'
    return ''.join(out)


def nav(pages, current, base):
    out = []
    for group, name in GROUPS.items():
        links = ''.join(
            f'<li><a href="{base}{p.key}.html"{" aria-current=page" if p is current else ""}>{escape(p.title)}</a></li>'
            for p in pages if p.group == group)
        out.append(f'<h2>{name}</h2><ul>{links}</ul>')
    return ''.join(out)


def library(pages):
    out = []
    for group, name in GROUPS.items():
        items = []
        for p in (p for p in pages if p.group == group):
            rules = ''.join(f'<li hidden><a href="{p.key}.html#{slug(r)}">{md.renderInline(r)}</a></li>'
                            for r in (p.rules or p.headings))
            items.append(f'<li class="file"><a class="name" href="{p.key}.html">{escape(p.title)}</a>'
                         f'<p>{md.renderInline(summary(p.lead))}</p><ul class="hits">{rules}</ul></li>')
        out.append(f'<section class="group"><h3>{name}</h3><ul>{"".join(items)}</ul></section>')
    return ''.join(out)


def results():
    """Rows for the newest test in evals/: points without and with the library, three runs together."""
    scores = json.loads(max((ROOT / 'evals').glob('results-*.json')).read_text(encoding='utf-8'))
    jobs = {job.replace('-', ' ').capitalize(): [sum(map(sum, sides[side])) for side in ('without', 'with')]
            for job, sides in scores.items()}
    whole = len(next(iter(scores.values()))['with']) * 20
    total = [sum(pair[i] for pair in jobs.values()) / len(jobs) for i in (0, 1)]
    rows = []
    for job, (before, after) in [*jobs.items(), ('Average', total)]:
        low = whole / 2  # the plot starts at half the points, and its heading says so
        place = [f'{max(0, (value - low) / (whole - low)):.1%}' for value in (before, after)]
        rows.append(f'<tr><th scope="row">{job}</th><td>{before:g}</td>'
                    f'<td><div class="plot" style="--from:{place[0]};--to:{place[1]}" aria-hidden="true">'
                    f'<i class="gain"></i><i class="without"></i><i class="with"></i></div></td><td>{after:g}</td></tr>')
    return '\n'.join(rows)


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8')


def build(pages, out):
    if out.exists():
        rmtree(out)
    owner, name = REPOSITORY.split('/')
    shared = dict(
        repository=REPOSITORY,
        github=f'https://github.com/{REPOSITORY}',
        home=f'https://{owner}.github.io/{name}/',
        version=(ROOT / 'VERSION').read_text(encoding='utf-8').strip(),
        files=len(pages),
        rules=sum(len(p.rules) for p in pages),
        components=sum(p.group == 'components' for p in pages),
        mark=re.sub(r'\s*<title>.*?</title>', '', (ROOT / 'brand/mark.svg').read_text(encoding='utf-8'))
              .replace('role="img"', 'aria-hidden="true"').strip(),
    )
    template = Template((SITE / 'page.html').read_text(encoding='utf-8'))

    home = Template((SITE / 'home.html').read_text(encoding='utf-8')).substitute(
        shared, library=library(pages), results=results(), word=(SITE / 'word.svg').read_text(encoding='utf-8').strip())
    write(out / 'index.html', template.substitute(
        shared, base='', page='home', title='Hashiya: conventions for coding agents', main=home, nav='',
        description='Short, testable interface and engineering conventions that coding agents open when a task needs them.'))

    for i, page in enumerate(pages):
        base = '../' * page.depth
        after = pages[(i + 1) % len(pages)]
        article = Template((SITE / 'article.html').read_text(encoding='utf-8')).substitute(
            shared, base=base, title=escape(page.title), lead=to_pages(md.renderInline(page.lead)), body=body(page),
            group=GROUPS[page.group], markdown=f'{page.path.name}', nav=nav(pages, page, base),
            next=f'{base}{after.key}.html', next_title=escape(after.title))
        plain = re.sub(r'[`*\[\]]|\(\S+\.md\)', '', page.lead).split('. ')[0]
        write(out / f'{page.key}.html', template.substitute(
            shared, base=base, page='article', title=f'{page.title} · Hashiya', main=article,
            description=escape(plain, quote=True)))

    copytree(SKILL, out, dirs_exist_ok=True)  # the Markdown sits beside each page
    copytree(SITE / 'fonts', out / 'fonts')
    copytree(SITE / 'vendor', out / 'vendor')
    for file in ('style.css', 'app.js', 'scene.js'):
        copyfile(SITE / file, out / file)
    copyfile(ROOT / 'brand/mark.svg', out / 'mark.svg')
    copyfile(ROOT / 'brand/social.png', out / 'social.png')
    (out / '.nojekyll').touch()


def main():
    cli = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.add_argument('--check', action='store_true', help='check the library without building the site')
    cli.add_argument('--output', type=Path, default=ROOT / '_site')
    args = cli.parse_args()
    pages = load()
    problems = check(pages)
    if problems:
        sys.exit('\n'.join(problems))
    print(f'{len(pages)} files and {sum(len(p.rules) for p in pages)} rules are in order')
    if not args.check:
        build(pages, args.output)
        print(f'Site written to {args.output}')


if __name__ == '__main__':
    main()
