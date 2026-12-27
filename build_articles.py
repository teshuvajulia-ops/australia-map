#!/usr/bin/env python3
"""Builds guides/<slug>/index.html for each article, and the article list on /guides/.
Run after editing articles.py:  python3 build_articles.py && python3 build_event_pages.py"""
import html, json, os, re
from articles import A, CHECKED
E = lambda s: html.escape(s, quote=True)
css = re.search(r'<style>.*?</style>', open('city_template.html', encoding='utf-8').read(), re.S)[0]
css = css.replace('</style>', '''.kick{font-weight:800;font-size:.8rem;color:var(--ink);margin:6px 0 0}.by{font-size:.86rem;color:var(--muted);margin:0 0 14px}
article ul{padding-left:1.15em}article li{margin:7px 0}article h2{font-size:1.2rem}article a{color:var(--ink)}
.lead{font-size:1.06rem}.heart{border:1.5px solid var(--line);background:var(--card);border-radius:16px;padding:14px 16px;margin:22px 0;font-weight:700}
.box{background:rgba(194,52,22,.08);border-radius:14px;padding:12px 14px;font-size:.9rem}.src{font-size:.86rem;color:var(--muted)}.src a,.more a{color:var(--ink);font-weight:700}
</style>''')
CTA = {'Trip': ('Want this trip built around you?', "Tell me your dates, budget and what you love. I'll plan it day by day.", 'Plan my trip'),
       'Moving': ('Thinking about making the move?', "Tell me where and when. I'll help you plan your budget, first weeks and where to live.", 'Plan my move'),
       'Visas': ('Got the visa part covered?', "I can help with everything around it: budget, first weeks, where to live and what to see.", 'Plan my move')}
for a in A:
    words = len(re.sub(r'<[^>]+>', ' ', a['body']).split())
    assert 300 <= words <= 430, (a['slug'], words)
    print(words, a['slug'])
    url = 'https://cityside.app/guides/%s/' % a['slug']
    ld = {'@context': 'https://schema.org', '@type': 'Article', 'headline': a['title'], 'description': a['desc'], 'url': url,
          'author': {'@type': 'Person', 'name': 'Julia Teshuva'}, 'publisher': {'@type': 'Organization', 'name': 'CITYSIDE'},
          'datePublished': '2026-12-27', 'dateModified': '2026-12-27', 'image': 'https://cityside.app/img/og.jpg'}
    h, p, b = CTA[a['topic']]
    q = '?where=%s&need=%s' % (a['country'], 'trip' if a['topic'] == 'Trip' else 'move')
    more = ''.join('<li><a href="/guides/%s/">%s</a></li>' % (x['slug'], E(x['title'])) for x in A if x['country'] == a['country'] and x is not a)
    out = f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(a['title'])} | CITYSIDE</title>
