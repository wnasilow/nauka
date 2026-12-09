import json,html,asyncio,os
from ebooklib import epub
D=json.load(open('karty.json'));E=html.escape
def nr(n,t): return ('★ ' if t['m'] else f'{n}. ')+t['n']
def skad(t): return ('Spoza Exercism: ' if t['m'] else 'Exercism: ')+t['ex']
def sekcje():
    for n,t in enumerate(D['tematy'],1): yield n,t,[k for k in D['karty'] if k['t']==t['id']]
css="""body{font-family:'Source Sans 3','DejaVu Sans',sans-serif;font-size:10.5pt;color:#111;margin:0}
h1{font-size:22pt;margin:0 0 4mm}h2{font-size:14pt;margin:7mm 0 1mm;border-bottom:1.5pt solid #c4122f;page-break-after:avoid}.src{color:#555;font-size:9pt;margin:0 0 2mm}
table{width:100%;border-collapse:collapse}td{border-bottom:.5pt solid #bbb;padding:2mm;vertical-align:top}td.t{width:28%;font-weight:700;font-size:11.5pt}
pre{font:8.5pt/1.35 'DejaVu Sans Mono',monospace;background:#f4f4f4;padding:1.5mm 2mm;margin:1.5mm 0;white-space:pre-wrap}.pl{color:#555;font-size:9pt}tr{page-break-inside:avoid}"""
h=[f"<!doctype html><meta charset=utf-8><style>{css}</style><h1>Fiszki C++</h1><p>{len(D['karty'])} terminów nowoczesnego C++: wszystkie pojęcia toru Exercism C++ w kolejności toru, a na końcu (★) dodatki z podcastu C++ Talk.</p>"]
for n,t,ks in sekcje():
    h.append(f"<h2>{E(nr(n,t))}</h2><p class=src>{E(skad(t))}</p><table>")
    for k in ks: h.append(f"<tr><td class=t>{E(k['term'])}</td><td>{E(k['exp'])}{'<pre>'+E(k['code'])+'</pre>' if k['code'] else ''}<div class=pl>🇵🇱 {E(k['pl'])}</div></td></tr>")
    h.append("</table>")
open('druk.html','w').write(''.join(h))
from playwright.async_api import async_playwright
async def pdf():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();await pg.goto('file://'+os.path.abspath('druk.html'))
        await pg.pdf(path='Fiszki_cpp.pdf',format='A4',margin={'top':'14mm','bottom':'14mm','left':'14mm','right':'14mm'},display_header_footer=True,header_template='<span></span>',footer_template='<div style="font-size:8pt;width:100%;text-align:center;color:#777"><span class=pageNumber></span></div>')
        await b.close()
asyncio.run(pdf())
b=epub.EpubBook();b.set_identifier('nauka-fiszki-cpp');b.set_title('Fiszki C++');b.set_language('pl');b.add_author('C++ Talk')
st=epub.EpubItem(uid='css',file_name='s.css',media_type='text/css',content='h1{font-size:1.4em}.k{page-break-before:always;text-align:center;margin-top:30%}.k h2{font-size:1.8em}.o{page-break-before:always}pre{font-family:monospace;font-size:.85em;white-space:pre-wrap;background:#f2f2f2;padding:.4em}.pl{color:#555}')
b.add_item(st);roz=[]
for n,t,ks in sekcje():
    body=[f"<h1>{E(nr(n,t))}</h1><p>{E(skad(t))}. {len(ks)} kart; odpowiedź na następnej stronie.</p>"]
    for k in ks: body.append(f"<div class='k'><h2>{E(k['term'])}</h2></div><div class='o'><h3>{E(k['term'])}</h3><p>{E(k['exp'])}</p>{'<pre>'+E(k['code'])+'</pre>' if k['code'] else ''}<p class='pl'>🇵🇱 {E(k['pl'])}</p></div>")
    c=epub.EpubHtml(title=nr(n,t),file_name=f"t{n}.xhtml",lang='pl');c.content=''.join(body);c.add_item(st);b.add_item(c);roz.append(c)
b.toc=roz;b.spine=['nav']+roz;b.add_item(epub.EpubNcx());b.add_item(epub.EpubNav());epub.write_epub('Fiszki_cpp.epub',b)
