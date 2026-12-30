# Pages: content taken only from the old dinkargo.terapages.com site.
import os
BUILD_DIR = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(BUILD_DIR, 'head.py')).read())
exec(open(os.path.join(BUILD_DIR, 'icons.py')).read())

# ---------- layout ----------
NAV = [
 ('index.html', 'Home', None),
 ('about.html', 'About', [('about.html', 'About us'), ('facilities.html', 'Machinery & facilities'), ('galleries.html', 'Galleries')]),
 ('items.html', 'Our process', [('items.html', 'All items we buy'), ('ferrous.html', 'Ferrous metals'), ('non-ferrous.html', 'Non-ferrous metals'),
                          ('paper.html', 'Paper'), ('plastic.html', 'Plastic & glass bottles')]),
 ('contact.html', 'Contact', None),
 ('career.html', 'Career', None),
]
AC = ' aria-current="page"'
def nav(cur):
    out = []
    for href, label, sub in NAV:
        if sub:
            on = ' on' if any(h == cur for h, _ in sub) else ''
            subs = ''.join(f'<a href="{h}"{AC if h == cur else ""}>{E(l)}</a>' for h, l in sub)
            out.append(f'<div class="dd{on}"><a href="{href}">{E(label)}</a><div class="sub">{subs}</div></div>')
        else:
            out.append(f'<a href="{href}"{AC if href == cur else ""}>{E(label)}</a>')
    return ''.join(out)

LOGO = '<img src="logo.png" alt="Dinkargo" width="97" height="48">'

from urllib.parse import quote_plus as _qp
GM0 = 'https://www.google.com/maps/search/?api=1&query=' + _qp(OFFICES[0][2])
FOOT = f'''<footer class="foot2"><div class="wrap fgrid">
 <div><a class="logo" href="index.html">{'<img src="logo.png" alt="Dinkargo" width="97" height="48">'}<span>Dinkargo Recycle</span></a></div>
 <div><h3>Our process</h3><a href="items.html">All items we buy</a><a href="ferrous.html">Ferrous metals</a><a href="non-ferrous.html">Non-ferrous metals</a><a href="paper.html">Paper</a><a href="plastic.html">Plastic & glass bottles</a></div>
 <div><h3>Company</h3><a href="about.html">About us</a><a href="facilities.html">Machinery & facilities</a><a href="galleries.html">Galleries</a><a href="contact.html">Contact</a><a href="career.html">Career</a></div>
 <div><h3>Head office</h3><p>{icon('pin','fi')}<a href="{GM0}" target="_blank" rel="noopener">14th Miles, Kuching-Serian Road, 93250 Kuching</a></p><p>{icon('phone','fi')}<a href="tel:+6082618257">082-618 257</a></p><p>{icon('mail','fi')}<a href="mailto:dinkargo@yahoo.com">dinkargo@yahoo.com</a></p></div>
</div><div class="fbar"><div class="wrap">© <span id="yr"></span> Dinkargo Recycle Sdn. Bhd. (532252-M). All rights reserved.</div></div></footer>
<div class="mbar"><a class="mcall" href="tel:+6082618257">{icon('phone')}Call 082-618 257</a><a class="mquote" href="contact.html">{icon('mail')}Contact us</a></div>'''

def page(file, title, search, body, extra_js=''):
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="{E(search)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
</head>
<body>
<div class="top"><div class="wrap">
 <a class="logo" href="index.html">{LOGO}<span>Dinkargo Recycle</span></a>
 <a class="tcall" href="tel:+6082618257">{icon('phone')}<b>082-618 257</b></a>
 <a class="cta tcta" href="contact.html">Contact us</a>
 <button id="menu" aria-expanded="false" aria-controls="nav" aria-label="Menu"><span></span><span></span><span></span></button>
</div></div>
<header><div class="wrap">
 <nav id="nav">{nav(file)}</nav>
