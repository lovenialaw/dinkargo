import html, os, re, json
B = BUILD_DIR + '/'
OUT = BUILD_DIR + '/../'
css = open(B+'base.css').read() + open(B+'extra.css').read() + open(B+'v3.css').read() + open(B+'v4.css').read() + open(B+'corp.css').read()
E = html.escape

# ---------- illustrations (300x130 scenes) ----------
G = '<rect y="104" width="300" height="26" fill="#173117"/>'
ICON = {
 'fe': '<g fill="#8a5d43"><rect x="40" y="70" width="120" height="14" transform="rotate(-8 100 77)"/><rect x="60" y="50" width="90" height="12" transform="rotate(10 105 56)"/></g><rect x="150" y="40" width="70" height="56" fill="#55666c"/><rect x="150" y="40" width="70" height="8" fill="#7d8f96"/><circle cx="240" cy="78" r="20" fill="none" stroke="#9a6a4c" stroke-width="8"/>',
 'nf': '<rect x="40" y="62" width="70" height="40" fill="#dfe7ea"/><rect x="40" y="62" width="70" height="8" fill="#fff"/><rect x="115" y="62" width="70" height="40" fill="#b8c6cc"/><rect x="78" y="32" width="70" height="30" fill="#cfd9dd"/><g fill="none" stroke="#e07a3a" stroke-width="6"><path d="M200 95 c20 -40 40 -40 60 -10"/><path d="M205 80 c20 -40 40 -40 60 -10"/></g>',
 'cu': '<g fill="none" stroke="#d9773a" stroke-width="7"><circle cx="110" cy="70" r="30"/><circle cx="110" cy="70" r="18"/><circle cx="190" cy="74" r="26"/><circle cx="190" cy="74" r="14"/></g><g fill="#9ab"><rect x="60" y="96" width="180" height="8"/></g>',
 'pa': '<rect x="50" y="40" width="90" height="60" fill="#c79a5b"/><rect x="50" y="40" width="90" height="12" fill="#e0b97c"/><rect x="150" y="40" width="90" height="60" fill="#e9eef0"/><rect x="150" y="40" width="90" height="12" fill="#fff"/><g stroke="#6f5124" stroke-width="3"><line x1="50" y1="70" x2="140" y2="70"/><line x1="50" y1="86" x2="140" y2="86"/></g><g stroke="#8fa3ab" stroke-width="3"><line x1="160" y1="66" x2="230" y2="66"/><line x1="160" y1="78" x2="220" y2="78"/><line x1="160" y1="90" x2="226" y2="90"/></g>',
 'pl': '<path d="M70 100 v-44 q0 -10 10 -14 v-12 h16 v12 q10 4 10 14 v44z" fill="#7fc4d9"/><path d="M120 100 v-50 q0 -12 12 -16 v-10 h14 v10 q12 4 12 16 v50z" fill="#4c8f63"/><path d="M175 100 v-40 q0 -14 16 -18 v-14 h16 v14 q16 4 16 18 v40z" fill="#e9eef0"/><rect x="175" y="66" width="48" height="16" fill="#9fd843"/>',
 'bat': '<g><rect x="60" y="50" width="80" height="52" rx="4" fill="#2f3b40"/><rect x="60" y="50" width="80" height="10" fill="#55666c"/><rect x="72" y="42" width="12" height="8" fill="#d23"/><rect x="116" y="42" width="12" height="8" fill="#ccc"/><rect x="155" y="50" width="80" height="52" rx="4" fill="#3e4c52"/><rect x="155" y="50" width="80" height="10" fill="#5b6c72"/><rect x="167" y="42" width="12" height="8" fill="#d23"/><rect x="211" y="42" width="12" height="8" fill="#ccc"/></g>',
 'ss': '<g><rect x="50" y="56" width="200" height="12" rx="6" fill="#cfd9dd"/><rect x="60" y="72" width="180" height="12" rx="6" fill="#b8c6cc"/><rect x="70" y="88" width="160" height="12" rx="6" fill="#e9eef0"/><rect x="50" y="56" width="200" height="3" fill="#fff"/></g>',
 'can': '<g><rect x="60" y="48" width="80" height="54" fill="url(#mt)"/><rect x="60" y="48" width="80" height="6" fill="#fff"/><g fill="#c8d2d6"><rect x="160" y="62" width="22" height="40" rx="4"/><rect x="186" y="62" width="22" height="40" rx="4"/><rect x="212" y="70" width="22" height="32" rx="4" transform="rotate(20 223 86)"/></g><g fill="#9fd843"><rect x="160" y="74" width="22" height="8"/><rect x="186" y="74" width="22" height="8"/></g></g>',
 'ctr': '<rect x="40" y="38" width="220" height="64" fill="#9fd843"/><rect x="40" y="38" width="220" height="8" fill="#4cc47f"/><g stroke="#136b3a" stroke-width="3">' + ''.join(f'<line x1="{x}" y1="48" x2="{x}" y2="100"/>' for x in range(56, 260, 16)) + '</g>',
 'exc': '<rect x="110" y="88" width="110" height="16" rx="8" fill="#1f2a2e"/><rect x="120" y="58" width="90" height="30" rx="4" fill="#9fd843"/><path d="M135 58v-26h30l8 26z" fill="#9fd843"/><path d="M140 36h22l5 18h-27z" fill="#9fd0e0"/><path d="M175 66 L110 20 L102 28 L165 76Z" fill="#2fb36b"/><path d="M110 20 L60 30 L62 40 L106 30Z" fill="#2fb36b"/><line x1="62" y1="38" x2="62" y2="62" stroke="#1f2a2e" stroke-width="2"/><ellipse cx="62" cy="68" rx="24" ry="7" fill="#5b6c72"/>',
 'fork': '<rect x="120" y="54" width="70" height="40" rx="4" fill="#9fd843"/><path d="M130 54v-30h40v30" fill="none" stroke="#1f2a2e" stroke-width="5"/><rect x="190" y="20" width="6" height="80" fill="#55666c"/><rect x="196" y="92" width="50" height="5" fill="#55666c"/><circle cx="135" cy="98" r="10" fill="#1f2a2e"/><circle cx="178" cy="98" r="10" fill="#1f2a2e"/><rect x="60" y="66" width="44" height="34" fill="#c79a5b"/>',
 'press': '<rect x="90" y="20" width="120" height="16" fill="#3e4c52"/><rect x="90" y="20" width="14" height="84" fill="#55666c"/><rect x="196" y="20" width="14" height="84" fill="#55666c"/><rect x="144" y="36" width="12" height="18" fill="#8fa3ab"/><rect x="110" y="54" width="80" height="12" fill="#9fd843"/><rect x="112" y="70" width="76" height="34" fill="#c79a5b"/><g stroke="#6f5124" stroke-width="2"><line x1="112" y1="82" x2="188" y2="82"/><line x1="112" y1="94" x2="188" y2="94"/></g>',
 'truck': '<rect x="40" y="46" width="150" height="46" fill="#0a6e3f"/><rect x="40" y="46" width="150" height="6" fill="#1b8a55"/><path d="M190 56h40l18 22v20h-58z" fill="#e9eef0"/><path d="M198 62h28l12 15h-40z" fill="#9fd0e0"/><rect x="40" y="92" width="208" height="8" fill="#1f2a2e"/><g fill="#1f2a2e"><circle cx="72" cy="104" r="11"/><circle cx="102" cy="104" r="11"/><circle cx="222" cy="104" r="11"/></g>',
 'scale': '<rect x="40" y="86" width="220" height="16" fill="#7d8f96"/><rect x="40" y="86" width="220" height="4" fill="#dfe7ea"/><rect x="210" y="34" width="44" height="34" rx="4" fill="#1f2a2e"/><rect x="216" y="40" width="32" height="14" fill="#7cf29a"/><rect x="228" y="68" width="6" height="18" fill="#55666c"/><rect x="80" y="56" width="60" height="30" fill="#c79a5b"/>',
 'cut': '<path d="M70 96 L200 70 L200 84 L70 100Z" fill="#55666c"/><path d="M70 96 L190 30 L198 42 L80 100Z" fill="#9fd843"/><circle cx="74" cy="96" r="10" fill="#1f2a2e"/><rect x="200" y="74" width="60" height="10" fill="#8a5d43"/>',
 'wash': '<rect x="70" y="40" width="160" height="60" rx="6" fill="#cfd9dd"/><rect x="70" y="40" width="160" height="10" fill="#e9eef0"/><circle cx="120" cy="72" r="18" fill="#0a6e3f"/><circle cx="120" cy="72" r="12" fill="#7fc4d9"/><g fill="#4c8f63"><rect x="170" y="60" width="10" height="30" rx="4"/><rect x="186" y="60" width="10" height="30" rx="4"/><rect x="202" y="60" width="10" height="30" rx="4"/></g>',
}
def scene(k, bg='#224422'):
    return f'<svg viewBox="0 0 300 130" aria-hidden="true"><defs><linearGradient id="mt" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#dfe7ea"/><stop offset="1" stop-color="#8fa3ab"/></linearGradient></defs><rect width="300" height="130" fill="{bg}"/>{G}{ICON[k]}</svg>'

