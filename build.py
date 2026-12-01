"""Generate the unchanged directory and sharing metadata from one editable file."""
import json, re, hashlib, html
from pathlib import Path

root = Path(__file__).resolve().parent
data = json.loads((root / 'site-data.json').read_text())
people = data['liver'] + data['staff']
assert len({p['key'] for p in people}) == len(people)
assert [p['key'] for p in data['staff']].index('aomine') == [p['key'] for p in data['staff']].index('daiki') + 1
assert next(p for p in people if p['key'] == 'aomine')['title'] == 'Aomine'
links = data['official'] + [link for p in people for link in p['links']]
assert all(link['url'].startswith('https://') for link in links)
share = data['share']
assert share['title'] == share['description'] == '終わりの始まり。 | OFFICIAL LINKS'
e = lambda value: html.escape(str(value), quote=True)
tags = [f'<meta name="description" content="{e(share["description"])}">']
properties = {'type': 'website', 'title': share['title'], 'description': share['description'], 'url': share['url'], 'image': share['image'], 'image:width': share['imageWidth'], 'image:height': share['imageHeight'], 'image:alt': share['imageAlt']}
tags += [f'<meta property="og:{key}" content="{e(value)}">' for key, value in properties.items()]
twitter = {'card': share['twitterCard'], 'site': share['site'], 'title': share['title'], 'description': share['description'], 'image': share['image'], 'image:alt': share['imageAlt']}
tags += [f'<meta name="twitter:{key}" content="{e(value)}">' for key, value in twitter.items()]
tags += [f'<link rel="canonical" href="{e(share["url"])}">', f'<title>{e(share["title"])}</title>']
page = (root / 'index.template.html').read_text()
page = re.sub(r'  <meta name="description"[\s\S]*?</title>', '  ' + '\n  '.join(tags), page, count=1)
payload = 'window.OWAHAJI_SITE = ' + json.dumps(data, ensure_ascii=False, indent=2) + ';\n'
(root / 'site-data.js').write_text(payload)
for old, new in [('links.js', 'site-data.js'), ('script.js', 'script.js'), ('style.css', 'style.css')]:
    digest = hashlib.sha256((root / new).read_bytes()).hexdigest()[:12]
    page = re.sub(re.escape('./' + old) + r'\?v=[^"\s]+', './' + new + '?v=' + digest, page)
for asset in ['brand-emblem.jpeg', 'owahaji-logo-transparent.png']:
    page = page.replace('./' + asset, share['url'] + asset)
(root / 'index.html').write_text(page)
print(f'Generated: {len(data["liver"])} liver, {len(data["staff"])} staff, {len(links)} links; one editable data file.')