</div></header>
<main>
{body}
</main>
{FOOT}
<script src="site.js"></script>
{extra_js}
</body>
</html>
'''
    open(OUT + file, 'w').write(doc)

HDR = {'About us': 'facilities_8.jpg', 'All items we buy': 'activities_1.jpg', 'Flow chart of process': 'facilities_18.jpg',
       'Ferrous metals': 'ferrous_7.jpg', 'Non-ferrous metals': 'activities_10.jpg', 'Paper': 'paper_11.jpg',
       'Plastic & glass bottles': 'plastic_2.jpg', 'Galleries': 'activities_3.jpg', 'Machinery & facilities': 'facilities_2.jpg',
       'Career': 'activities_13.jpg', 'Contact': 'facilities_19.jpg'}
def ph(crumb, h1, art=None):
    c = ' / '.join(f'<a href="{h}">{E(l)}</a>' if h else E(l) for h, l in crumb)
    return f'<section class="hero2" style="--img:url(img/{HDR[h1]})"><div class="wrap"><div class="crumb">{c}</div><h1>{E(h1)}</h1></div></section>'

from PIL import Image as _Im
_SZ = {}
def _size(f):
    if f not in _SZ:
        with _Im.open(os.path.join(OUT, 'img', f)) as im: _SZ[f] = im.size
    return _SZ[f]
def pic(f, alt, cls='pic'):
    w, h = _size(f)
    return f'<img class="{cls}" src="img/{f}" alt="{E(alt)}" width="{w}" height="{h}" loading="lazy">'
def zoom(f, alt):
    return f'<button class="zoom" data-src="img/{f}" aria-label="View larger: {E(alt)}">{pic(f, alt)}</button>'
def ptiles(items):
    return '<div class="tiles">' + ''.join(f'<figure class="tile">{zoom(f, h)}<figcaption class="in"><h3>{E(h)}</h3></figcaption></figure>' for f, h in items) + '</div>'
def proc(groups, pre):
    AR = f'<span class="parr" aria-hidden="true">{icon("arrow")}</span>'
    return ''.join(f'<section class="proc"><h2>{E(h)}</h2><ol class="pflow">' + AR.join(f'<li class="pstep rv" style="--d:{i*150}ms"><span class="pno">Step {i+1}</span>{zoom(f"{pre}_{n}.jpg", f"{h}, step {i+1}")}</li>' for i, n in enumerate(ns)) + '</ol></section>' for h, ns in groups)
def tiles(items):
    return '<div class="tiles">' + ''.join(
        f'<article class="tile">{scene(k)}<div class="in"><h3>{E(h)}</h3></div></article>' for k, h in items) + '</div>'

MATS = [('ferrous.html', 'ferrous_1.jpg', 'Ferrous metals'), ('non-ferrous.html', 'non_8.jpg', 'Non-ferrous metals'),
        ('paper.html', 'paper_11.jpg', 'Paper'), ('plastic.html', 'plastic_3.jpg', 'Plastic & glass bottles')]
def mat_cards(items):
    return '<div class="cards">' + ''.join(
        f'<a href="{h}"><article class="mat">{pic(k, t)}<div class="in"><h3>{E(t)}</h3></div></article></a>' for h, k, t in items) + '</div>'


# ---------- real-world links ----------
from urllib.parse import quote_plus
def gmap(q): return 'https://www.google.com/maps/search/?api=1&query=' + quote_plus(q)
def digits(n): return ''.join(c for c in n if c.isdigit())
def tel(n): return f'<a href="tel:+6{digits(n)}">{E(n)}</a>'
def wa(n): return f'<a class="wa" href="https://wa.me/6{digits(n)}" target="_blank" rel="noopener">{E(n)} <small>WhatsApp</small></a>'
def ext(url, label): return f'<a class="ext" href="{url}" target="_blank" rel="noopener">{E(label)}{icon("arrow", "ic xa")}</a>'
SKIP = {'sdn', 'bhd', 'berhad', '&', 'syarikat', 'm', 'industries'}
def mono(name, hue=None):
    w = [x for x in name.replace('(', '').replace(')', '').split() if x.lower().strip('.') not in SKIP]
    ini = ''.join(x[0] for x in w[:2]).upper()
    h = hue if hue is not None else sum(map(ord, name)) % 360
    return f'<span class="mono" style="--h:{h}" aria-hidden="true">{E(ini)}</span>'
# Yard positions (approximate lat, lon) for the schematic map
YARDS = [(1.385, 110.362), (1.610, 110.389), (1.518, 110.300)]
CITY = (1.558, 110.346)
SHORT = ['Head office, 14th Mile', 'Demak Laut', 'Batu Kawa']
def kmap():
    X = lambda lon: round((lon - 110.255) / 0.18 * 400)
    Y = lambda lat: round((1.655 - lat) / 0.30 * 560)
    cx, cy = X(CITY[1]), Y(CITY[0])
    pins = ''.join(f'<a href="{gmap(a)}" target="_blank" rel="noopener" class="mpin" style="--d:{i*0.7}s"><circle class="pr" cx="{X(lo)}" cy="{Y(la)}" r="11"/><circle cx="{X(lo)}" cy="{Y(la)}" r="11"/><text x="{X(lo) + (16 if X(lo) < 200 else -16)}" y="{Y(la) + 5}" text-anchor="{"start" if X(lo) < 200 else "end"}">{E(SHORT[i])}</text></a>'
                   for i, ((t, h, a, e, p_, f), (la, lo)) in enumerate(zip(OFFICES, YARDS)))
    road = f'M{cx} {cy} C{cx+10} {cy+80} {X(110.35)} {Y(1.47)} {X(YARDS[0][1])} {Y(YARDS[0][0])}'
    return f"""<figure class="kmap rv" style="--d:150ms"><svg viewBox="0 0 400 560" role="img" aria-label="Map of our three yards around Kuching">
 <defs><pattern id="g" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="rgba(255,255,255,.07)"/></pattern></defs>
 <rect width="400" height="560" fill="url(#g)"/>
 <path d="M0 {cy-30} C80 {cy-10} 150 {cy+20} {cx} {cy} S320 {cy-60} 400 {cy-120}" class="river"/>
 <path d="{road}" class="road"/><text x="{X(110.352)+8}" y="{Y(1.47)}" class="rl">Kuching-Serian Road</text>
 <circle cx="{cx}" cy="{cy}" r="6" class="city"/><text x="{cx+12}" y="{cy+5}" class="ct">Kuching city</text>
 {pins}
 <g class="n" transform="translate(360 40)"><path d="M0 -16 L7 6 L0 2 L-7 6Z"/><text y="22" text-anchor="middle">N</text></g>
</svg><figcaption>Approximate locations. Tap a pin for directions.</figcaption></figure>"""

# ================= Home =================
WORDS = ['scrap metal', 'paper', 'plastic', 'glass bottles']
rot = ''.join(f'<span{" class=on" if i == 0 else ""}>{E(w)}</span>' for i, w in enumerate(WORDS))
SLIDES = ['activities_1.jpg', 'facilities_2.jpg', 'activities_3.jpg']
slides = ''.join(f'<img src="img/{f}" alt="" width="1200" height="800"{" class=on" if i == 0 else ""}>' for i, f in enumerate(SLIDES))
MARQ = ['Ferrous', 'Non-ferrous', 'Copper', 'Aluminium', 'Stainless steel', 'Cardboard', 'Newspaper', 'PET bottles', 'HDPE', 'Glass bottles', 'E-waste', 'Used machinery']
marq = ''.join(f'<li>{icon("recycle")}{E(m)}</li>' for m in MARQ)
STATS = [(1991, '', 'Founded in Kuching', False), (152, '', 'Approved items', True), (3, '', 'Yards across Kuching', True), (55, '', 'Machines and vehicles', True)]
stats = ''.join(f'<div class="stat rv" style="--d:{i*90}ms"><b data-n="{n}" data-s="{sx}">{n if not c else 0}{sx}</b><span>{E(t)}</span></div>' for i, (n, sx, t, c) in enumerate(STATS))
BENTO = [('ferrous.html', 'ferrous_1.jpg', 'iron', 'Ferrous metals', 'big'),
         ('non-ferrous.html', 'non_7.jpg', 'recycle', 'Non-ferrous metals', ''),
         ('paper.html', 'paper_1.jpg', 'paper', 'Paper', ''),
         ('plastic.html', 'plastic_1.jpg', 'bottle', 'Plastic & glass', 'wide'),
         ('items.html', 'activities_10.jpg', 'cable', 'Copper & cables', 'wide'),
         ('items.html', 'facilities_4.jpg', 'gear', 'Used machinery', 'wide')]
bento = ''.join(f'<a class="bt rv {c}" href="{h}" style="--d:{i*70}ms"><img src="img/{f}" alt="" loading="lazy" width="1200" height="800"><span class="bi">{icon(ic)}</span><h3>{E(t)}</h3><span class="ba">{icon("arrow")}</span></a>' for i, (h, f, ic, t, c) in enumerate(BENTO))
STEPS = [('truck', 'Bring your scrap', 'Drop it at any of our three yards.'), ('scale', 'Weigh it', 'On certified scales, in front of you.'),
         ('tag', 'See the price', 'Know the price before you sell.'), ('cash', 'Get paid', 'Walk away with cash.')]
steps = ''.join(f'<li class="rv" style="--d:{i*120}ms"><span class="sn">{i+1:02d}</span>{icon(ic, "ic si")}<h3>{E(h)}</h3><p>{E(t)}</p></li>' for i, (ic, h, t) in enumerate(STEPS))
STRIP = ['activities_3.jpg', 'activities_4.jpg', 'activities_5.jpg', 'activities_7.jpg', 'activities_8.jpg', 'activities_9.jpg', 'activities_11.jpg', 'activities_12.jpg', 'activities_13.jpg']
strip = ''.join(f'<li><img src="img/{f}" alt="" loading="lazy" width="1200" height="800"></li>' for f in STRIP)
locs = ''.join(f'<li class="rv" style="--d:{i*90}ms">{icon("pin")}<span><b>{E(h)}</b><a href="{gmap(a_)}" target="_blank" rel="noopener" class="addr">{E(a_)}</a>{tel(p.split(" / ")[0])}</span></li>' for i, (t, h, a_, e, p, f) in enumerate(OFFICES))
page('index.html', 'Dinkargo Recycle', 'Home page of Dinkargo Recycle, a scrap recycling company in Kuching, Sarawak. A full-screen animated photo hero with a rotating headline, a moving strip of materials, counting stats, a photo grid of what the company recycles, a four-step process, a scrolling photo reel, a quote, the three yards and a message form, in Dinkargo green.', f"""
<section class="hx">
 <div class="hx-bg" aria-hidden="true">{slides}</div>
 <div class="wrap hx-in">
  <p class="eyebrow up" style="--d:0ms">Dealer, importer &amp; exporter of ferrous &amp; non-ferrous metals</p>
  <h1><span class="ln"><span class="up" style="--d:120ms">We turn</span></span><span class="ln rotw"><span class="up" style="--d:240ms"><span class="rot" aria-live="off">{rot}</span></span></span><span class="ln"><span class="up" style="--d:360ms">into <em>value.</em></span></span></h1>
  <p class="lead up" style="--d:480ms">Reduce, reuse, refill and recycle. Bring it in, see it weighed, get paid.</p>
  <div class="btns up" style="--d:600ms"><a class="cta" href="contact.html">Contact us {icon('arrow')}</a><a class="ghost" href="items.html">What we buy</a></div>
 </div>
 <div class="hx-ring" aria-hidden="true">{icon('recycle')}</div>
 <a class="hx-cue" href="#more" aria-label="Scroll down"><span></span></a>
</section>
<div class="marq" aria-hidden="true"><ul>{marq}{marq}</ul></div>
<section class="stats" id="more"><div class="wrap">{stats}</div></section>
<section class="band"><div class="wrap">
 <div class="sh rv"><p class="eyebrow">What we recycle</p><h2>Every material has a second life</h2></div>
 <div class="bento">{bento}</div>
</div></section>
<section class="process"><div class="wrap">
 <div class="sh rv"><p class="eyebrow">How it works</p><h2>Scrap to cash in four steps</h2></div>
 <ol class="flow4"><span class="fline" aria-hidden="true"><i></i></span>{steps}</ol>
</div></section>
<section class="reel" aria-label="Our work"><div class="wrap sh rv"><p class="eyebrow">Our work</p><h2>Inside the yard</h2><a class="more" href="galleries.html">View galleries {icon('arrow')}</a></div>
 <div class="rtrack"><ul>{strip}{strip}</ul></div>
</section>
<section class="qx" style="--img:url(img/facilities_8.jpg)"><div class="wrap rv">
 {icon('quote', 'ic qm')}
 <blockquote>Recycle waste items today for a better and healthier tomorrow.</blockquote>
 <p class="who"><img src="img/about.jpg" alt="" width="1200" height="800" class="av">Mr. Dennis Law</p>
</div></section>
<section class="band"><div class="wrap yards">
 <div class="rv"><p class="eyebrow">Find us</p><h2>Three yards across Kuching</h2><ul class="locs2">{locs}</ul><a class="cta" href="contact.html">All contact details {icon('arrow')}</a></div>
 {kmap()}
</div></section>
<section class="ctax"><div class="blob b1"></div><div class="blob b2"></div><div class="wrap rv">
 <h2>Got scrap? Let&rsquo;s talk.</h2>
 <form id="f" novalidate class="xform">
  <input id="name" name="name" autocomplete="name" required placeholder="Name" aria-label="Name">
  <input id="email" name="email" type="email" autocomplete="email" required placeholder="Email" aria-label="Email">
  <textarea id="message" name="message" required placeholder="What do you have?" aria-label="Message"></textarea>
  <button class="cta" type="submit">Send {icon('arrow')}</button>
  <p id="sent" role="status"></p>
 </form>
</div></section>""", extra_js=open(B + 'hot.js').read())

# ================= About =================
TL = [('1991', 'Started in a car porch', 'Dinkargo began at No. 13, Jalan Tan Sri Datuk William Tan, Kuching, with RM 250 of capital.'),
      ('Early years', 'Moved to Desa Wira', 'We moved to our own premises at Lot 977, Desa Wira, Batu Kawa.'),
      ('Growth', 'First factory', 'Business grew fast, and we rented a fully equipped factory at Jalan Stapok, Batu Kawa.'),
      ('2000', 'Incorporated', 'Became Dinkargo Recycle Sdn Bhd on 16 November 2000.'),
      ('Today', 'Three yards, 152 items', 'Three yards across Kuching, buying 152 items approved by KDN Bukit Aman.')]
tl = ''.join(f'<li class="rv" style="--d:{i*80}ms"><b>{E(y)}</b><h3>{E(h)}</h3><p>{E(t)}</p></li>' for i, (y, h, t) in enumerate(TL))
BOARD = ['Mdm. Ho Yen Nar', 'Mdm. Venny Soetanto', 'Mr. Amin Daniel Law Bin Abdullah', 'Mr. Nenting Law', 'Ms. Melia Law', 'Mr. Alexander Law Tong Fook']
board = ''.join(f'<li class="rv" style="--d:{i*60}ms"><span class="ini">{"".join(w[0] for w in n.replace("Mdm. ","").replace("Mr. ","").replace("Ms. ","").split()[:2])}</span><span><b>{E(n)}</b>Executive director</span></li>' for i, n in enumerate(BOARD))
LIC = [('shield', 'Police licences', 'Polis Diraja Malaysia', 'https://www.rmp.gov.my'),
       ('tag', 'Company trading licences', '', ''),
       ('briefcase', 'Ministry of Finance certificate', 'Kementerian Kewangan Malaysia', 'https://www.mof.gov.my'),
       ('factory', 'CIDB licence', 'Construction Industry Development Board Malaysia', 'https://www.cidb.gov.my'),
       ('check', 'UPKJ licence', 'Unit Pendaftaran Kontraktor dan Juruperunding, Sarawak', 'https://www.sarawak.gov.my/web/home/p_service_catalogue/595'),
       ('leaf', 'Certificates', 'Sijil Penghargaan and letter of appointment', '')]
LOGOS = {'Police licences': 'logo_pdrm.png', 'Ministry of Finance certificate': 'logo_mof.png', 'CIDB licence': 'logo_cidb.png'}
def licmark(t, ic):
    return f'<span class="lgo"><img src="img/{LOGOS[t]}" alt="" loading="lazy"></span>' if t in LOGOS else icon(ic)
lic = ''.join(f'<li class="rv" style="--d:{i*70}ms">{licmark(t, ic)}<b>{E(t)}</b>' + (f'<span>Licensed by {E(d)}</span>' if u else (f'<span>{E(d)}</span>' if d else '')) + (ext(u, 'Official website') if u else '') + '</li>' for i, (ic, t, d, u) in enumerate(LIC))
GROUP = [('Dinkargo', '30106', 'Lot 357, Kampung Stapok - Segedup, Jalan Batu Kawa, 93250 Kuching, Sarawak'),
         ('Dinkargo Recycle Sdn Bhd', '532252-M', 'Lot 915, Block 4, Sentah-Segu Land District, 14th Mile Jalan Kuching Serian, 93250 Kuching, Sarawak'),
         ('Pacific Vistary Cycle Berhad', '1028887-A', 'Lot 1243, Block 8, Demak Laut Industrial Park, 93050 Kuching, Sarawak'),
         ('Pacific Recycle Berhad', '637868-D', 'Lot 219, Jalan Sungai Pinang 5/7, Fasa 2, Pulau Indah Industrial Park, 42920 Port Klang, Selangor'),
         ('DNS Waste Management Sdn Bhd', '711320-K', 'Lot 881, Block 237 & 229, Batu Kitang Light Industrial, 93250 Kuching, Sarawak')]
grp = ''.join(f'<li class="rv" style="--d:{i*70}ms">{mono(n, 145)}<span><b>{E(n)}</b><small>{E(r)}</small><a class="addr" href="{gmap(c)}" target="_blank" rel="noopener">{icon("pin", "ic sm")}{E(c)}</a></span></li>' for i, (n, r, c) in enumerate(GROUP))
MATC = {'Paper': 'paper', 'Ferrous': 'iron', 'Non-ferrous': 'recycle', 'Glass bottle': 'bottle'}
BLOGO = {'GS Paper & Packaging Sdn Bhd': 'buyer_gspp.png', 'Kien San Metal Sdn Bhd': 'buyer_kiensan.png'}
def bmark(a):
    return f'<span class="blogo"><img src="img/{BLOGO[a]}" alt="{E(a)} logo" loading="lazy"></span>' if a in BLOGO else mono(a)
buyers = ''.join(f'<li class="rv" style="--d:{(i%5)*60}ms">{bmark(a)}<span><b>{E(a)}</b><small>{icon("pin", "ic sm")}{E(b)}</small><em>{icon(MATC[c], "ic sm")}{E(c)}</em></span></li>' for i, (a, b, c) in enumerate(BUYERS))
DN = f'<i class="fa" aria-hidden="true"></i>'
fchart = f"""<div class="fchart rv" role="img" aria-label="Flow chart: incoming material, then sorting or grading into non-ferrous, ferrous, paper, plastic and other waste. Metals, paper and plastic go to processing (bundle, pressing, cutting), packing (jumbo bag, bundle, block and etc) and delivery (steel mill, aluminium mill and etc). Other waste goes to scheduled or non-scheduled disposal, then land fill or recovery plant.">
 <div class="fb main" style="grid-area:in">In coming material</div>
 <div class="fv" style="grid-area:a1">{DN}</div>
 <div class="fb main" style="grid-area:so">Sorting or grading</div>
 <div class="fv" style="grid-area:a2">{DN}</div>
 <div class="fb m" style="grid-area:m1">Non-ferrous</div><div class="fb m" style="grid-area:m2">Ferrous</div><div class="fb m" style="grid-area:m3">Paper</div><div class="fb m" style="grid-area:m4">Plastic</div>
 <div class="fb m ow" style="grid-area:m5">Other waste</div>
 <div class="fv y" style="grid-area:y1">{DN}</div><div class="fv y" style="grid-area:y2">{DN}</div><div class="fv y" style="grid-area:y3">{DN}</div><div class="fv y" style="grid-area:y4">{DN}</div>
 <div class="fv long" style="grid-area:yl">{DN}</div>
 <div class="fb wide" style="grid-area:pr">Processing: bundle / pressing / cutting</div>
 <div class="fv" style="grid-area:a3">{DN}</div>
 <div class="fb wide" style="grid-area:pa">Packing: jumbo bag / bundle / block and etc</div>
 <div class="fv" style="grid-area:a4">{DN}</div>
 <div class="fb wide" style="grid-area:de">Deliver: steel mill, aluminium mill and etc</div>
 <div class="fb end" style="grid-area:lf">Land fill / recovery plant</div>
 <div class="fh2" style="grid-area:al" aria-hidden="true"><i></i></div>
 <div class="fb end" style="grid-area:sc">Scheduled or non-scheduled</div>
</div>"""
WASTE = [("Waste paper", "8,000 metric tonnes"), ("Scrap iron", "1,880 metric tonnes"), ("Scrap", "1,000 metric tonnes"),
         ("Used battery", "350,000 metric tonnes"), ("Plastic scrap", "150,000 metric tonnes"), ("Used glass bottle", "1,000,000 pieces")]
page('about.html', 'About Dinkargo', "About page for Dinkargo Recycle in Kuching, Sarawak: the founder's welcome, the birth of the company, its nature of business, slogan, motto, vision, objective and policy, its story as a timeline, what it does, its board of directors, licences, group of companies, client buyers and the waste it collected in 2012.", ph([('index.html', 'Home'), (None, 'About us')], 'About us', pic('about2.jpg', 'Dinkargo yard', 'hp')) + f'''
<section class="band"><div class="wrap welcome">
 {pic('about.jpg', 'Mr. Dennis Law')}
 <blockquote>
  <p>Do you imagine how many tons of waste are being recovered every day out of households, commercial and industrial premises alone? What could be done to minimise them? Recycling is the only way of reusing and reducing waste materials. Some scrap is non-biodegradable and seriously harms our environment. Recycle those scrap materials at a scrap centre and you can gain some value from them. Besides that, it is also a great way of saving costs.</p>
  <p>Bring your recyclable materials to our centres. Our company has extensive experience in trading. You will not only divert waste but also change it to cash.</p>
  <p><b>"Recycle waste items today for a better and healthier tomorrow."</b></p>
  <footer>Mr. Dennis Law</footer>
 </blockquote>
