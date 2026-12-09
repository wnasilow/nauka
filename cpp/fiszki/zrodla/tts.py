import json,asyncio,re,os,edge_tts
D=json.load(open('karty.json'))
OVR={"Comments (// and /* */)":"Comments","++i vs i++":"Pre-increment versus post-increment","Spaceship operator <=>":"Spaceship operator",
"Logical AND &&":"Logical and","Logical OR ||":"Logical or","Logical NOT !":"Logical not","Modulo %":"Modulo","Arrow operator ->":"Arrow operator",
"Address-of operator &":"Address-of operator","Dereference operator *":"Dereference operator","Scope resolution operator ::":"Scope resolution operator",
"Reference (T&)":"Reference","Pointer (T*)":"Pointer","Rvalue reference (T&&)":"R-value reference","Views and the pipe |":"Views and the pipe operator",
"Lambda capture [=] vs [&]":"Lambda capture by value versus by reference","Ternary operator ?:":"Ternary operator","[[fallthrough]]":"The fallthrough attribute",
"= default / = delete":"Equals default, and equals delete","Digit separator '":"Digit separator","Raw string literal R\"(...)\"":"Raw string literal",
"String literal with s suffix (\"abc\"s)":"String literal with the s suffix","#include <...>":"Include with angle brackets","#include \"...\"":"Include with quotes",
"#pragma once":"Pragma once","Include guard (#ifndef/#define/#endif)":"Include guard","Escape sequences (\\n, \\t)":"Escape sequences",
"Arithmetic operators (+ - * / %)":"Arithmetic operators","Comparison operators (== != < > <= >=)":"Comparison operators","String concatenation +":"String concatenation",
"String comparison ==":"String comparison","operator[] vs at()":"Subscript operator versus at","Brace initialization {}":"Brace initialization",
"auto& and const auto&":"auto reference, and const auto reference","std::size_t / unsigned":"size_t and unsigned","lvalue vs rvalue":"L-value versus R-value","CTAD":"C-TAD, class template argument deduction","RAII":"R-A-I-I, resource acquisition is initialization"}
def mow(t):
    if t in OVR: return OVR[t]
    s=t.replace('std::','std ').replace('::',' ').replace('()','').replace(' / ',' or ').replace('C++','C plus plus')
    return re.sub(r'[<>{}\[\]|&*#]','',s)
async def jeden(txt,glos,plik,sem):
    if os.path.exists(plik) and os.path.getsize(plik)>1000: return
    async with sem:
        for _ in range(4):
            try: await edge_tts.Communicate(txt,glos,rate='-10%').save(plik+'.tmp');os.replace(plik+'.tmp',plik);return
            except Exception: await asyncio.sleep(3)
async def main():
    sem=asyncio.Semaphore(6);z=[]
    for k in D['karty']:
        z.append(jeden(mow(k['term']),'en-GB-RyanNeural',f"a/{k['id']}_f.mp3",sem))
        z.append(jeden(k['exp'],'en-US-AvaNeural',f"a/{k['id']}_b.mp3",sem))
    await asyncio.gather(*z)
asyncio.run(main())
