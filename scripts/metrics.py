import json, os, urllib.request, html
from pathlib import Path

def get(path):
    req = urllib.request.Request('https://api.github.com/' + path, headers={'Authorization': 'Bearer ' + os.environ['GH_TOKEN'], 'Accept': 'application/vnd.github+json', 'User-Agent': 'NexTech-Portfolio'})
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.load(response)

user = get('users/Petrocelli900')
items = [('PUBLIC REPOSITORIES', user['public_repos']), ('FOLLOWERS', user['followers']), ('FOLLOWING', user['following'])]
parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="210" viewBox="0 0 1100 210">', '<rect width="1100" height="210" rx="18" fill="#101827"/>', '<text x="30" y="38" fill="#8ceaff" font-family="Arial" font-size="18" letter-spacing="3">PUBLIC GITHUB METRICS</text>']
for i, (label, value) in enumerate(items):
    x = 30 + i * 355
    parts.append(f'<rect x="{x}" y="60" width="330" height="120" rx="12" fill="#1c2941"/><text x="{x+20}" y="93" fill="#a5b4c9" font-family="Arial" font-size="14">{html.escape(label)}</text><text x="{x+20}" y="151" fill="#45dfff" font-family="Arial" font-size="40" font-weight="bold">{value}</text>')
parts.append('</svg>')
Path('assets/metrics.svg').write_text(''.join(parts), encoding='utf-8')