</div></section>
<section class="band alt"><div class="wrap">
 <div class="sh rv"><p class="eyebrow">Our story</p><h2>From a car porch to three yards</h2></div>
 <ol class="tline">{tl}</ol>
</div></section>
<section class="band"><div class="wrap two">
 <div class="rv">
  <p class="eyebrow">What we do</p>
  <h2>Total waste management</h2>
  <p>We collect, trade and recycle all grades of ferrous and non-ferrous metals, industrial scrap, electronic waste, plastics, paper, glass bottles and used machinery. We also provide disposal solutions on request.</p>
  <p>We buy scrap in any form and any quantity. Everything is weighed on certified scales in front of you, and our prices are available before any deal. Fairness got us where we are today.</p>
 </div>
 {pic('facilities_2.jpg', 'Excavator with electromagnet at the Dinkargo yard', 'pic rv rimg')}
</div></section>
<section class="band alt" id="process"><div class="wrap">
 <div class="sh rv"><p class="eyebrow">How we process</p><h2>Flow chart of process</h2></div>
 {fchart}
</div></section>
<section class="band"><div class="wrap">
 <dl class="vals">
  <dt>Slogan</dt><dd>Contribution to the world environment.</dd>
  <dt>Motto</dt><dd>Recycle today for a better and healthier tomorrow.</dd>
  <dt>Vision</dt><dd>Recycle used waste for cash and a clean environment.</dd>
  <dt>Objective</dt><dd>The government policy to reduce, reuse, refill and recycle is our objective and quality, as we see and realise that everyone has to be responsible in utilising our earth's resources.</dd>
  <dt>Policy</dt><dd>To provide quality services and contract agreements efficiently and effectively.</dd>
 </dl>

