from pathlib import Path
from html.parser import HTMLParser
import json,re,sys,shutil,subprocess
class Info(HTMLParser):
 def __init__(self): super().__init__(); self.meta={}
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='meta' and a.get('name','').startswith('math-'): self.meta[a['name'][5:]]=a.get('content','')
root=Path(__file__).resolve().parent
curr=json.loads((root/'curriculum.json').read_text())
lessons=[]
for f in sorted(root.glob('math*.html'),key=lambda p:int(p.stem[4:]) if p.stem[4:].isdigit() else 999999):
 if not re.fullmatch(r'math\d+\.html',f.name): continue
 info=Info(); info.feed(f.read_text(encoding='utf-8-sig')); m=info.meta
 key=m.get('grade','')+'-'+m.get('semester',''); unit=m.get('unit-number','')
 if not unit and key in curr and m.get('unit') in curr[key]: unit=str(curr[key].index(m['unit'])+1)
 valid=key in curr and unit.isdigit() and 1<=int(unit)<=len(curr[key])
 lessons.append(dict(file=f.name,title=m.get('title',f.stem),description=m.get('description',''),detail=m.get('detail',''),level=m.get('level',''),group=key if valid else '',unit=int(unit) if valid else 0))
 if not valid: print('미분류:',f.name)
# Embed JSON for local file previews as well as Pages.
source=(root/'index.html').read_text(); data=json.dumps(dict(curriculum=curr,lessons=lessons,recentFiles=[l['file'] for l in reversed(lessons)][:5]),ensure_ascii=False).replace('<','\\u003c')
result=re.sub(r'(<script id="catalog" type="application/json">).*?(</script>)',lambda m:m[1]+data+m[2],source,flags=re.S)
if '--preview' in sys.argv: (root/'index.html').write_text(result)
else:
 out=root/'_site'; out.mkdir(exist_ok=True)
 for name in subprocess.check_output(['git','ls-files','-z'],cwd=root).decode().split('\0'):
  if not name: continue
  src=root/name
  if any(x.startswith('.') for x in Path(name).parts) or not src.is_file() or src.is_symlink() or name=='build.py': continue
  dst=out/name; dst.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(src,dst)
 (out/'index.html').write_text(result)
print(len(lessons),'학습 자료')
