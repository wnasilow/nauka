import json,html,asyncio
from ebooklib import epub
D=json.load(open('karty.json'));E=html.escape
def sekcje():
    for n,t in enumerate(D['tematy'],1):
        yield n,t,[k for k in D['karty'] if k['t']==t['id']]
# --- HTML do PDF ---
css="""body{font-family:'Source Sans 3','DejaVu Sans',sans-serif;font-size:10.5pt;color:#111;margin:0}
h1{font-size:22pt;margin:0 0 4mm}h2{font-size:14pt;margin:7mm 0 2mm;border-bottom:1.5pt solid #c4122f;page-break-after:avoid}
table{width:100%;border-collapse:collapse}td{border-bottom:.5pt solid #bbb;padding:2mm 2mm;vertical-align:top}
td.t{width:30%;font-weight:700;font-size:11.5pt}td.t small{display:block;font-weight:400;color:#0b3d91;font-size:9pt}
.pl{color:#555;font-size:9pt}tr{page-break-inside:avoid}p.intro{color:#444}"""
h=[f"<!doctype html><meta charset=utf-8><style>{css}</style><h1>Fiszki wideo</h1><p class=intro>{len(D['karty'])} terminów z kodowania obrazu i dźwięku, w kolejności odcinków podcastu Codec Talk. Lewa kolumna: termin i rozwinięcie skrótu; prawa: objaśnienie, polska podpowiedź, odcinek.</p>"]
for n,t,ks in sekcje():
    h.append(f"<h2>{n}. {E(t['n'])}</h2><table>")
    for k in ks:
        h.append(f"<tr><td class=t>{E(k['term'])}{'<small>'+E(k['full'])+'</small>' if k['full'] else ''}</td><td>{E(k['exp'])}<div class=pl>🇵🇱 {E(k['pl'])} · Codec Talk, odc. {k['e']}</div></td></tr>")
    h.append("</table>")
open('druk.html','w').write(''.join(h))
from playwright.async_api import async_playwright
async def pdf():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();await pg.goto('file://'+__import__('os').path.abspath('druk.html'))
        await pg.pdf(path='Fiszki_wideo.pdf',format='A4',margin={'top':'14mm','bottom':'14mm','left':'14mm','right':'14mm'},display_header_footer=True,header_template='<span></span>',footer_template='<div style="font-size:8pt;width:100%;text-align:center;color:#777"><span class=pageNumber></span></div>')
        await b.close()
asyncio.run(pdf())
# --- EPUB: przód karty, odpowiedź na następnej stronie rozdziału ---
b=epub.EpubBook();b.set_identifier('nauka-fiszki-wideo');b.set_title('Fiszki wideo');b.set_language('pl');b.add_author('Codec Talk')
st=epub.EpubItem(uid='css',file_name='s.css',media_type='text/css',content='h1{font-size:1.4em}.k{page-break-before:always;text-align:center;margin-top:30%}.k h2{font-size:2em}.o{page-break-before:always}.o p.full{color:#0b3d91;font-weight:bold}.pl{color:#555}')
b.add_item(st);roz=[]
for n,t,ks in sekcje():
    body=[f"<h1>{n}. {E(t['n'])}</h1><p>{len(ks)} kart. Najpierw termin, odpowiedź na następnej stronie.</p>"]
    for k in ks:
        body.append(f"<div class='k'><h2>{E(k['term'])}</h2></div><div class='o'><h3>{E(k['term'])}</h3>{'<p class=full>'+E(k['full'])+'</p>' if k['full'] else ''}<p>{E(k['exp'])}</p><p class=pl>🇵🇱 {E(k['pl'])}<br/>Codec Talk, odc. {k['e']}</p></div>")
    c=epub.EpubHtml(title=f"{n}. {t['n']}",file_name=f"t{n}.xhtml",lang='pl');c.content=''.join(body);c.add_item(st);b.add_item(c);roz.append(c)
b.toc=roz;b.spine=['nav']+roz;b.add_item(epub.EpubNcx());b.add_item(epub.EpubNav())
epub.write_epub('Fiszki_wideo.epub',b)