</div></section>
<section class="band alt"><div class="wrap">
 <div class="sh rv"><p class="eyebrow">Leadership</p><h2>Board of directors and management</h2></div>
 <div class="chair rv">{pic('about.jpg', 'Mr. Dennis Law Tong Hwa', 'av')}<span><b>Mr. Dennis Law Tong Hwa</b>Executive chairman</span></div>
 <ul class="board">{board}</ul>
</div></section>
<section class="band"><div class="wrap">
 <div class="sh rv"><p class="eyebrow">Licensed and certified</p><h2>Our licences</h2></div>
 <ul class="lic">{lic}</ul>
</div></section>
<section class="band alt"><div class="wrap">
 <div class="sh rv"><p class="eyebrow">Group of companies</p><h2>The Dinkargo group</h2></div>
 <div class="org rv"><div class="orgh"><b>Dinkargo</b><span>Subsidiaries</span></div><ul class="grp">{grp}</ul></div>
</div></section>
<section class="band"><div class="wrap">
 <div class="sh rv"><p class="eyebrow">Company client</p><h2>Our buyers</h2></div>
 <ul class="buyers">{buyers}</ul>
</div></section>
<section class="band alt"><div class="wrap">
 <div class="sh rv"><p class="eyebrow">Year 2012</p><h2>Total waste collected with separate items</h2></div>
 <ul class="bubbles">{''.join(f'<li class="rv" style="--d:{i*80}ms"><b>{E(b.split(" ")[0])}</b><small>{E(" ".join(b.split(" ")[1:]))}</small><span>{E(a)}</span></li>' for i, (a, b) in enumerate(WASTE))}</ul>
