from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote,urlsplit
class Check(HTMLParser):
 def __init__(self,path):
  super().__init__(); self.ids=set(); self.refs=[]; self.h1=0
  self.feed(path.read_text())
 def handle_starttag(self, tag, attrs):
  a=dict(attrs)
  if tag=='h1': self.h1+=1
  if 'id' in a:
   assert a['id'] not in self.ids,a['id']
   self.ids.add(a['id'])
  if tag=='img': assert 'alt' in a
  for key in ('href','src'):
   if key in a:self.refs.append(urlsplit(a[key]))
root=Path('.')
parsed={p.name:Check(p) for p in root.glob('*.html')}
assert set(parsed)=={'index.html','services.html','about.html','contact.html'}
for name,c in parsed.items():
 assert c.h1==1 and 'main' in c.ids
 for u in c.refs:
  if u.scheme:continue
  p=unquote(u.path) or name
  assert (root/p).is_file(),(name,p)
  assert not u.fragment or u.fragment in parsed[p].ids,(name,p,u.fragment)
print('Four pages: HTML structure, local links, anchors, and assets passed.')
