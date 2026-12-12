import fitdecode as f,zipfile,glob,io,pickle,json,collections,os
from pathlib import Path
Path('private').mkdir(exist_ok=True)
def archive(prefix):return zipfile.ZipFile(glob.glob('upload/'+prefix+'*.zip')[0])
music=[]
for prefix in ['Spotify A','Spotify E']:
 z=archive(prefix)
 for n in z.namelist():
  if n.endswith('.json'):
   d=json.loads(z.read(n));print(n.split('/')[-1],len(d),list(d[0])[:15] if d and isinstance(d,list) and isinstance(d[0],dict) else '')
   if prefix=='Spotify E':
    music.extend((x['ts'],x['ms_played'],x.get('master_metadata_track_name'),x.get('spotify_track_uri'),x.get('offline')) for x in d)
pickle.dump(music,open('private/music','wb'))
z=archive('export')
for i,n in enumerate(z.namelist()):
 a=[];s=[]
 with f.FitReader(io.BytesIO(z.read(n))) as r:
  for m in r:
   if isinstance(m,f.FitDataMessage):
    if m.name=='record':
     d={x.name:x.value for x in m.fields}
     if not a and i<4:print(list(d))
     a.append(tuple(d.get(k) for k in 'timestamp distance heart_rate cadence power enhanced_speed speed'.split()))
    if m.name=='session':s.append({x.name:x.value for x in m.fields if x.name in 'sport sub_sport start_time timestamp total_distance total_timer_time total_elapsed_time'.split()})
 if i%50==0:print(i,s)
 pickle.dump((a,s),open('private/'+str(i)+'.p','wb'))