</div></section>''')

# ================= Purchased items =================
rows = ''.join(f'<tr><td class="n">{x["no"]}</td><td>{E(x["serial"])}</td><td>{E(x["name"])}</td><td>{E(x["code"])}</td></tr>' for x in ITEMS)
page('items.html', 'All items we buy', 'The list of 152 waste and scrap items purchased by Dinkargo Recycle, with serial numbers and coding numbers, and a search box.', ph([('index.html', 'Home'), ('items.html', 'Our process'), (None, 'All items we buy')], 'All items we buy', pic('facilities_12.jpg', 'Weighing scale', 'hp')) + f'''
<section class="band"><div class="wrap">
 <div class="tools">
  <input id="q" type="search" placeholder="Search items" aria-label="Search items">
  <span id="count" role="status">152 items</span>
 </div>
 <div class="scroll"><table id="items"><thead><tr><th>No.</th><th>Serial no.</th><th>Name of items</th><th>Coding no.</th></tr></thead><tbody>{rows}</tbody></table></div>
</div></section>''')

# ================= Old flow chart URL =================
open(OUT + 'flow.html', 'w').write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=about.html#process"><title>Moved</title><meta name="claude:search" content="Redirects to the process section of the About us page."></head><body><a href="about.html#process">How we process material</a></body></html>')

# ================= Material pages =================
def mat_page(file, title, h1, art, pre, groups):
    page(file, title, f'Dinkargo Recycle\'s {title.lower()} page, with photos of each stage of the process.', ph([('index.html', 'Home'), ('items.html', 'Our process'), (None, title)], h1, pic(art, title, 'hp')) + f'''
