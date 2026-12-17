#!/usr/bin/env python3
"""feed.xml z odcinki.json (jedno źródło danych dla strony i podcastu).
Użycie: python3 artykuly/build_feed.py. Nowy odcinek: dopisać wpis w odcinki.json (data w przeszłości, UTC), uruchomić."""
import json, html
from datetime import datetime
from email.utils import format_datetime
from pathlib import Path
D = Path(__file__).parent
BASE = 'https://wnasilow.github.io/nauka/artykuly/'
odc = json.loads((D / 'odcinki.json').read_text(encoding='utf-8'))
e = lambda t: html.escape(t, quote=True)
rfc = lambda s: format_datetime(datetime.fromisoformat(s.replace('Z', '+00:00')), usegmt=True)
items = []
for o in sorted(odc, key=lambda o: o['data'], reverse=True):
    h = f"<p>{e(o['opis'])}</p>"
    if o.get('epub'): h += f"<p>E-book: <a href=\"{BASE}{o['epub']}\">EPUB</a>, <a href=\"{BASE}{o['pdf']}\">PDF</a></p>"
    if o.get('linki'): h += '<p>Linki:</p><ul>' + ''.join(f"<li><a href=\"{e(l['u'])}\">{e(l['t'])}</a></li>" for l in o['linki']) + '</ul>'
    items.append(f"""<item><title>{e(o['tytul'])}</title><description><![CDATA[{h}]]></description><itunes:summary>{e(o['opis'])}</itunes:summary><itunes:author>Opracowanie AI</itunes:author><itunes:episode>{o['n']}</itunes:episode><guid isPermaLink="false">{o['guid']}</guid><pubDate>{rfc(o['data'])}</pubDate><enclosure url="{BASE}{o['plik']}" length="{o['bajty']}" type="audio/mpeg"/><itunes:duration>{o['sek']}</itunes:duration><itunes:explicit>false</itunes:explicit><link>{BASE}</link></item>""")
ost = rfc(max(o['data'] for o in odc))
(D / 'feed.xml').write_text(f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:atom="http://www.w3.org/2005/Atom">
<channel><title>Artykuły do słuchania</title><link>{BASE}</link><language>pl</language>
<atom:link href="{BASE}feed.xml" rel="self" type="application/rss+xml"/>
<description>Dłuższe opracowania i przeglądy wiadomości po polsku do słuchania: software engineering, architektura, Android i praca z AI. Jeden lektor, e-booki i linki na stronie.</description>
<itunes:author>Opracowanie AI</itunes:author><itunes:block>Yes</itunes:block><itunes:explicit>false</itunes:explicit><itunes:type>episodic</itunes:type>
<itunes:image href="{BASE}icon-1400.png"/><image><url>{BASE}icon-1400.png</url><title>Artykuły do słuchania</title><link>{BASE}</link></image>
<itunes:category text="Technology"/><itunes:category text="Education"/>
<lastBuildDate>{ost}</lastBuildDate>
''' + '\n'.join(items) + '\n</channel></rss>\n', encoding='utf-8')
print(len(items), 'odcinków, ostatni', ost)
