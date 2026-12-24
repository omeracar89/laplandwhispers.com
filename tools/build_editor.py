#!/usr/bin/env python3
"""Rakentaa muokkausnäkymän (yksityinen Artifact), jossa sivujen tekstejä voi kirjoittaa päälle.

    python3 tools/build_editor.py <tyhjä kohdekansio>

Lähteenä ovat valmiiksi rakennetut suomen- ja englanninkieliset sivut (aja ensin build_i18n.py).
Näkymä tallentaa muutokset kantaan; tools/apply_edits.py vie ne lähteisiin.
"""
import hashlib, json, os, re, shutil, sys
from bs4 import BeautifulSoup, Comment, NavigableString
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from translations import T

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(os.path.dirname(HERE), 'laplandwhispers.com')
PAGES = (('etusivu', '/'), ('inari', '/inari/'), ('tietosuoja', '/privacy/'))
OUT = sys.argv[1]
files = set()


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def short(s):
    return hashlib.sha1(s.encode()).hexdigest()[:12]


def load(lang, path):
    p = f'{ROOT}{"" if lang == "en" else "/" + lang}{path}index.html'
    return BeautifulSoup(open(p, encoding='utf-8').read(), 'html.parser').find(id='top')


def texts(top):
    return [n for n in top.find_all(string=True)
            if type(n) is NavigableString and norm(n) and not n.find_parent(['script', 'style', 'svg', 'details'])]


def asset(src):
    """Smaller copy where one exists; every used file is copied beside the page."""
    name = src.rsplit('/', 1)[-1]
    small = re.sub(r'\.webp$', '-1600.webp', name)
    if os.path.exists(f'{ROOT}/assets/{small}'):
        name = small
    files.add(name)
    return 'img/' + name


def fragment(lang, path):
    top, english = load(lang, path), load('en', path)
    mine, source = texts(top), texts(english)
    assert len(mine) == len(source), (lang, path, len(mine), len(source))
    for node, src in zip(mine, source):
        key, tag = norm(src), src.parent.name
        key = f'{tag}|{key}' if f'{tag}|{key}' in T else key
        if key not in T or node.parent.name == 'option' or node.find_parent(class_='hp'):
            continue
        span = top_soup.new_tag('span', attrs={'class': 'ed', 'data-id': f'{lang}-{short(key)}', 'data-key': key})
        lead, tail = node[:len(node) - len(node.lstrip())], node[len(node.rstrip()):]
        span.string = norm(node)
        node.replace_with(span)
        if lead: span.insert_before(' ')
        if tail: span.insert_after(' ')

    for c in top.find_all(string=lambda s: isinstance(s, Comment)): c.extract()
    for el in top.select('.dock, details, .hp, .status, .mute'): el.decompose()
    for el in top.select('[data-out]'): el.decompose()
    for el in top.select('[hidden]'): del el['hidden']
    for v in top.select('video'):
        v.replace_with(top_soup.new_tag('img', src=asset(v['poster']), alt=v.get('aria-label', '')))
    for s in top.select('source'): s['srcset'] = asset(s['srcset'])
    for i in top.select('img'):
        if i['src'].startswith('/'): i['src'] = asset(i['src'])
        for a in ('srcset', 'sizes', 'loading'): i.attrs.pop(a, None)
    for el in top.select('button, label, form'): el.name = 'div'; el.attrs.pop('type', None); el.attrs.pop('for', None)
    for el in top.select('input, select'): el['disabled'] = ''; el['tabindex'] = '-1'; el.attrs.pop('id', None)
    for el in top.select('a'): el.name = 'span'; el.attrs = {k: v for k, v in el.attrs.items() if k in ('class', 'style')}

    for block in top.find_all(recursive=False):
        if block.name in ('header', 'footer'): continue
        img, first = block.find('img'), block.find(class_='ed')
        what = (img and norm(img.get('alt', ''))) or (first and norm(first.get_text())) or 'Osio'
        block['data-note'] = f'{path.strip("/") or "etusivu"}-{short(img["src"] if img else first["data-key"])}'
        block['data-what'] = ('Kuva: ' if img else 'Osio: ') + what
    top['id'] = 'site'
    top.attrs.pop('dir', None)
    return str(top)


top_soup = BeautifulSoup('', 'html.parser')
os.makedirs(f'{OUT}/img', exist_ok=True); os.makedirs(f'{OUT}/fonts', exist_ok=True)
with open(f'{OUT}/pages.json', 'w', encoding='utf-8') as f:
    rows = [json.dumps({'page': p, 'lang': l, 'html': fragment(l, path)}, ensure_ascii=False) for p, path in PAGES for l in ('fi', 'en')]
    f.write('[\n' + ',\n'.join(rows) + '\n]\n')

css = re.search(r'<style>(.*?)</style>', open(f'{ROOT}/index.html', encoding='utf-8').read(), re.S)[1]
css += open(f'{ROOT}/css/lang.css', encoding='utf-8').read()
css = re.sub(r"url\('/fonts/([^']+)'\)", lambda m: shutil.copy(f'{ROOT}/fonts/{m[1]}', f'{OUT}/fonts/') and f"url('fonts/{m[1]}')", css)
open(f'{OUT}/site.css', 'w', encoding='utf-8').write(css)
for n in files: shutil.copy(f'{ROOT}/assets/{n}', f'{OUT}/img/{n}')
for n in os.listdir(f'{HERE}/editor'): shutil.copy(f'{HERE}/editor/{n}', f'{OUT}/{n}')
print(len(files), 'kuvaa,', sum(r.count('data-key') for r in rows), 'muokattavaa tekstiä')
