import json, urllib.request, os, html
from pathlib import Path
repos=[]
for page in range(1,11):
    req=urllib.request.Request(f'https://api.github.com/users/Petrocelli900/repos?per_page=100&page={page}',headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'User-Agent':'NexTech'})
    with urllib.request.urlopen(req,timeout=30) as r: batch=json.load(r)
    repos.extend(batch)
    if len(batch)<100: break
repos.sort(key=lambda r:r['pushed_at'] or '',reverse=True)
rows=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="420" viewBox="0 0 1000 420">','<rect width="1000" height="420" rx="20" fill="#101827"/>','<text x="35" y="45" fill="#45dfff" font-family="Arial" font-size="25">NEXTECH / RECENT PUBLIC REPOSITORIES</text>']
for i,r in enumerate(repos[:6]):
    y=70+i*55
    name=html.escape(r['name'][:55]); lang=html.escape(r['language'] or 'Other'); stars=r['stargazers_count']
    rows.append(f'<rect x="30" y="{y}" width="940" height="48" rx="8" fill="#1c2941"/><text x="45" y="{y+30}" fill="white" font-family="Arial" font-size="18">{name}</text><text x="700" y="{y+30}" fill="#c4b5fd" font-family="Arial" font-size="16">{lang} | stars: {stars}</text>')
rows.append('</svg>')
Path('assets/activity.svg').write_text(''.join(rows),encoding='utf-8')