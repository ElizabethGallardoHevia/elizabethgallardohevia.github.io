import glob,pickle,collections,itertools
import pandas as pd,numpy as np
music=pd.DataFrame(pickle.load(open('private/music','rb')),columns=['end','ms','title','uri','offline'])
music.end=pd.to_datetime(music.end,utc=True)
print(len(music),music.end.min(),music.end.max(),music.duplicated().sum())
music=music.drop_duplicates().sort_values('end')
music=music[music.uri.notna() & music.ms.between(30000,1200000)].copy()
music['start']=music.end-pd.to_timedelta(music.ms,unit='ms')
print(len(music))
windows=[];rows=[];sports=collections.Counter();gaps=collections.Counter();fields=collections.Counter()
for path in sorted(glob.glob('private/*.p')):
 a,s=pickle.load(open(path,'rb'));sports.update([tuple(x.get('sport') for x in s)])
 if len(s)!=1 or s[0].get('sport')!='running' or not a:continue
 b=s[0];t=b['start_time'];e=b['timestamp'];mi=(b.get('total_distance') or 0)/1609.344;sec=b['total_timer_time']
 if mi<.5 or not sec:continue
 x=pd.DataFrame(a,columns='time dist hr cad w v v0'.split())
 x.v=x.v.fillna(x.v0)
 gaps.update(x.time.diff().dt.total_seconds().dropna());fields.update(x.count().to_dict())
 z=music[(music.start>=t)&(music.end<=e)]
 loops=[(len(list(g)),k) for k,g in itertools.groupby(z.uri)]
 loop,title=max(loops,default=(0,''),key=lambda q:q[0])
 if loop:title=z.loc[z.uri==title,'title'].iloc[0]
 r=dict(t=t,mi=mi,sec=sec,elapsed=(e-t).total_seconds(),pace=sec/mi,songs=len(z),loop=loop,title=title,minutes=z.ms.sum()/60000,n=len(x))
 d=x.dist.to_numpy(float)
 if np.isfinite(d).all() and np.all(np.diff(d)>=0) and abs(d[-1]/1609.344-mi)<.03*mi:
  idx=np.searchsorted(d,d[-1]*np.arange(1,4)/4)
  q=np.diff(np.r_[0,idx,len(d)-1])
  if min(q)>0 and abs(len(x)-sec)<.02*sec:
   r.update(zip('abcd',q*4/mi))
   r['change']=100*(q[3]/q[0]-1)
 if 3600<=sec<=10800 and abs(len(x)-sec)<.02*sec:
  # Compare minutes at one speed band in two fixed windows
  for key in ['hr','cad','w']:
   vals=[]
   for start in [600,3000]:
    y=x.iloc[start:start+600];h=y.loc[y.v.between(3,3.3)&y[key].between(*dict(hr=(60,210),cad=(60,115),w=(50,500))[key]),key]
    if len(h)>=120:vals.append(h.median())
   if len(vals)==2:r[key]=vals[1]-vals[0]
 windows.append((t,e))
 rows.append(r)
print(sports,gaps.most_common(4),fields)
df=pd.DataFrame(rows).sort_values('mi',ascending=False)
print('duplicates',df.t.duplicated().sum())
df=df.drop_duplicates('t').sort_values('t')
print(df.t.min(),df.t.max(),len(df))
def repeat(t,e):
 u=music[(music.start>=t)&(music.end<=e)].uri
 return (u.iloc[1:].values==u.iloc[:-1].values).mean()*100 if len(u)>=10 else np.nan
for i,r in df.iterrows():
 t=r.t;e=t+pd.Timedelta(seconds=r.elapsed)
 if e>music.end.max() or r.songs<10:continue
 controls=[]
 for days in [-14,-7,7,14]:
  a=t+pd.Timedelta(days=days);b=e+pd.Timedelta(days=days)
  if b>music.end.max() or a<df.t.min() or any(start<b and end>a for start,end in windows):continue
  v=repeat(a,b)
  if np.isfinite(v):controls.append(v)
 if controls:
  df.loc[i,'during']=repeat(t,e);df.loc[i,'other']=np.mean(controls)
df.to_csv('private/runs.csv',index=False)
