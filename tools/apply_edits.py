#!/usr/bin/env python3
"""Vie muokkausnäkymässä tehdyt tekstimuutokset lähteisiin.

    python3 tools/apply_edits.py muutokset.json

Syöte on lista kannan asiakirjoja (kokoelma "edits"). Suomenkielinen teksti menee tiedostoon translations.py,
englanninkielinen myös lähdesivuille. Kommentit ja muiden kielten päivitystarpeet tulostetaan: ne tehdään käsin.
Aja lopuksi build_i18n.py.
"""
import ast, html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = f'{HERE}/translations.py'
SITE = os.path.join(os.path.dirname(HERE), 'laplandwhispers.com')
SOURCES = [f'{SITE}/index.html', f'{SITE}/inari/index.html', f'{SITE}/privacy/index.html']


def table():
    src = open(TABLE, encoding='utf-8').read()
    node = next(n for n in ast.parse(src).body if isinstance(n, ast.Assign) and n.targets[0].id == 'T')
    return src.encode(), {k.value: (k, v) for k, v in zip(node.value.keys, node.value.values)}


def put(raw, node, text):
    """Replace one string literal; ast columns are UTF-8 byte offsets."""
    lines = raw.split(b'\n')
    at = lambda row, col: sum(len(l) + 1 for l in lines[:row - 1]) + col
    out = raw[:at(node.lineno, node.col_offset)] + repr(text).encode() + raw[at(node.end_lineno, node.end_col_offset):]
    open(TABLE, 'wb').write(out)


for e in json.load(open(sys.argv[1], encoding='utf-8')):
    e = e.get('data', e)
    if e.get('status') != 'new':
        continue
    if e['type'] == 'note':
        print(f"KOMMENTTI  {e['page']} | {e['what']}\n           {e['text']}\n"); continue
    raw, T = table()
    key, text = e['key'], re.sub(r'\s+', ' ', e['text']).strip()
    if key not in T:
        print(f'EI LÖYDY   {key}\n'); continue
    if not text:
        print(f'POISTA     {key}  (tee käsin: elementti pois lähdesivulta)\n'); continue
    k, v = T[key]
    if e['lang'] == 'fi':
        put(raw, v.elts[0], text)
    else:
        tag, plain = key.split('|', 1) if re.match(r'\w+\|', key) else ('', key)
        put(raw, k, f'{tag}|{text}' if tag else text)
        words = r'\s+'.join(re.escape(html.escape(w, quote=False)) for w in plain.split())
        hits = 0
        for path in SOURCES:
            s = open(path, encoding='utf-8').read()
            s, n = re.subn(r'((?:<%s\b[^>]*)?>\s*)%s(\s*<)' % (tag or r'\w+', words), lambda m: m[1] + html.escape(text, quote=False) + m[2], s)
            hits += n
            if n: open(path, 'w', encoding='utf-8').write(s)
        if not hits: print('TARKISTA   ei löytynyt lähdesivuilta:', plain)
    print(f"VIETY {e['lang']}   {e['old']}\n        → {text}\n        englanti: {key if e['lang'] == 'fi' else text}\n        päivitä muut kielet\n")
