#!/usr/bin/env python3
"""Builds the Z50II Field Cards: print.html (A5 pages) and phone.html (artifact page)."""
import math, pathlib
from cards import DECKS, CARDS

OUT = pathlib.Path(__file__).parent

TOKENS = """
:root{--bg:#f2f4f6;--surface:#ffffff;--fg:#18222c;--muted:#5a6875;--line:#d3dae0;
--d1:#1c6b74;--d2:#45589f;--d3:#96581a;--d4:#8f3655;--a:#c9731d;--s:#2a78b0;--i:#7355a3;--on:#ffffff}
"""
DARK = "--bg:#10151a;--surface:#1a2129;--fg:#e6ebf0;--muted:#98a5b1;--line:#2f3943;color-scheme:dark"

# Component styles shared by both outputs. Sizes are in em so each output sets one base size.
SHARED = """
.card{--deck:var(--d1);color:var(--fg)}
.card.d2{--deck:var(--d2)}.card.d3{--deck:var(--d3)}.card.d4{--deck:var(--d4)}
.hd{background:var(--deck);color:var(--on);display:flex;justify-content:space-between;align-items:flex-end;gap:1em}
.hd .deck{font-size:.78em;letter-spacing:.14em;text-transform:uppercase;opacity:.88}
.hd h1{font-family:var(--display);font-size:2.2em;line-height:1.05;margin:.12em 0 0;text-wrap:balance}
.hd .num{font-family:var(--display);font-size:2.2em;font-weight:700;line-height:1;font-variant-numeric:tabular-nums;white-space:nowrap}
.hd .num small{font-size:.42em;font-weight:400;opacity:.85}
.body{display:flex;flex-direction:column;gap:1.05em;line-height:1.4}
.body p{margin:0}
.lead{font-size:1.08em}
.body h2{font-size:.78em;letter-spacing:.13em;text-transform:uppercase;color:var(--muted);margin:0 0 .5em;font-weight:700}
.t{width:100%;border-collapse:collapse;font-size:.95em}
.t td,.t th{padding:.36em .6em .36em 0;border-bottom:1px solid var(--line);vertical-align:top;text-align:left}
.t th{font-size:.82em;color:var(--muted);font-weight:700;letter-spacing:.06em;text-transform:uppercase}
.t td:first-child{font-weight:700;white-space:nowrap;padding-right:1em}
.t td:last-child,.t th:last-child{padding-right:0}
.t tr:last-child td{border-bottom:0}
.t.wrap td:first-child{white-space:normal}
.tip{background:var(--surface);border:1px solid var(--line);border-radius:.45em;padding:.75em 1em}
.tip b.lab{color:color-mix(in srgb,var(--deck) 70%,var(--fg));text-transform:uppercase;font-size:.8em;letter-spacing:.1em;margin-right:.5em}
.eq{font-weight:700;margin-top:.4em;font-size:.95em}
.boxes{display:grid;gap:.7em}
.boxes>div{border:1px solid var(--line);border-radius:.45em;padding:.6em .8em;background:var(--surface);font-size:.92em;min-width:0}
.boxes>div>b:first-child{display:block;font-size:1.06em;margin-bottom:.1em}
.split{display:flex;gap:1.4em;align-items:center}
.split>.fig{flex:none}
.split>div{min-width:0;display:flex;flex-direction:column;gap:.6em}
.fig svg{display:block;width:100%;height:auto}
.steps{margin:0;padding-left:1.4em;display:flex;flex-direction:column;gap:.3em}
.steps li::marker{font-weight:700;color:color-mix(in srgb,var(--deck) 70%,var(--fg))}
.scale{margin-bottom:.75em}
.scale .name{display:flex;justify-content:space-between;align-items:baseline;gap:1em;font-weight:700;margin-bottom:.3em}
.scale .name span{font-weight:400;color:var(--muted);font-size:.85em;text-align:right}
.bar{display:grid;grid-template-columns:repeat(7,1fr);border-radius:.4em;overflow:hidden;--c:var(--deck)}
.sa .bar{--c:var(--a)}.ss .bar{--c:var(--s)}.si .bar{--c:var(--i)}
.bar div{text-align:center;font-size:.92em;font-weight:700;padding:.5em 0;color:var(--on);font-variant-numeric:tabular-nums}
.bar div:nth-child(1){background:color-mix(in srgb,var(--c) 28%,var(--surface));color:var(--fg)}
.bar div:nth-child(2){background:color-mix(in srgb,var(--c) 40%,var(--surface));color:var(--fg)}
.bar div:nth-child(3){background:color-mix(in srgb,var(--c) 52%,var(--surface));color:var(--fg)}
.bar div:nth-child(4){background:color-mix(in srgb,var(--c) 78%,var(--surface))}
.bar div:nth-child(5){background:color-mix(in srgb,var(--c) 90%,var(--surface))}
.bar div:nth-child(6){background:var(--c)}
.bar div:nth-child(7){background:color-mix(in srgb,var(--c) 85%,#000)}
.ends{display:flex;justify-content:space-between;gap:1em;font-size:.85em;color:var(--muted);margin-top:.25em}
.arrow{display:flex;justify-content:space-between;font-size:.82em;font-weight:700;color:var(--muted);border-top:1px solid var(--line);padding-top:.45em}
.ca{color:color-mix(in srgb,var(--a) 80%,var(--fg))}.cs{color:color-mix(in srgb,var(--s) 80%,var(--fg))}.ci{color:color-mix(in srgb,var(--i) 80%,var(--fg))}
.menu{font-weight:700}
svg text{font-family:inherit}
.f-fg{fill:var(--fg)}.f-mu{fill:var(--muted)}.f-su{fill:var(--surface)}.f-bg{fill:var(--bg)}.f-dk{fill:var(--deck)}
.f-a{fill:var(--a)}.f-s{fill:var(--s)}.f-i{fill:var(--i)}.f-no{fill:none}.f-ln{fill:var(--line)}
.f-dks{fill:color-mix(in srgb,var(--deck) 22%,var(--surface))}
.f-dkt{fill:color-mix(in srgb,var(--deck) 70%,var(--fg))}
.s-fg{stroke:var(--fg)}.s-mu{stroke:var(--muted)}.s-dk{stroke:var(--deck)}.s-ln{stroke:var(--line)}.s-on{stroke:var(--on)}
"""

