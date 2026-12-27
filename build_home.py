#!/usr/bin/env python3
"""Builds index.html and 404.html. Run after editing articles.py:  python3 build_home.py"""
import html, json
from articles import A
E = lambda s: html.escape(s, quote=True)
INTRO = {'Australia': 'Surf towns, big cities and a working holiday that can change your year.',
         'Canada': 'Mountains, lakes and a new working holiday season that just opened.',
         'Germany': 'Easy trains, real career routes and a life in the middle of Europe.'}
LABEL = {'Trip': 'Travel', 'Moving': 'Move', 'Visas': 'Visas and work'}
cards = ''.join('<section class="c" id="%s"><h3>%s</h3><p>%s</p>%s</section>' % (c.lower(), c, INTRO[c], ''.join(
    '<a href="/guides/%s/"><small>%s</small>%s</a>' % (a['slug'], LABEL[a['topic']], E(a['title'])) for a in A if a['country'] == c)) for c in INTRO)
CSS = '''<style>
:root{--bg:#FFF7F3;--ink:#C23416;--text:#3a1d18;--muted:#7a5d62;--card:#fff;--line:rgba(194,52,22,.18);--serif:'Playfair Display',Georgia,serif}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--text);font:17px/1.6 'Plus Jakarta Sans',system-ui,sans-serif}
a{color:var(--ink)}:focus-visible{outline:3px solid var(--ink);outline-offset:3px;border-radius:8px}
.w{max-width:1120px;margin:0 auto;padding:0 20px}
.hero{color:#fff;background:linear-gradient(180deg,rgba(58,18,14,.62),rgba(58,18,14,.38) 45%,rgba(58,18,14,.66)),#5b3a35 url(/img/hero-sea.webp) center/cover}
.top{display:flex;justify-content:space-between;align-items:center;gap:10px 20px;flex-wrap:wrap;padding-top:18px}
.top img{height:30px;width:auto;display:block}nav{display:flex;flex-wrap:wrap;gap:4px 18px}nav a{color:#fff;font-weight:700;font-size:.95rem;text-decoration:none;padding:8px 0}nav a:hover{text-decoration:underline}
.h{padding:76px 0 84px;max-width:760px}h1,h2,h3{font-family:var(--serif);line-height:1.15;text-wrap:balance}h1{font-size:clamp(2.2rem,6vw,3.6rem);margin:0 0 16px}
.h p{font-size:1.15rem;margin:0 0 28px;max-width:56ch}.b{display:flex;flex-wrap:wrap;gap:12px}
.btn{display:inline-block;background:var(--ink);color:#fff;font-weight:800;text-decoration:none;border-radius:14px;padding:14px 22px;border:2px solid var(--ink)}.btn.l{background:#fff;color:var(--ink);border-color:#fff}
.s{padding:60px 0 0}h2{font-size:clamp(1.6rem,4vw,2.2rem);margin:0 0 8px}.s>.w>p{margin:0 0 24px;color:var(--muted);max-width:62ch}
.g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}.c{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:24px}
.c h3{font-size:1.6rem;margin:0 0 6px}.c p{margin:0 0 14px;color:var(--muted)}.c a{display:block;border-top:1px solid var(--line);padding:14px 0;font-weight:700;line-height:1.35;color:var(--text);text-decoration:none}.c a:last-child{padding-bottom:0}.c a:hover{color:var(--ink)}
.c small{display:block;color:var(--ink);font-size:.82rem;margin-bottom:3px}
.nye{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;background:#ffe9e0;border:1px solid var(--line);border-radius:20px;padding:22px 24px;margin-top:28px}.nye p{margin:0}
.me{background:#3a1d18;color:#fff4ee;margin-top:64px;padding:60px 0}.me .w{display:grid;grid-template-columns:1.1fr 1fr;gap:28px 56px;align-items:start}.me p{margin:0 0 20px;color:#f3dcd4}.me ol{margin:0;padding-left:1.2em}.me li{margin:0 0 14px}.me li b{color:#fff}
.on{display:flex;flex-wrap:wrap;gap:12px}.on a{border:2px solid var(--ink);border-radius:14px;padding:11px 18px;font-weight:800;text-decoration:none;background:#fff}
footer{margin-top:64px;border-top:1px solid var(--line);padding:26px 0 40px;font-size:.92rem;color:var(--muted)}
@media(max-width:860px){.g,.me .w{grid-template-columns:minmax(0,1fr)}.h{padding:52px 0 60px}.s{padding-top:46px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
</style>'''
def head(title, desc, extra=''):
    return f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title><meta name="description" content="{desc}">{extra}