# ---------- data ----------
OFFICES = [
 ("Head office","14th Mile, Kuching-Serian Road","No. 915, Block 4, Sentah-Segu Land District, 14th Miles, Kuching-Serian Road, 93250 Kuching, Sarawak","016-889 7257 (Mr. Amin Daniel Law Bin Abdullah)","082-618 257 / 619 257","082-628 257"),
 ("Branch","Demak Laut Industrial Park","Lot 1243, Block 8, Demak Laut Industrial Park, 93050 Kuching, Sarawak","016-889 8257 (Mr. Nenting Law)","082-435 257","082-434 257"),
 ("Branch","Batu Kawa","Lot 357, Kampung Stapok @ Kampung Segedup, Batu Kawa, 93250 Kuching, Sarawak","016-889 3257 (Mr. Alexander Law Tong Fook)","082-683 531","082-687 252"),
]
BUYERS = [
 ("Malaysian Newsprint Industries Sdn Bhd","Selangor","Paper"),
 ("Yu Weng Sdn Bhd","Ipoh, Perak","Paper"),
 ("GS Paper & Packaging Sdn Bhd","Pulau Pinang","Paper"),
 ("Kien San Metal Sdn Bhd","Sarawak","Ferrous"),
 ("DS Albedo Sdn Bhd","Negeri Sembilan","Non-ferrous"),
 ("Mian Guan Distillery Berhad","Sarawak","Glass bottle"),
 ("Chenson Health Products Sdn Bhd","Sarawak","Glass bottle"),
 ("Syarikat Peng Guan Perarakan","Sarawak","Glass bottle"),
 ("Mui Hiong Foodstuff Sdn Bhd","Sarawak","Glass bottle"),
 ("Pawada Food Industries Sdn Bhd","Sarawak","Glass bottle"),
]

