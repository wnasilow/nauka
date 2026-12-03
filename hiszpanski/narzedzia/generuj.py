#!/usr/bin/env python3
"""Hiszpański A1–A2: z karty.json robi PDF, EPUB, a gdy jest edge-tts i ffmpeg, także nagrania kart (a/),
odcinki podcastu po tematach (odc/), odcinki.json i feed.xml.
Uruchamiać z katalogu hiszpanski/:  python3 narzedzia/generuj.py [--bez-audio]
Głosy: pl-PL-MarekNeural i es-ES-AlvaroNeural, tempo -10%. Gotowe nagrania są pomijane (wznawialne)."""
import json, os, sys, subprocess, hashlib, zipfile, html, shutil, asyncio, tempfile
from email.utils import formatdate

BAZA = 'https://wnasilow.github.io/nauka/hiszpanski/'
TYTUL = 'Hiszpański A1–A2'
K = json.load(open('karty.json', encoding='utf-8'))
TEM = list(dict.fromkeys(k['t'] for k in K))
esc = html.escape

def pdf():
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib import colors
    d = '/usr/share/fonts/truetype/dejavu/'
    pdfmetrics.registerFont(TTFont('DV', d + 'DejaVuSans.ttf'))
    pdfmetrics.registerFont(TTFont('DVB', d + 'DejaVuSans-Bold.ttf'))
    h1 = ParagraphStyle('h1', fontName='DVB', fontSize=20, spaceAfter=8)
    h2 = ParagraphStyle('h2', fontName='DVB', fontSize=13, spaceBefore=12, spaceAfter=6, textColor=colors.HexColor('#c4122f'))
    c = ParagraphStyle('c', fontName='DV', fontSize=9.5, leading=12)
    cb = ParagraphStyle('cb', parent=c, fontName='DVB', textColor=colors.HexColor('#0b3d91'))
    cs = ParagraphStyle('cs', parent=c, fontSize=8.5, textColor=colors.HexColor('#5d666c'))
    st = [Paragraph(TYTUL + ' — fiszki', h1), Paragraph(f'{len(K)} kart z moich notatek, po tematach. Zasłoń prawą kolumnę i tłumacz.', c)]
    for t in TEM:
        st.append(Paragraph(esc(t), h2))
        rows = [[Paragraph(esc(k['f']), c), Paragraph(esc(k['b']), cb), Paragraph(esc(k['bs']), cs)] for k in K if k['t'] == t]
        tb = Table(rows, colWidths=[160, 150, 180])
        tb.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LINEBELOW', (0, 0), (-1, -1), .3, colors.HexColor('#d9ddda')),
                                ('BOTTOMPADDING', (0, 0), (-1, -1), 4), ('TOPPADDING', (0, 0), (-1, -1), 4)]))
        st.append(tb)
    SimpleDocTemplate('Hiszpanski_A1-A2.pdf', pagesize=A4, leftMargin=40, rightMargin=40, topMargin=40, bottomMargin=40, title=TYTUL).build(st)

def epub():
    css = 'body{font-family:serif}.k{text-align:center;margin-top:30%}.f{font-size:1.6em}.b{font-size:1.7em;font-weight:bold}.s{color:#555;margin-top:1em}h1,h2{text-align:center}'
    strony, nav = [], []
    def x(tytul, body):
        return ('<?xml version="1.0" encoding="utf-8"?><!DOCTYPE html><html xmlns="http://www.w3.org/1999/xhtml" xml:lang="pl"><head>'
                f'<title>{esc(tytul)}</title><link rel="stylesheet" href="s.css"/></head><body>{body}</body></html>')
    n = 0
    for t in TEM:
        n += 1; nm = f't{n}.xhtml'; strony.append((nm, x(t, f'<h1>{esc(t)}</h1>'))); nav.append((nm, t))
        for k in K:
            if k['t'] != t: continue
            n += 1; strony.append((f'k{n}a.xhtml', x(k['f'], f'<div class="k"><p>PL</p><p class="f">{esc(k["f"])}</p></div>')))
            s = f'<p class="s">{esc(k["bs"])}</p>' if k['bs'] else ''
            strony.append((f'k{n}b.xhtml', x(k['b'], f'<div class="k"><p>ES</p><p class="b">{esc(k["b"])}</p>{s}</div>')))
    with zipfile.ZipFile('Hiszpanski_A1-A2.epub', 'w') as z:
        z.writestr('mimetype', 'application/epub+zip', compress_type=zipfile.ZIP_STORED)
        z.writestr('META-INF/container.xml', '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OEBPS/c.opf" media-type="application/oebps-package+xml"/></rootfiles></container>', compress_type=zipfile.ZIP_DEFLATED)
        z.writestr('OEBPS/s.css', css, compress_type=zipfile.ZIP_DEFLATED)
        for nm, tx in strony: z.writestr('OEBPS/' + nm, tx, compress_type=zipfile.ZIP_DEFLATED)
        navx = x('Spis', '<nav epub:type="toc" xmlns:epub="http://www.idpf.org/2007/ops"><h2>Tematy</h2><ol>' + ''.join(f'<li><a href="{a}">{esc(b)}</a></li>' for a, b in nav) + '</ol></nav>')
        z.writestr('OEBPS/nav.xhtml', navx.replace('<html ', '<html xmlns:epub="http://www.idpf.org/2007/ops" '), compress_type=zipfile.ZIP_DEFLATED)
        man = ''.join(f'<item id="i{i}" href="{nm}" media-type="application/xhtml+xml"/>' for i, (nm, _) in enumerate(strony))
        spine = ''.join(f'<itemref idref="i{i}"/>' for i in range(len(strony)))
        z.writestr('OEBPS/c.opf', f'''<?xml version="1.0" encoding="utf-8"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="id"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="id">nauka-hiszpanski-a1a2</dc:identifier><dc:title>{TYTUL} – fiszki</dc:title><dc:language>pl</dc:language><meta property="dcterms:modified">2026-01-01T00:00:00Z</meta></metadata><manifest><item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/><item id="css" href="s.css" media-type="text/css"/>{man}</manifest><spine>{spine}</spine></package>''', compress_type=zipfile.ZIP_DEFLATED)

