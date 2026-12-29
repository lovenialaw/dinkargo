# Pages: content taken only from the old dinkargo.terapages.com site.
import os
BUILD_DIR = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(BUILD_DIR, 'head.py')).read())
exec(open(os.path.join(BUILD_DIR, 'icons.py')).read())

# ---------- layout ----------
NAV = [
 ('index.html', 'Home', None),
 ('about.html', 'About', [('about.html', 'About us'), ('items.html', 'Purchased items'), ('flow.html', 'Flow chart of process'),
                          ('ferrous.html', 'Ferrous metals'), ('non-ferrous.html', 'Non-ferrous metals'),
                          ('paper.html', 'Recycle paper'), ('plastic.html', 'Recycle plastic & glass bottle')]),
 ('galleries.html', 'Galleries', None),
 ('facilities.html', 'Machinery & facilities', None),
 ('career.html', 'Career', None),
 ('contact.html', 'Contact', None),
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

FOOT = f'''<footer class="foot2"><div class="wrap fgrid">
 <div><a class="logo" href="index.html">{'<img src="logo.png" alt="Dinkargo" width="97" height="48">'}<span>Dinkargo Recycle</span></a><p>Contribution to the world environment.</p></div>
 <div><h3>We recycle</h3><a href="ferrous.html">Ferrous metals</a><a href="non-ferrous.html">Non-ferrous metals</a><a href="paper.html">Paper</a><a href="plastic.html">Plastic & glass bottle</a></div>
 <div><h3>Company</h3><a href="about.html">About us</a><a href="items.html">Purchased items</a><a href="galleries.html">Galleries</a><a href="career.html">Career</a></div>
 <div><h3>Head office</h3><p>{icon('pin','fi')}14th Miles, Kuching-Serian Road, 93250 Kuching</p><p>{icon('phone','fi')}082-618 257</p><p>{icon('mail','fi')}dinkargo@yahoo.com</p></div>
</div><div class="fbar"><div class="wrap">© <span id="yr"></span> Dinkargo Recycle Sdn. Bhd. All rights reserved.</div></div></footer>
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
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;500;600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
</head>
<body>
<div class="top"><div class="wrap">
 <a class="logo" href="index.html">{LOGO}<span>Dinkargo Recycle<small>Sdn. Bhd. · Kuching, Sarawak</small></span></a>
 <div class="tbadge">{icon('shield')}<span><b>152 approved items</b>KDN Bukit Aman</span></div>
 <a class="tcall" href="tel:+6082618257">{icon('phone')}<span><small>Call us</small><b>082-618 257</b></span></a>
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

HDR = {'Welcome to Dinkargo': 'facilities_8.jpg', 'List of purchased items': 'activities_1.jpg', 'Flow chart of process': 'facilities_18.jpg',
       'Types of ferrous metal': 'ferrous_7.jpg', 'Non-ferrous items': 'activities_10.jpg', 'Recycle paper': 'paper_11.jpg',
       'Recycle plastic & glass bottle': 'plastic_2.jpg', 'Our business activities': 'activities_3.jpg', 'Machineries & facilities': 'facilities_2.jpg',
       'Career with Dinkargo': 'activities_13.jpg', 'Contacts': 'facilities_19.jpg'}
def ph(crumb, h1, art=None):
    c = ' / '.join(f'<a href="{h}">{E(l)}</a>' if h else E(l) for h, l in crumb)
    return f'<section class="ph" style="--img:url(img/{HDR[h1]})"><div class="wrap"><div><div class="crumb">{c}</div><h1>{E(h1)}</h1></div></div></section>'

def pic(f, alt, cls='pic'):
    return f'<img class="{cls}" src="img/{f}" alt="{E(alt)}" loading="lazy">'
def zoom(f, alt):
    return f'<button class="zoom" data-src="img/{f}" aria-label="View larger: {E(alt)}">{pic(f, alt)}</button>'
def ptiles(items):
    return '<div class="tiles">' + ''.join(f'<figure class="tile">{zoom(f, h)}<figcaption class="in"><h3>{E(h)}</h3></figcaption></figure>' for f, h in items) + '</div>'
def proc(groups, pre):
    return ''.join(f'<section class="proc"><h2>{E(h)}</h2><div class="pgrid">' + ''.join(zoom(f"{pre}_{n}.jpg", h) for n in ns) + '</div></section>' for h, ns in groups)
def tiles(items):
    return '<div class="tiles">' + ''.join(
        f'<article class="tile">{scene(k)}<div class="in"><h3>{E(h)}</h3></div></article>' for k, h in items) + '</div>'

MATS = [('ferrous.html', 'ferrous_1.jpg', 'Ferrous metals'), ('non-ferrous.html', 'non_8.jpg', 'Non-ferrous metals'),
        ('paper.html', 'paper_11.jpg', 'Paper'), ('plastic.html', 'plastic_3.jpg', 'Recycle plastic & glass bottle')]
def mat_cards(items):
    return '<div class="cards">' + ''.join(
        f'<a href="{h}"><article class="mat">{pic(k, t)}<div class="in"><h3>{E(t)}</h3></div></article></a>' for h, k, t in items) + '</div>'

# ================= Home =================
SERV = [('iron', 'Ferrous metals', 'Scrap iron, heavy melting scrap, steel wires and cast iron.', 'ferrous.html'),
        ('recycle', 'Non-ferrous metals', 'Aluminium, copper, brass, lead and stainless steel.', 'non-ferrous.html'),
        ('paper', 'Paper', 'Old corrugated carton, old newspaper, mixed and white paper.', 'paper.html'),
        ('bottle', 'Plastic & glass bottle', 'PET and HDPE plastics, and all types of bottle.', 'plastic.html'),
        ('cable', 'Copper & cables', 'Bare copper, PVC and PE cables, enamel copper and pipes.', 'items.html'),
        ('chip', 'Electronic waste', 'Electronic scraps, computer scraps and soldering waste.', 'items.html'),
        ('gear', 'Used machinery', 'Used machinery, engine boxes, transformers and scrap bars.', 'items.html'),
        ('bin', 'Disposal solutions', 'Total waste management, with disposal solutions as requested.', 'contact.html')]
serv = ''.join(f'<a class="svc" href="{h}">{icon(i, "sic")}<h3>{E(t)}</h3><p>{E(d)}</p></a>' for i, t, d, h in SERV)
WHY = [('shield', 'Approved by KDN Bukit Aman'), ('scale', 'Certified scales, weighed in front of you'), ('tag', 'Prices available before any transaction'),
       ('boxes', 'Any form, any quantity'), ('truck', 'Our own machinery and fleet'), ('recycle', 'Total waste management')]
why = ''.join(f'<li>{icon(i)}<span>{E(t)}</span></li>' for i, t in WHY)
STEPS = [('Bring your scrap', 'Bring your recyclable materials to our centres.'), ('Weigh it', 'Certified scales weigh every material in your presence.'),
         ('Know the price', 'Our prices are available before any transaction.'), ('Change it to cash', 'Divert waste and change it to cash.')]
steps = ''.join(f'<li><b>{n}</b><h3>{E(h)}</h3><p>{E(t)}</p></li>' for n, (h, t) in enumerate(STEPS, 1))
locs = ''.join(f'<li>{icon("pin")}<span><b>{E(h)}</b>{E(p)}</span></li>' for t, h, a_, e, p, f in OFFICES)
page('index.html', 'Dinkargo Recycle', 'Home page of Dinkargo Recycle, a scrap recycling company in Kuching, Sarawak. It shows what the company recycles as icon cards, why to choose it, how selling scrap works, photos of its work, its three yards and a message form, in Dinkargo green.', f'''
<section class="hero2" style="--img:url(img/activities_1.jpg)"><div class="wrap">
 <h1>Reduce, reuse, refill <span>& recycle</span></h1>
 <p>Dinkargo Recycle buys and recycles ferrous and non-ferrous metals, plastics, papers and glass bottles. Bring your recyclable materials to our centres in Kuching.</p>
 <div class="btns"><a class="cta" href="contact.html">Contact us</a><a class="ghost" href="items.html">See the 152 items we buy</a></div>
</div></section>
<section class="trust"><div class="wrap">
 <div>{icon('shield')}<span>Approved by<b>KDN Bukit Aman</b></span></div>
 <div>{icon('calendar')}<span>Recycling<b>since 1991</b></span></div>
 <div>{icon('scale')}<span>Certified<b>weighing scales</b></span></div>
 <div>{icon('pin')}<span>Three yards<b>across Kuching</b></span></div>
</div></section>
<section class="band"><div class="wrap">
 <div class="shead"><h2>We recycle</h2><p>We are a total waste management service company. We currently purchase 152 waste and scrap items.</p></div>
 <div class="svcs">{serv}</div>
</div></section>
<section class="whyb"><div class="wrap whyg">
 <div><h2>Why choose Dinkargo</h2><ul class="why">{why}</ul></div>
 <figure class="whyp">{pic('facilities_2.jpg', 'Excavator with electromagnet at the Dinkargo yard')}<figcaption><b>Since</b><span>1991</span></figcaption></figure>
</div></section>
<section class="band"><div class="wrap trio">
 <article class="card3">
  <h3>Our business activities</h3>
  <div class="duo">{pic('activities_10.jpg', 'Waste aluminium after hard press')}{pic('activities_3.jpg', 'Export containers')}</div>
  <a class="cta" href="galleries.html">View galleries</a>
 </article>
 <article class="card3 qcard">
  {icon('quote', 'qic')}
  <blockquote>Recycle waste items today for a better and healthier tomorrow.</blockquote>
  <div class="who">{pic('about.jpg', 'Mr. Dennis Law', 'av')}<span><b>Mr. Dennis Law</b>Dinkargo Recycle</span></div>
 </article>
 <article class="card3">
  <h3>Our locations</h3>
  <ul class="locs">{locs}</ul>
  <a class="more" href="contact.html">All contact details</a>
 </article>
</div></section>
<section class="enq"><div class="wrap enqg">
 <form id="f" novalidate class="eform">
  <h2>Feel free to send us a message.</h2>
  <label>Name<input id="name" name="name" autocomplete="name" required></label>
  <label>Email<input id="email" name="email" type="email" autocomplete="email" required></label>
  <label class="full">Subject<input id="subject" name="subject"></label>
  <label class="full">Message<textarea id="message" name="message" required></textarea></label>
  <button class="cta full" type="submit">Send</button>
  <p id="sent" role="status" class="full"></p>
 </form>
 <div class="eimg" style="--img:url(img/activities_13.jpg)">
  <ul class="echeck">
   <li>{icon('check')}Any form, any quantity</li>
   <li>{icon('check')}Weighed in front of you</li>
   <li>{icon('check')}Prices before any transaction</li>
   <li>{icon('check')}Disposal solutions as requested</li>
  </ul>
 </div>
</div></section>
<section class="band"><div class="wrap">
 <div class="shead"><h2>How it works</h2></div>
 <ol class="hsteps">{steps}</ol>
</div></section>''', extra_js=open(B + 'hot.js').read())

# ================= About =================
WASTE = [("Waste paper", "8,000 metric tonnes"), ("Scrap iron", "1,880 metric tonnes"), ("Scrap", "1,000 metric tonnes"),
         ("Used battery", "350,000 metric tonnes"), ("Plastic scrap", "150,000 metric tonnes"), ("Used glass bottle", "1,000,000 pieces")]
page('about.html', 'About Dinkargo', "About page for Dinkargo Recycle in Kuching, Sarawak: the founder's welcome, the birth of the company, its nature of business, slogan, motto, vision, objective and policy, its client buyers and the waste it collected in 2012.", ph([('index.html', 'Home'), (None, 'About us')], 'Welcome to Dinkargo', pic('about2.jpg', 'Dinkargo yard', 'hp')) + f'''
<section class="band"><div class="wrap welcome">
 {pic('about.jpg', 'Mr. Dennis Law')}
 <blockquote>
  <p>Do you imagine how many tons of waste are being recovered every day out of households, commercial and industrial premises alone? What could be done to minimise them? Recycling is the only way of reusing and reducing waste materials. Some scrap is non-biodegradable and seriously harms our environment. Recycle those scrap materials at a scrap centre and you can gain some value from them. Besides that, it is also a great way of saving costs.</p>
  <p>Bring your recyclable materials to our centres. Our company has extensive experience in trading. You will not only divert waste but also change it to cash.</p>
  <p><b>"Recycle waste items today for a better and healthier tomorrow."</b></p>
  <footer>Mr. Dennis Law</footer>
 </blockquote>
</div></section>
<section class="band alt"><div class="wrap two">
 <div>
  <h2>Birth of Dinkargo Recycle Sdn Bhd</h2>
  <p>Dinkargo Recycle Sdn Bhd was formerly known as Dinkargo. It was first born in 1991 in the car porch at No. 13, Jalan Tan Sri Datuk William Tan, Kuching, with a capital of RM 250. Since then, we have grown to be a leading collector of various wastes, including ferrous and non-ferrous metals. Over the years, we have acquired many new machines and facilities to upgrade our services and improve our quality and delivery schedule.</p>
  <p>A couple of years later we moved to our own residence at Lot 977, Resettlement Area, Desa Wira, Batu Kawa, Kuching. The business then expanded tremendously, and we rented a small factory at Jalan Stapok, Batu Kawa, equipped with complete machinery. During these years, Dinkargo Recycle Sdn Bhd was incorporated under the Malaysia Company Act 1965 on 16 November 2000.</p>
 </div>
 <div>
  <h2>Nature of business</h2>
  <p>We are a total waste management service company. We currently purchase 152 waste and scrap items approved by Kementerian Keselamatan Dalam Negeri, Bukit Aman. We also provide disposal solutions as requested.</p>
  <p>Our principal activities are the collection, trading and recycling of all grades of ferrous and non-ferrous metals, industrial scrap and electronic waste, plastics, papers, glass bottles and used machinery. We will buy scrap metals in any form, and the quantity does not matter, as we have certified scales to determine the weight of any material in the presence of our customers.</p>
  <p>All our prices are available before any transaction, and we believe that fairness has got us where we are today, as one of the fittest and fairest scrap trading merchants in the industry.</p>
 </div>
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
 <h2>Company client: buyers</h2>
 <div class="scroll"><table><thead><tr><th>Clients</th><th>Location</th><th>Items</th></tr></thead><tbody>
 {''.join(f'<tr><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>' for a, b, c in BUYERS)}
 </tbody></table></div>
</div></section>
<section class="band"><div class="wrap">
 <h2>Total waste collected with separate items</h2>
 <div class="scroll"><table><thead><tr><th>Year 2012 waste items</th><th>Total waste collected</th></tr></thead><tbody>
 {''.join(f'<tr><td>{E(a)}</td><td>{E(b)}</td></tr>' for a, b in WASTE)}
 </tbody></table></div>
</div></section>''')

# ================= Purchased items =================
rows = ''.join(f'<tr><td class="n">{x["no"]}</td><td>{E(x["serial"])}</td><td>{E(x["name"])}</td><td>{E(x["code"])}</td></tr>' for x in ITEMS)
page('items.html', 'Purchased items', 'The list of 152 waste and scrap items purchased by Dinkargo Recycle, with serial numbers and coding numbers, and a search box.', ph([('index.html', 'Home'), ('about.html', 'About'), (None, 'Purchased items')], 'List of purchased items', pic('facilities_12.jpg', 'Weighing scale', 'hp')) + f'''
<section class="band"><div class="wrap">
 <div class="tools">
  <input id="q" type="search" placeholder="Search, for example copper or A0100" aria-label="Search items">
  <span id="count" role="status">152 items</span>
 </div>
 <div class="scroll"><table id="items"><thead><tr><th>No.</th><th>Serial no.</th><th>Name of items</th><th>Coding no.</th></tr></thead><tbody>{rows}</tbody></table></div>
</div></section>''')

# ================= Flow chart =================
FLOWMATS = [('non-ferrous.html', 'non_8.jpg', 'Non-ferrous'), ('ferrous.html', 'ferrous_1.jpg', 'Ferrous'), ('paper.html', 'paper_11.jpg', 'Paper'), ('plastic.html', 'plastic_3.jpg', 'Plastic')]
page('flow.html', 'Flow chart of process', 'The flow chart of process for Dinkargo Recycle, linking to the process pages for non-ferrous metals, ferrous metals, paper and plastic.', ph([('index.html', 'Home'), ('about.html', 'About'), (None, 'Flow chart of process')], 'Flow chart of process', pic('facilities_4.jpg', 'Press machine', 'hp')) + f'''
<section class="band"><div class="wrap">
 {mat_cards(FLOWMATS)}
</div></section>''')

# ================= Material pages =================
def mat_page(file, title, h1, art, pre, groups):
    page(file, title, f'Dinkargo Recycle\'s {title.lower()} page, with photos of each stage of the process.', ph([('index.html', 'Home'), ('about.html', 'About'), (None, title)], h1, pic(art, title, 'hp')) + f'''
<section class="band"><div class="wrap">
 {proc(groups, pre)}
</div></section>''')

mat_page('ferrous.html', 'Ferrous metals', 'Types of ferrous metal', 'ferrous_1.jpg', 'ferrous',
         [('Scrap iron process (1)', [1, 2, 3]), ('Scrap iron process (2)', [4, 5, 6]), ('Scrap iron process (3)', [7, 8, 9])])
mat_page('non-ferrous.html', 'Non-ferrous metals', 'Non-ferrous items', 'non_8.jpg', 'non',
         [('Used battery process', [1, 3, 2]), ('Stainless steel 304 process', [4, 5, 6]), ('Aluminium can process', [7, 8, 9])])
mat_page('paper.html', 'Recycle paper', 'Recycle paper', 'paper_11.jpg', 'paper',
         [('Old corrugated carton process', [1, 2, 3]), ('Old newspaper process', [10, 11, 12]), ('Mix paper process', [4, 5, 6]), ('Black & white paper process', [7, 8, 9])])
mat_page('plastic.html', 'Recycle plastic & glass bottle', 'Recycle plastic & glass bottle', 'plastic_3.jpg', 'plastic',
         [('Plastic process: PET', [1, 2, 3]), ('Plastic process: HDPE', [4, 5, 6])])

# ================= Galleries =================
GN = [1, 3, 19, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 20]
GAL = [('nf', 'Blocks of aluminium ready for export'), ('ctr', 'Export containers'), ('cu', 'Copper with PVC process'), ('ctr', 'Finished loading aluminium in container'),
       ('cu', 'Finished packaging of copper'), ('pa', 'Loading waste newspaper'), ('cut', 'Manual cutting process by oxygen'), ('nf', 'Aluminium wire into bundle'),
       ('press', 'Waste aluminium after hard press'), ('nf', 'Waste aluminium ready for container'), ('truck', 'Waste item received from factory'), ('ctr', 'Newspaper loading in container'),
       ('pa', 'Newspaper from customer'), ('pa', 'Sorting paper process'), ('pa', 'Old corrugated carton final progress'), ('press', 'Compacting OCC into bundle'),
       ('can', 'Compacting aluminium can into block'), ('bat', 'Loading batteries in progress')]
page('galleries.html', 'Galleries', "A gallery of Dinkargo Recycle's business activities in Kuching: baling paper, pressing aluminium, copper with PVC, loading batteries and export containers.", ph([('index.html', 'Home'), (None, 'Galleries')], 'Our business activities', pic('activities_3.jpg', 'Export containers', 'hp')) + f'''
<section class="band"><div class="wrap">
 {ptiles([(f'activities_{n}.jpg', h) for n, (k, h) in zip(GN, GAL)])}
</div></section>''')

# ================= Machinery & facilities =================
FLEET = [("Machineries / facilities", [("Crocodile cutter", 3), ("Blade press machines", 3), ("Cable breaker", 3), ("Generator set", 5), ("Hard press machine", 5), ("Stand press machine", 8)]),
         ("Mobile / vehicle", [("Mobile lorry crane", 1), ("Excavator-magnet", 2), ("Lorry (roll on roll off)", 4), ("Cargo truck", 5), ("Forklift", 10)]),
         ("Scales", [("500 kg mobile scale", 2), ("Weighing bridge", 3), ("Electronic scale", 8)])]
fleet = ''.join(f'<section><h3>{E(h)}</h3><div class="row"><span class="k">Item</span><span class="k">Unit/set</span></div>' + ''.join(f'<div class="row"><span>{E(n)}</span><i>{c}</i></div>' for n, c in r) + '</section>' for h, r in FLEET)
FN = [1,2,3,4,6,7,8,9,10,11,12,13,14,16,17,18,19,20,23,22,21]
EQ = [('exc', 'Electromagnet excavator'), ('exc', 'Excavator with electromagnet'), ('fork', 'Forklift'), ('press', 'Stand press machine'), ('truck', 'Waste collection transport'),
      ('truck', 'Roll on roll off'), ('scale', 'Weighing scale - 50 ton'), ('scale', "3 ton 5' x 10'"), ('scale', "Weighing scale 5' x 5'"), ('scale', '50 ton platform'),
      ('scale', '100 kg'), ('scale', 'Weighing scale - 500 kg'), ('cut', 'Cutting machine (model JIG400Q)'), ('press', 'Soft press machine - 60 ton'), ('press', 'Hard press machine'),
      ('wash', 'Bottle washing machine'), ('scale', 'Weighing scale - 30 ton'), ('cut', 'Crocodile cutter'), ('fork', 'Forklift'), ('press', 'Hard press machine'), ('press', 'Soft press machine - 120 ton')]
page('facilities.html', 'Machinery and facilities', 'The machineries, facilities, vehicles and scales of Dinkargo Recycle, with units and sets, and a gallery of the equipment.', ph([('index.html', 'Home'), (None, 'Machinery & facilities')], 'Machineries & facilities', pic('facilities_7.jpg', 'Roll on roll off lorry', 'hp')) + f'''
<section class="band"><div class="wrap">
 <div class="fleet" style="margin-top:0">{fleet}</div>
</div></section>
<section class="band alt"><div class="wrap">
 {ptiles([(f'facilities_{n}.jpg', h) for n, (k, h) in zip(FN, EQ)])}
</div></section>''')

# ================= Career =================
JOBS = [("Admin / admin cum account assistant", "Batu Kawa branch", ["Female with at least 1 year working experience.", "Possess at least SPM or Diploma in Accounting or equivalent.", "Working experience in a related field is an advantage.", "Ability to handle a PC, particularly UBS Accounting and Microsoft Office.", "Self-dependent, good analytical skills and able to work with minimum supervision."]),
        ("Lorry driver", "14th Mile HQ / Batu Kawa branch", ["Possess driving licence class D and GDL.", "Willing to work overtime, good attitude and knows lorry maintenance.", "Benefits provided, such as trip incentives.", "3 ton and above."]),
        ("Excavator", "14th Mile HQ", ["At least 1 year experience.", "Mature and reliable."]),
        ("General worker", "14th Mile HQ / Batu Kawa branch", [])]
jobs = ''.join(f'<div class="jrow"><div><h3>{E(h)}</h3><div class="where">{E(w)}</div></div><div>' + (('<ul>' + ''.join(f'<li>{E(x)}</li>' for x in l) + '</ul>') if l else '') + '</div></div>' for h, w, l in JOBS)
page('career.html', 'Career at Dinkargo', 'Immediate vacancies at Dinkargo Recycle: admin cum account assistant, lorry driver, excavator and general worker, and how to apply.', ph([('index.html', 'Home'), (None, 'Career')], 'Career with Dinkargo', pic('facilities_3.jpg', 'Forklift', 'hp')) + f'''
<section class="band"><div class="wrap">
 <h2>Immediate vacancies</h2>
 <div class="jlist">{jobs}</div>
 <p style="margin-top:28px" class="lead">All interested applicants may email your resume to dinkargo@yahoo.com or call 016-886 1257 for an interview appointment.</p>
</div></section>''')

# ================= Contact =================
offices = ''.join(f'<article class="office"><h3>{E(t)}</h3><p>{E(a)}</p><dl><dt>Enquiry</dt><dd>{E(e)}</dd><dt>Phone</dt><dd>{E(p)}</dd><dt>Fax</dt><dd>{E(f)}</dd></dl></article>' for t, h, a, e, p, f in OFFICES)
HOT = open(B + 'hot.js').read()
page('contact.html', 'Contact Dinkargo', 'Contact page for Dinkargo Recycle with the address, enquiry, phone and fax numbers of its head office and two branches in Kuching, Sarawak, and a message form.', ph([('index.html', 'Home'), (None, 'Contact')], 'Contacts', pic('facilities_6.jpg', 'Dinkargo lorries', 'hp')) + f'''
<section class="band dark"><div class="wrap">
 <div class="offices" style="margin-top:0">{offices}</div>
 <form id="f" novalidate>
  <h3 class="full" style="margin:0">Feel free to send us a message.</h3>
  <label>Name<input id="name" name="name" autocomplete="name" required></label>
  <label>Email<input id="email" name="email" type="email" autocomplete="email" required></label>
  <label class="full">Subject<input id="subject" name="subject"></label>
  <label class="full">Message<textarea id="message" name="message" required></textarea></label>
  <button class="cta" type="submit">Send</button>
  <p id="sent" role="status"></p>
 </form>
</div></section>''', extra_js=HOT)

open(OUT + 'site.css', 'w').write(css)
print('ok')