PRINT_CSS = """
@page{size:148mm 210mm;margin:0}
*{box-sizing:border-box}
html{font-size:9.9pt}
body{margin:0;--display:"Space Grotesk","Inter","Helvetica Neue",Arial,sans-serif;font-family:"Inter","Helvetica Neue",Arial,"Liberation Sans",sans-serif;background:var(--surface)}
:root{--bg:#f4f6f8}
.card{width:148mm;height:210mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden;background:#fff}
.hd{padding:5mm 10mm 4.5mm}
.body{flex:1;padding:4.5mm 10mm 0;min-height:0}
.ft{padding:0 10mm 5mm;font-size:.74em;color:var(--muted);display:flex;justify-content:space-between}
.boxes{grid-template-columns:repeat(var(--cols,3),1fr)}
.tip,.boxes>div{background:var(--bg)}
"""

PHONE_CSS = """
/* Layout: an index of four decks, then one card at a time with a sticky bar for moving between cards. */
*{box-sizing:border-box}
:root{--display:"Space Grotesk","Inter",system-ui,sans-serif;--text:"Inter",system-ui,-apple-system,"Segoe UI",sans-serif}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){%(dark)s}}
:root[data-theme="dark"]{%(dark)s}
html{font-size:16px}
body{background:var(--bg);color:var(--fg);font-family:var(--text);padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:0 3rem}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:10;background:var(--bg)}
.wrap{max-width:38rem;margin:0 auto}
a{color:inherit}
:focus-visible{outline:2px solid var(--fg);outline-offset:2px}
#index header{padding-block:1.6rem 1.2rem}
#index h1{font-family:var(--display);font-size:1.9rem;line-height:1.1;margin:0}
#index header p{margin:.4rem 0 0;color:var(--muted)}
.decklist{margin:0 0 1.4rem}
.decklist h2{font-size:.78rem;letter-spacing:.13em;text-transform:uppercase;margin:0 0 .5rem;display:flex;align-items:center;gap:.6em;color:var(--muted)}
.decklist h2 i{width:.8em;height:.8em;border-radius:50%%;background:var(--deck)}
.decklist ol{list-style:none;margin:0;padding:0;background:var(--surface);border:1px solid var(--line);border-radius:.6rem;overflow:hidden}
.decklist li+li{border-top:1px solid var(--line)}
.decklist a{display:flex;gap:.9rem;align-items:baseline;padding:.8rem 1rem;text-decoration:none;font-weight:600}
.decklist a span{font-family:var(--display);font-variant-numeric:tabular-nums;color:color-mix(in srgb,var(--deck) 70%%,var(--fg));min-width:1.6em}
.d1{--deck:var(--d1)}.d2{--deck:var(--d2)}.d3{--deck:var(--d3)}.d4{--deck:var(--d4)}
#nav{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:var(--bg);display:flex;justify-content:space-between;align-items:center;gap:.5rem;padding-block:.6rem}
#nav a{text-decoration:none;font-weight:600;font-size:.92rem;padding:.55rem .9rem;border:1px solid var(--line);border-radius:2rem;background:var(--surface);min-width:2.9rem;text-align:center}
#nav a[aria-disabled="true"]{opacity:.35;pointer-events:none}
#nav .pn{display:flex;gap:.5rem}
.card{background:var(--surface);border:1px solid var(--line);border-radius:.8rem;overflow:hidden}
.hd{padding:1.1rem 1.1rem 1rem}
.hd h1{font-size:1.75em}.hd .num{font-size:1.75em}
.body{padding:1.1rem 1.1rem 1.3rem}
.tip,.boxes>div{background:var(--bg)}
.boxes{grid-template-columns:repeat(auto-fit,minmax(9.5em,1fr))}
.split{flex-wrap:wrap;justify-content:center}
.split>.fig{max-width:100%%}
.split>div{flex:1 1 14em}
.tw{overflow-x:auto}
.ft{display:none}
@media (max-width:420px){.bar div{font-size:.72em;padding:.65em 0}.t td:first-child{white-space:normal}}
""" % {"dark": DARK}