def h(s): return hashlib.sha1(s.encode()).hexdigest()[:12]

async def tts(tekst, glos, plik):
    import edge_tts
    for proba in range(4):
        try:
            await edge_tts.Communicate(tekst, glos, rate='-10%').save(plik + '.tmp'); os.replace(plik + '.tmp', plik); return
        except Exception as e:
            print('tts błąd', e, file=sys.stderr); await asyncio.sleep(3 * (proba + 1))
    raise SystemExit('edge-tts nie działa')

def audio():
    os.makedirs('a', exist_ok=True); os.makedirs('odc', exist_ok=True)
    for k in K:
        for strona, glos, jez in (('f', 'pl-PL-MarekNeural', 'pl'), ('b', 'es-ES-AlvaroNeural', 'es')):
            tekst = k[strona].replace('…', '').replace(' / ', ', ')
            plik = f'a/{jez}_{h(glos + tekst)}.mp3'
            if not os.path.exists(plik): asyncio.run(tts(tekst, glos, plik))
            k['a' + strona] = plik
    json.dump(K, open('karty.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    tmp = tempfile.mkdtemp()
    def cisza(s):
        p = f'{tmp}/c{s}.mp3'
        if not os.path.exists(p):
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', str(s), '-q:a', '9', '-c:a', 'libmp3lame', p], check=True)
        return p
    odc = []
    for n, t in enumerate(TEM, 1):
        kk = [k for k in K if k['t'] == t]
        sig = h(t + ''.join(k['af'] + k['ab'] for k in kk))
        nazwa = f'odc/hiszpanski-{n:02d}-{sig}.mp3'
        if not os.path.exists(nazwa):
            lista = f'{tmp}/l.txt'
            with open(lista, 'w') as f:
                for k in kk:
                    for p in (k['af'], cisza(3), k['ab'], cisza(1), k['ab'], cisza(1.5)):
                        f.write(f"file '{os.path.abspath(p)}'\n")
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lista, '-ar', '24000', '-ac', '1', '-b:a', '48k', nazwa], check=True)
        sek = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', nazwa], capture_output=True, text=True).stdout)
        odc.append({'tytul': f'{n:02d}. {t} ({len(kk)} kart)', 'url': BAZA + nazwa, 'sek': round(sek), 'bajty': os.path.getsize(nazwa)})
    for f in os.listdir('odc'):
        if 'odc/' + f not in {o['url'][len(BAZA):] for o in odc}: os.remove('odc/' + f)
    shutil.rmtree(tmp)
    json.dump([{k: o[k] for k in ('tytul', 'url', 'sek')} for o in odc], open('odcinki.json', 'w', encoding='utf-8'), ensure_ascii=False)
    data = formatdate(usegmt=True)
    items = ''.join(f'''<item><title>{esc(o["tytul"])}</title><guid isPermaLink="false">{o["url"]}</guid><pubDate>{formatdate(1764000000 + 3600 * (len(odc) - i), usegmt=True)}</pubDate><enclosure url="{o["url"]}" length="{o["bajty"]}" type="audio/mpeg"/><itunes:duration>{o["sek"]}</itunes:duration><itunes:episode>{i + 1}</itunes:episode></item>''' for i, o in enumerate(odc))
    open('feed.xml', 'w', encoding='utf-8').write(f'''<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd"><channel><title>{TYTUL}</title><link>{BAZA}</link><language>pl</language><description>Podstawy hiszpańskiego z moich notatek: polski, pauza, hiszpański dwa razy.</description><itunes:image href="{BAZA}icon-1400.png"/><itunes:explicit>false</itunes:explicit><itunes:type>serial</itunes:type><itunes:block>Yes</itunes:block><lastBuildDate>{data}</lastBuildDate>{items}</channel></rss>''')

pdf(); epub()
if '--bez-audio' not in sys.argv: audio()
print('gotowe')