def cat(serial, name):
    s = serial.upper(); n = name.lower()
    if not s: return 'Glass bottles' if 'bottle' in n else 'Paper'
    if s.startswith('A'): return 'Aluminium'
    if s.startswith('B'): return 'Brass and bronze'
    if s.startswith('C') or s == 'P6001': return 'Copper and cables'
    if s.startswith('E'): return 'Electronic scrap'
    if s.startswith('X'): return 'Copper and cables' if 'cu' in n else 'Aluminium'
    if s == 'S1': return 'Aluminium'
    if s in ('S2','S3'): return 'Industrial waste'
    if s.startswith('L') and s < 'L0800' or s == 'S0100': return 'Lead and batteries'
    if s in ('H0200','L0800','L0900') or s.startswith('P'): return 'Plastics'
    if s.startswith('S'): return 'Drums, pallets and containers' if any(w in n for w in ('drum','pallet','box','oil')) else 'Ferrous and other metals'
    return 'Ferrous and other metals'
ITEMS = []
for i, line in enumerate(open(B+'items.txt').read().strip().split('\n'), 1):
    s, n, c = line.split('|')
    ITEMS.append(dict(no=i, serial=s, name=n, code=c, cat=cat(s, n)))
CATS = sorted({x['cat'] for x in ITEMS}, key=lambda c: -sum(1 for x in ITEMS if x['cat'] == c))