<section class="band"><div class="wrap">
 {proc(groups, pre)}
</div></section>''')

mat_page('ferrous.html', 'Ferrous metals', 'Ferrous metals', 'ferrous_1.jpg', 'ferrous',
         [('Scrap iron process (1)', [1, 2, 3]), ('Scrap iron process (2)', [4, 5, 6]), ('Scrap iron process (3)', [7, 8, 9])])
mat_page('non-ferrous.html', 'Non-ferrous metals', 'Non-ferrous metals', 'non_8.jpg', 'non',
         [('Used battery process', [1, 3, 2]), ('Stainless steel 304 process', [4, 5, 6]), ('Aluminium can process', [7, 8, 9])])
mat_page('paper.html', 'Paper', 'Paper', 'paper_11.jpg', 'paper',
         [('Old corrugated carton process', [1, 2, 3]), ('Old newspaper process', [10, 11, 12]), ('Mix paper process', [4, 5, 6]), ('Black & white paper process', [7, 8, 9])])
mat_page('plastic.html', 'Plastic & glass bottles', 'Plastic & glass bottles', 'plastic_3.jpg', 'plastic',
         [('Plastic process: PET', [1, 2, 3]), ('Plastic process: HDPE', [4, 5, 6])])

# ================= Galleries =================
GN = [1, 3, 19, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 20]
GAL = [('nf', 'Blocks of aluminium ready for export'), ('ctr', 'Export containers'), ('cu', 'Copper with PVC process'), ('ctr', 'Finished loading aluminium in container'),
       ('cu', 'Finished packaging of copper'), ('pa', 'Loading waste newspaper'), ('cut', 'Manual cutting process by oxygen'), ('nf', 'Aluminium wire into bundle'),
       ('press', 'Waste aluminium after hard press'), ('nf', 'Waste aluminium ready for container'), ('truck', 'Waste item received from factory'), ('ctr', 'Newspaper loading in container'),
       ('pa', 'Newspaper from customer'), ('pa', 'Sorting paper process'), ('pa', 'Old corrugated carton final progress'), ('press', 'Compacting OCC into bundle'),
       ('can', 'Compacting aluminium can into block'), ('bat', 'Loading batteries in progress')]
page('galleries.html', 'Galleries', "A gallery of Dinkargo Recycle's business activities in Kuching: baling paper, pressing aluminium, copper with PVC, loading batteries and export containers.", ph([('index.html', 'Home'), ('about.html', 'About'), (None, 'Galleries')], 'Galleries', pic('activities_3.jpg', 'Export containers', 'hp')) + f'''
<section class="band"><div class="wrap">
 <div class="sh rv"><p class="eyebrow">Business activities</p><h2>Our work</h2></div>
 {ptiles([(f'activities_{n}.jpg', h) for n, (k, h) in zip(GN, GAL)])}
