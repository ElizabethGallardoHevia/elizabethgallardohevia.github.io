"""Run in footwear/. Only reviewed public fields enter the page."""
import json,csv,base64
from pathlib import Path
load=lambda name:json.loads(Path(name+'.json').read_text())
config=load('config')
inventory=load('inventory')
if config['mode']=='demo': wear=load('demo')
elif config['mode']=='experimental':
 wear={k:[None,None] for k in inventory}
 for r in csv.DictReader(open('measurements.csv')):
  k,s=r['id'],r['side']
  grades=[int(r[x]) if r[x] else None for x in 'toe outer_front inner_front midfoot outer_heel inner_heel'.split()]
  if any(x!=None and x not in range(4) for x in grades):raise ValueError(k)
  img=Path('processed',k+s+'.webp')
  if img.exists():wear[k]['LR'.index(s)]={'image':base64.b64encode(img.read_bytes()).decode(),'grades':grades}
else:raise ValueError('mode')
data=json.dumps([config,inventory,wear,load('performance')]).replace('<','\\u003c')
Path('../beyond-500.html').write_text(Path('template.html').read_text().replace('/*DATA*/',data).replace('/*JS*/',Path('study.js').read_text()))