<meta name="description" content="{E(a['desc'])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:site_name" content="CITYSIDE">
<meta property="og:title" content="{E(a['title'])}"><meta property="og:description" content="{E(a['desc'])}">
<meta property="og:url" content="{url}"><meta property="og:image" content="https://cityside.app/img/og.jpg?v=2">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#FDF3E1">
<link rel="icon" type="image/png" href="/icon-192.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;700;800&display=swap" rel="stylesheet">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{css}</head><body>
<div class="wrap">
<header><a href="/"><img src="/logo-cityside.png" alt="CITYSIDE"></a></header>
<a class="crumb" href="/guides/">← All guides</a>
<main><article>
<p class="kick">{a['flag']} {a['country']} · {a['topic']}</p>
<h1>{E(a['title'])}</h1>
<p class="by">By Julia · 2 min read · Facts checked {CHECKED}</p>
{a['body']}
<aside class="plan"><b>{h}</b><p>{p}</p><a class="btn main" href="/plan/{E(q)}">{b}</a></aside>
<p class="src">Prices and rules change. Check the official pages: {' · '.join('<a href="%s" rel="noopener">%s</a>' % (u, E(n)) for n, u in a['sources'])}</p>
<h2>More about {a['country']}</h2><ul class="more">{more}</ul>
</article></main>
<p class="foot"><a href="/">Map</a> · <a href="/guides/">Guides</a> · <a href="/plan/">Contact</a><br>&copy; CITYSIDE 2026 · <a href="/terms.html">Terms</a></p>
</div>
<script data-goatcounter="https://cityside.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body></html>
'''
    if not os.path.isdir('plan'): out = re.sub(r'<aside class="plan">.*?</aside>\n?| · <a href="/plan/">Contact</a>', '', out, flags=re.S)
    os.makedirs('guides/' + a['slug'], exist_ok=True)
    open('guides/%s/index.html' % a['slug'], 'w', encoding='utf-8').write(out)
lst = '<!--ARTICLES--><section class="arts">' + ''.join(
    '<div><h2>%s %s</h2>%s</div>' % (next(x['flag'] for x in A if x['country'] == c), c, ''.join(
        '<a href="/guides/%s/"><small>%s · 2 min</small>%s</a>' % (x['slug'], x['topic'], E(x['title'])) for x in A if x['country'] == c))
    for c in ('Australia', 'Canada', 'Germany')) + '</section><!--/ARTICLES-->'
s = open('guides/index.html', encoding='utf-8').read()
if '<!--ARTICLES-->' in s: s = re.sub(r'<!--ARTICLES-->.*?<!--/ARTICLES-->', lambda m: lst, s, flags=re.S)
else:
    k = '  <div class="wrap">\n    <div class="cta"'; assert s.count(k) == 1
    s = s.replace(k, '  <div class="wrap">\n    ' + lst + '\n    <div class="cta"')
    s = s.replace('@media(max-width:900px){.grid', '.arts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin:0 0 28px}.arts h2{font:700 22px/1.2 \'Playfair Display\',Georgia,serif;margin:0 0 10px}.arts a{display:block;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 16px;margin:0 0 10px;color:var(--ink);font-weight:700;line-height:1.35;text-decoration:none}.arts a:hover{border-color:var(--coral)}.arts small{display:block;color:var(--coral);font-size:13px;margin-bottom:3px}\n@media(max-width:900px){.arts{grid-template-columns:minmax(0,1fr)}}\n@media(max-width:900px){.grid', 1)
    for x, y in (('<h1>City guides for Melbourne and Sydney</h1>', '<h1>Guides for travelling, moving and working abroad</h1>'),
                 ("What's on this week, run clubs, language exchanges and neighbourhood tips, for people who just arrived and want to meet others.</p>", "Two-minute guides to Australia, Canada and Germany, plus what's on this week in Melbourne and Sydney.</p>"),
                 ("Guides for newcomers in Melbourne and Sydney: what's on this week, run clubs, language exchanges, neighbourhoods and Christmas events.", "Two-minute guides to travelling, moving to and working in Australia, Canada and Germany, plus what's on in Melbourne and Sydney.")):
        assert s.count(x) == 1, x; s = s.replace(x, y)
    # filter bar belongs to the city guides below the articles
    m = re.search(r'<div class="bar pad" role="search">.*?</div>\n</div>\n', s, re.S)
open('guides/index.html', 'w', encoding='utf-8').write(s)
# older Melbourne and Sydney guides get their own address too (text lives in guides/city_guides.json)
for g in json.load(open('guides/city_guides.json', encoding='utf-8')):
    city = {'mel': 'Melbourne', 'syd': 'Sydney'}[g['city']]; url = 'https://cityside.app/guides/%s/' % g['id']
    extra = '.item{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 16px;margin:14px 0}.item h4{margin:0 0 6px}.item p{margin:0 0 8px}.item dl{display:grid;grid-template-columns:max-content minmax(0,1fr);gap:4px 12px;margin:0;font-size:.92em}.item dt{font-weight:700}.item dd{margin:0}.free{font-size:.78rem;color:#0f7a42;margin-left:6px}.paid{color:#8a5a00}.note{background:rgba(194,52,22,.08);border-radius:14px;padding:12px 14px}h3{margin:22px 0 6px}</style>'
    out = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(g['title'])} | CITYSIDE</title><meta name="description" content="{E(g['dek'])}"><link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:title" content="{E(g['title'])}"><meta property="og:description" content="{E(g['dek'])}"><meta property="og:url" content="{url}"><meta property="og:image" content="https://cityside.app/img/og.jpg?v=2">
<meta name="theme-color" content="#FDF3E1"><link rel="icon" type="image/png" href="/icon-192.png">
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;700;800&display=swap" rel="stylesheet">
{css.replace('</style>', extra)}</head><body><div class="wrap">
<header><a href="/"><img src="/logo-cityside.png" alt="CITYSIDE"></a></header><a class="crumb" href="/guides/">← All guides</a>
<main><article><p class="kick">{city}</p><h1>{E(g['title'])}</h1><p class="by">{g['min']} min read · {E(g['upd'])}</p><p class="lead">{E(g['dek'])}</p>{g['body']}
<p><a class="btn main" href="/{city.lower()}/">What's on in {city}</a></p></article></main>
<p class="foot"><a href="/">Map</a> · <a href="/guides/">Guides</a><br>&copy; CITYSIDE 2026 · <a href="/terms.html">Terms</a></p></div>
<script data-goatcounter="https://cityside.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script></body></html>
'''
    os.makedirs('guides/' + g['id'], exist_ok=True)
    open('guides/%s/index.html' % g['id'], 'w', encoding='utf-8').write(out)
