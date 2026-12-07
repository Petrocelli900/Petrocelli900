import os,json,urllib.request
from pathlib import Path
query='{user(login:"Petrocelli900"){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount date}}}}}}'
r=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':query}).encode(),headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json','User-Agent':'NexTech'})
with urllib.request.urlopen(r,timeout=30) as f: data=json.load(f)
cal=data['data']['user']['contributionsCollection']['contributionCalendar']; weeks=cal['weeks']
head='<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="250" viewBox="0 0 1000 250"><rect width="1000" height="250" rx="20" fill="#101827"/>'
for mode in ('skyline','snake'):
    s=[head,f'<text x="30" y="35" font-family="Arial" fill="#45dfff" font-size="22">{mode.upper()} / {cal["totalContributions"]} visible contributions</text>']; points=[]
    for i,w in enumerate(weeks):
        for j,d in enumerate(w['contributionDays']):
            n=d['contributionCount']; x=30+i*17; y=70+j*21; color=['#263449','#245b77','#258bb1','#45dfff','#b6f7ff'][min(n,4)]
            if mode=='skyline':
                h=min(n*4,24); y=86+j*21
                s.append(f'<path d="M{x} {y-h}l12 -5 7 5 -12 5z" fill="{color}"/><path d="M{x} {y-h}v{h+3}l7 5v{-h-3}z" fill="#314664"/><path d="M{x+7} {y-h+5}l12 -5v{h+3}l-12 5z" fill="{color}"/>')
            else:
                s.append(f'<rect x="{x}" y="{y}" width="13" height="13" rx="3" fill="{color}"/>'); points.append((x+6,y+6))
    if mode=='snake' and points:
        path='M'+' L'.join(f'{x} {y}' for x,y in points)
        for k in range(5): s.append(f'<circle r="{5-k*.5}" fill="#c4b5fd"><animateMotion path="{path}" dur="25s" begin="{k*.15}s" repeatCount="indefinite"/></circle>')
    s.append('</svg>'); Path(f'assets/{mode}.svg').write_text(''.join(s),encoding='utf-8')