PHONE_JS = """
(function(){
  var cards=[].slice.call(document.querySelectorAll('.card')),idx=document.getElementById('index'),
      view=document.getElementById('viewer'),prev=document.getElementById('prev'),next=document.getElementById('next'),cur=0;
  function id(n){return '#card-'+(n<10?'0':'')+n}
  function show(){
    var m=/^#card-(\\d+)$/.exec(location.hash);cur=m?Math.min(Math.max(+m[1],0),cards.length):0;
    idx.hidden=!!cur;view.hidden=!cur;
    cards.forEach(function(c,i){c.hidden=(i+1!==cur)});
    prev.href=id(Math.max(cur-1,1));next.href=id(Math.min(cur+1,cards.length));
    prev.setAttribute('aria-disabled',cur<=1);next.setAttribute('aria-disabled',cur>=cards.length);
    window.scrollTo(0,0);
  }
  window.addEventListener('hashchange',show);show();
  var x0=null,y0=null;
  view.addEventListener('touchstart',function(e){x0=e.touches[0].clientX;y0=e.touches[0].clientY},{passive:true});
  view.addEventListener('touchend',function(e){
    if(x0===null||!cur)return;var dx=e.changedTouches[0].clientX-x0,dy=e.changedTouches[0].clientY-y0;x0=null;
    if(Math.abs(dx)<70||Math.abs(dy)>50)return;
    var n=cur+(dx<0?1:-1);if(n>=1&&n<=cards.length)location.hash=id(n);
  },{passive:true});
  document.addEventListener('keydown',function(e){
    if(!cur)return;var n=cur+(e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0);
    if(n!==cur&&n>=1&&n<=cards.length)location.hash=id(n);
  });
})();
"""

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Space+Grotesk:wght@600;700&display=swap">'


def card_html(n, c):
    d = c["deck"]
    return (f'<article class="card d{d}" id="c{n:02d}">'
            f'<div class="hd"><div><div class="deck">{DECKS[d-1]}</div><h1>{c["title"]}</h1></div>'
            f'<div class="num">{n:02d}<small> / {len(CARDS)}</small></div></div>'
            f'<div class="body">{c["body"]}</div>'
            f'<div class="ft"><span>Z50II Field Cards</span><span>{DECKS[d-1]}</span></div></article>')


def make_icons(app):
    from PIL import Image, ImageDraw
    def icon(size, pad):
        im = Image.new("RGB", (size, size), "#1c6b74"); d = ImageDraw.Draw(im)
        u = size * (1 - 2 * pad) / 100; o = size * pad
        def r(x0, y0, x1, y1, rad, fill): d.rounded_rectangle([o + x0 * u, o + y0 * u, o + x1 * u, o + y1 * u], radius=rad * u, fill=fill)
        r(36, 20, 64, 34, 4, "#ffffff"); r(12, 28, 88, 80, 9, "#ffffff")
        for rad, fill in ((19, "#1c6b74"), (12, "#ffffff"), (6, "#c9731d")):
            d.ellipse([o + (50 - rad) * u, o + (54 - rad) * u, o + (50 + rad) * u, o + (54 + rad) * u], fill=fill)
        return im
    icon(192, 0.06).save(app / "icon-192.png"); icon(512, 0.06).save(app / "icon-512.png"); icon(512, 0.2).save(app / "icon-maskable.png")