</div></section>
<section class="band alt"><div class="wrap">
 <div class="sh rv"><p class="eyebrow">From our company profile</p><h2>Visits to our yard</h2></div>
 <div class="vgrid">{''.join(f'<div class="rv" style="--d:{(n%4)*60}ms">{zoom(f"visit_{n}.jpg", f"Visit to the Dinkargo yard, photo {n}")}</div>' for n in range(1, 43))}</div>
</div></section>''')

# ================= Machinery & facilities =================
FLEET = [("Machinery", "gear", [("Crocodile cutter", 4), ("Blade press machine", 3), ("Cable breaker", 2), ("Hard press machine", 5), ("Stand press machine", 9)]),
         ("Mobile and vehicles", "truck", [("Mobile lorry crane", 2), ("Excavator", 6), ("Lorry (roll on roll off)", 7), ("Cargo truck", 4), ("Forklift", 11), ("Panel van", 2)]),
         ("Scales", "scale", [("300 kg mobile scale", 2), ("500 kg mobile scale", 2), ("Weighing bridge", 3), ("Electronic scale", 8)])]
fleet = ''.join(f'<div class="fgrp rv" style="--d:{i*120}ms"><div class="fh">{icon(ic)}<h3>{E(h)}</h3><b class="ftot" data-n="{sum(c for _, c in r)}">{sum(c for _, c in r)}</b></div><ul>' + ''.join(f'<li><span>{E(n)}</span><b data-n="{c}">{c}</b></li>' for n, c in r) + '</ul></div>' for i, (h, ic, r) in enumerate(FLEET))
FN = [1,2,3,4,6,7,8,9,10,11,12,13,14,16,17,18,19,20,23,22,21]
EQ = [('exc', 'Electromagnet excavator'), ('exc', 'Excavator with electromagnet'), ('fork', 'Forklift'), ('press', 'Stand press machine'), ('truck', 'Waste collection transport'),
      ('truck', 'Roll on roll off'), ('scale', 'Weighing scale - 50 ton'), ('scale', "3 ton 5' x 10'"), ('scale', "Weighing scale 5' x 5'"), ('scale', '50 ton platform'),
      ('scale', '100 kg'), ('scale', 'Weighing scale - 500 kg'), ('cut', 'Cutting machine (model JIG400Q)'), ('press', 'Soft press machine - 60 ton'), ('press', 'Hard press machine'),
      ('wash', 'Bottle washing machine'), ('scale', 'Weighing scale - 30 ton'), ('cut', 'Crocodile cutter'), ('fork', 'Forklift'), ('press', 'Hard press machine'), ('press', 'Soft press machine - 120 ton')]
MACH = [('Crocodile cutter', [('mach_cutter.jpg', '')]), ('Blade press machine', [('mach_blade.jpg', '')]),
        ('Weighing scale', [('mach_s500.jpg', '500 kg'), ('mach_s5x5.jpg', "5' x 5'"), ('mach_s30.jpg', '30 ton'), ('mach_s50.jpg', '50 ton')]),
        ('Stand press machine', [('mach_p60.jpg', '60 ton'), ('mach_p120.jpg', '120 ton')]),
        ('Hard press machine', [('mach_hard1.jpg', ''), ('mach_hard2.jpg', '')])]
mach = ''.join(f'<div class="mgrp rv"><h3>{E(h)}</h3><div class="mrow">' + ''.join(f'<figure>{zoom(f, (h + " " + c).strip())}' + (f'<figcaption>{E(c)}</figcaption>' if c else '') + '</figure>' for f, c in ims) + '</div></div>' for h, ims in MACH)
page('facilities.html', 'Machinery and facilities', 'The machineries, facilities, vehicles and scales of Dinkargo Recycle, with units and sets, and a gallery of the equipment.', ph([('index.html', 'Home'), ('about.html', 'About'), (None, 'Machinery & facilities')], 'Machinery & facilities', pic('facilities_7.jpg', 'Roll on roll off lorry', 'hp')) + f'''
<section class="band"><div class="wrap">
 <div class="sh rv"><p class="eyebrow">Our equipment</p><h2>Built to handle any load</h2><p>Cutters, presses, a fleet of lorries and certified scales up to 50 tonnes, across our three yards.</p></div>
 <div class="fleet3">{fleet}</div>
