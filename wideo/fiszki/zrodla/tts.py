import json,asyncio,re,os,edge_tts
D=json.load(open('karty.json'))
def mow(term):
    s=re.sub(r'\s*\(([^)]*)\)','',term) if '(' in term and not term.startswith('Frame') else term
    s=s.replace('4:4:4','four four four').replace('4:2:2','four two two').replace('4:2:0','four two zero').replace('24/192','twenty-four, one ninety-two')
    s=s.replace(' / ',' or ').replace('H.26','H dot 26').replace('0x000001','zero zero zero one')
    return s
async def jeden(txt,glos,plik,sem):
    if os.path.exists(plik) and os.path.getsize(plik)>1000: return
    async with sem:
        for _ in range(4):
            try:
                await edge_tts.Communicate(txt,glos,rate='-10%').save(plik+'.tmp');os.replace(plik+'.tmp',plik);return
            except Exception as e: await asyncio.sleep(3)
async def main():
    sem=asyncio.Semaphore(6);zad=[]
    for k in D['karty']:
        przod=mow(k['term'])+('. '+k['full'] if k['full'] else '')
        zad.append(jeden(przod,'en-GB-RyanNeural',f"a/{k['id']}_f.mp3",sem))
        zad.append(jeden(k['exp'],'en-US-AvaNeural',f"a/{k['id']}_b.mp3",sem))
    await asyncio.gather(*zad)
asyncio.run(main())