<meta name="theme-color" content="#5b3a35"><link rel="icon" type="image/png" href="/icon-192.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/manifest.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Plus+Jakarta+Sans:wght@500;700;800&display=swap" rel="stylesheet">
{CSS}'''
TOP = '<div class="w top"><a href="/" aria-label="CITYSIDE home"><img src="/img/logo-cream.png" alt="CITYSIDE" width="158" height="30"></a><nav aria-label="Main"><a href="/#countries">Countries</a><a href="/guides/">Guides</a><a href="/#on">What\'s on</a><a href="/plan/">Contact</a></nav></div>'
END = '''<footer><div class="w">CITYSIDE helps you travel, move and work in Australia, Canada and Germany.<br><a href="/guides/">Guides</a> · <a href="/plan/">Contact</a> · <a href="https://www.instagram.com/juli_teshuva/" rel="noopener">Instagram</a> · <a href="/terms.html">Terms</a> · &copy; CITYSIDE 2026</div></footer>
<script data-goatcounter="https://cityside.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body></html>
'''
T = 'Travel, move and work in Australia, Canada and Germany | CITYSIDE'
D = 'Free two-minute guides to travelling, moving to and working in Australia, Canada and Germany, and personal help planning your trip or move.'
ld = {'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'CITYSIDE', 'url': 'https://cityside.app/', 'description': D}
open('index.html', 'w', encoding='utf-8').write(head(T, D, f'''
<link rel="canonical" href="https://cityside.app/"><meta property="og:type" content="website"><meta property="og:site_name" content="CITYSIDE"><meta property="og:title" content="{T}"><meta property="og:description" content="{D}"><meta property="og:url" content="https://cityside.app/"><meta property="og:image" content="https://cityside.app/img/og.jpg?v=2"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld)}</script>
<script>/* Older shared links and the admin address open the map */
(function(){{var q=new URLSearchParams(location.search);if(q.get('e')||q.get('city')||location.hash==='#admin')location.replace('/map/'+location.search+location.hash)}})();</script>''') + f'''</head><body>
<div class="hero">{TOP}<div class="w"><div class="h"><h1>Travel, move or work abroad. Start here.</h1>
<p>Free two-minute guides to Australia, Canada and Germany, with real prices and honest tips. And if you want it planned for you, I'm here.</p>
<div class="b"><a class="btn" href="/plan/">Plan it with Julia</a><a class="btn l" href="#countries">Choose a country</a></div></div></div></div>
<main>
<section class="s" id="countries"><div class="w"><h2>Where are you dreaming of?</h2><p>Every guide takes two minutes and links to the official sources.</p>
<div class="g">{cards}</div>
<div class="nye" id="nye"><p><b>New Year's Eve 2026:</b> free fireworks in Sydney, Melbourne, Toronto and Berlin.</p><a class="btn" href="/guides/new-years-eve-2026/">See times and places</a></div></div></section>
<section class="me"><div class="w"><div><h2>Hi, I'm Julia.</h2><p>I've been to all three countries, and I know how big a new place can feel from far away. My guides are free because good information should be. When you want someone to put it all together for you, that's my job.</p><a class="btn l" href="/plan/">Tell me your plan</a></div>
<ol><li><b>A trip:</b> a day-by-day route that fits your dates, budget and pace.</li><li><b>A move:</b> your budget, your first weeks and where to live, in a clear order.</li><li><b>Visas:</b> guides that explain the main routes in plain words. For personal visa advice, I'll point you to licensed professionals.</li></ol></div></section>
<section class="s" id="on"><div class="w"><h2>Already in Australia?</h2><p>See festivals, markets, run clubs and free things to do in Melbourne and Sydney.</p>
<div class="on"><a href="/melbourne/">Melbourne</a><a href="/sydney/">Sydney</a><a href="/map/">Open the map</a></div></div></section>
</main>
<script>if(new Date()>new Date('2027-01-01T12:00:00Z'))document.getElementById('nye').remove();</script>
''' + END)
open('404.html', 'w', encoding='utf-8').write(head('Page not found | CITYSIDE', 'This page has moved.', '<meta name="robots" content="noindex">') + f'''</head><body>
<div class="hero">{TOP}<div class="w"><div class="h"><h1>This page isn't here any more.</h1><p>CITYSIDE now focuses on Australia, Canada and Germany. The guides are a good place to start.</p><div class="b"><a class="btn" href="/guides/">See the guides</a><a class="btn l" href="/">Go to the home page</a></div></div></div></div>
''' + END)