</div></section>
<section class="band"><div class="wrap">
 <div class="sh rv"><p class="eyebrow">Machineries and facilities photos</p><h2>Our machines</h2></div>
 <div class="mach">{mach}</div>
</div></section>
<section class="band alt"><div class="wrap">
 {ptiles([(f'facilities_{n}.jpg', h) for n, (k, h) in zip(FN, EQ)])}
</div></section>''')

# ================= Career =================
JOBS = [("Admin / admin cum account assistant", "Batu Kawa branch", ["Female with at least 1 year working experience.", "Possess at least SPM or Diploma in Accounting or equivalent.", "Working experience in a related field is an advantage.", "Ability to handle a PC, particularly UBS Accounting and Microsoft Office.", "Self-dependent, good analytical skills and able to work with minimum supervision."]),
        ("Lorry driver", "14th Mile HQ / Batu Kawa branch", ["Possess driving licence class D and GDL.", "Willing to work overtime, good attitude and knows lorry maintenance.", "Benefits provided, such as trip incentives.", "3 ton and above."]),
        ("Excavator", "14th Mile HQ", ["At least 1 year experience.", "Mature and reliable."]),
        ("General worker", "14th Mile HQ / Batu Kawa branch", [])]
jobs = ''.join(f'<div class="jrow rv"><span class="jn">{i+1:02d}</span><div><h3>{E(h)}</h3><div class="where">{E(w)}</div></div><div>' + (('<ul>' + ''.join(f'<li>{E(x)}</li>' for x in l) + '</ul>') if l else '') + '</div></div>' for i, (h, w, l) in enumerate(JOBS))
page('career.html', 'Career at Dinkargo', 'Immediate vacancies at Dinkargo Recycle: admin cum account assistant, lorry driver, excavator and general worker, and how to apply.', ph([('index.html', 'Home'), (None, 'Career')], 'Career', pic('facilities_3.jpg', 'Forklift', 'hp')) + f'''
<section class="band"><div class="wrap">
 <h2>Immediate vacancies</h2>
 <div class="jlist">{jobs}</div>
 <p style="margin-top:28px" class="lead">All interested applicants may email your resume to dinkargo@yahoo.com or call 016-886 1257 for an interview appointment.</p>
</div></section>''')

# ================= Contact =================
def _enq(e):
    num, who = e.split(' (')
    return f'{wa(num)}<span class="who">{E(who.rstrip(")"))}</span>'
offices = ''.join(f'''<article class="office2 rv" style="--d:{i*100}ms">
 <div class="ophoto">{pic(f"loc_{i+1}.jpg", h + " yard", "lph")}<span class="onum">{i+1:02d}</span></div>
 <div class="obody"><div class="oh">{icon("pin")}<div><small>{E(t)}</small><h3>{E(h)}</h3></div></div>
 <p>{E(a)}</p>
 <a class="cta mapbtn" href="{gmap(a)}" target="_blank" rel="noopener">Open in Google Maps {icon("arrow")}</a>
 <dl><dt>Enquiry</dt><dd>{_enq(e)}</dd><dt>Phone</dt><dd>{" / ".join(tel(x if x.startswith("082") else "082-" + x) for x in p.split(" / "))}</dd><dt>Fax</dt><dd>{E(f)}</dd></dl></div>
</article>''' for i, (t, h, a, e, p, f) in enumerate(OFFICES))
HOT = open(B + 'hot.js').read()
page('contact.html', 'Contact Dinkargo', 'Contact page for Dinkargo Recycle with the address, enquiry, phone and fax numbers of its head office and two branches in Kuching, Sarawak, and a message form.', ph([('index.html', 'Home'), (None, 'Contact')], 'Contact', pic('facilities_6.jpg', 'Dinkargo lorries', 'hp')) + f'''
<section class="band"><div class="wrap">
 <div class="offices2">{offices}</div>
 <div class="cgrid">
  {kmap()}
  <div class="cmail rv">{icon('mail')}<div><small>Email</small><a href="mailto:dinkargo@yahoo.com">dinkargo@yahoo.com</a></div></div>
 <form id="f" novalidate>
  <h3 class="full" style="margin:0">Send us a message</h3>
  <label>Name<input id="name" name="name" autocomplete="name" required></label>
  <label>Email<input id="email" name="email" type="email" autocomplete="email" required></label>
  <label class="full">Subject<input id="subject" name="subject"></label>
  <label class="full">Message<textarea id="message" name="message" required></textarea></label>
  <button class="cta" type="submit">Send</button>
  <p id="sent" role="status"></p>
 </form>
 </div>
</div></section>''', extra_js=HOT)

open(OUT + 'site.css', 'w').write(css)
print('ok')