def main():
    cards = [card_html(i + 1, c) for i, c in enumerate(CARDS)]
    (OUT / "print.html").write_text(
        '<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><title>Z50II Field Cards</title>'
        f'<style>{TOKENS}{SHARED}{PRINT_CSS}</style></head><body>{"".join(cards)}</body></html>')

    index = []
    for d, name in enumerate(DECKS, 1):
        items = "".join(f'<li><a href="#card-{i+1:02d}"><span>{i+1:02d}</span>{c["title"]}</a></li>'
                        for i, c in enumerate(CARDS) if c["deck"] == d)
        index.append(f'<section class="decklist d{d}"><h2><i></i>{name}</h2><ol>{items}</ol></section>')
    (OUT / "phone.html").write_text(
        '<title>Z50II Field Cards</title><meta name="claude:viewport-fit-sides" content="cover">' + FONTS +
        f'<style>{TOKENS}{PHONE_CSS}{SHARED}</style>'
        '<div class="wrap"><main id="index"><header><h1>Z50II Field Cards</h1>'
        f'<p>{len(CARDS)} reference cards for the Nikon Z50II. Tap a card, then swipe between them.</p></header>'
        + "".join(index) + '</main>'
        '<div id="viewer" hidden><nav id="nav"><a href="#index">All cards</a>'
        '<span class="pn"><a id="prev" href="#index" aria-label="Previous card">&larr;</a>'
        '<a id="next" href="#index" aria-label="Next card">&rarr;</a></span></nav>'
        + "".join(cards) + '</div></div>'
        f'<script>{PHONE_JS}</script>')
    # Installable offline app (PWA): app/index.html + manifest + service worker + icons.
    import hashlib
    app = OUT / "app"; app.mkdir(exist_ok=True)
    body = ('<div class="wrap"><main id="index"><header><h1>Z50II Field Cards</h1>'
            f'<p>{len(CARDS)} reference cards for the Nikon Z50II. Tap a card, then swipe between them.</p></header>'
            + "".join(index) + '</main>'
            '<div id="viewer" hidden><nav id="nav"><a href="#index">All cards</a>'
            '<span class="pn"><a id="prev" href="#index" aria-label="Previous card">&larr;</a>'
            '<a id="next" href="#index" aria-label="Next card">&rarr;</a></span></nav>'
            + "".join(cards) + '</div></div>')
    css = (TOKENS + PHONE_CSS + SHARED).replace('"Space Grotesk","Inter",system-ui', 'system-ui').replace('"Inter",system-ui', 'system-ui')
    html = ('<!doctype html><html lang="en-GB"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
            '<title>Z50II Field Cards</title><meta name="theme-color" content="#1c6b74">'
            '<meta name="robots" content="noindex">'
            '<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png">'
            '<link rel="apple-touch-icon" href="icon-192.png">'
            f'<style>html{{color-scheme:light}}:root{{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}'
            f'body{{margin:0}}[hidden]{{display:none!important}}{css}</style></head><body>{body}'
            f'<script>{PHONE_JS}</script>'
            '<script>if("serviceWorker" in navigator)navigator.serviceWorker.register("sw.js");</script></body></html>')
    (app / "index.html").write_text(html)
    (app / "manifest.webmanifest").write_text(
        '{"name":"Z50II Field Cards","short_name":"Z50II Cards","start_url":"./","scope":"./","display":"standalone",'
        '"background_color":"#f2f4f6","theme_color":"#1c6b74","icons":['
        '{"src":"icon-192.png","sizes":"192x192","type":"image/png"},'
        '{"src":"icon-512.png","sizes":"512x512","type":"image/png"},'
        '{"src":"icon-maskable.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]}')
    ver = hashlib.sha1(html.encode()).hexdigest()[:10]
    (app / "sw.js").write_text(
        f'const C="z50ii-{ver}",F=["./","index.html","manifest.webmanifest","icon-192.png","icon-512.png","icon-maskable.png"];\n'
        'self.addEventListener("install",e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(F)))});\n'
        'self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n!==C).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));\n'
        'self.addEventListener("fetch",e=>{if(e.request.method!=="GET")return;'
        'e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(r=>r||fetch(e.request)))});\n')
    (app / ".nojekyll").write_text("")
    make_icons(app)
    print(len(CARDS), "cards")


if __name__ == "__main__":
    main()
