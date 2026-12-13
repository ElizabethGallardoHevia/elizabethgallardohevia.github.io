"""Run beside trusted local.p created by read.py. Save stdout as years.json."""
import numpy as np, json,pickle
runs={}
for s,a in pickle.load(open('local.p','rb')):
 if len(s)!=1 or not a:continue
 sport,sub,t,d,h,e=s[0]
 if sport!='running' or t.year<2025 or (d or 0)<804.672 or not h:continue
 if t not in runs or runs[t][0]<d:runs[t]=(d,h,sub,a)
targets=np.array([1609.344,5000,10000,21097.5,42195,50000,80467.2,100000])
out={}
for year in (2025,2026):
 speeds=[[] for _ in targets];fade=[];miles=hours=0
 for t,(d,h,sub,a) in runs.items():
  if t.year!=year:continue
  miles+=d/1609.344;hours+=h/3600
  if sub=='indoor_running':continue
  b=[((r[0]-t).total_seconds(),r[1]) for r in a if r[0] and r[1]!=None and r[4]]
  if len(b)<2:continue
  sec,x=np.array(b).T
  dt=np.diff(sec);dx=np.diff(x)
  if np.any(dt<=0) or np.any(dx<0) or np.any(dx>10*dt):continue
  for k,D in enumerate(targets):
   n=np.searchsorted(x,x[-1]-D,side='right')
   if not n:break
   j=np.searchsorted(x,x[:n]+D).clip(1,len(x)-1)
   end=sec[j-1]+(x[:n]+D-x[j-1])*dt[j-1]/dx[j-1]
   speeds[k].append(3.6*D/min(end-sec[:n]))
  if 5400<=sec[-1]<=9000 and sec[0]<=10 and all(max(dt[(sec[:-1]<end)&(sec[1:]>start)],default=999)<=15 for start,end in [(900,2100),(3900,5100)]):
   early,late=np.diff(np.interp([900,2100,3900,5100],sec,x))[[0,2]]
   if early>=2000 and late>=2000:fade.append(100*(1-late/early))
 out[year]=dict(miles=round(miles),hours=round(hours),best=[[round(max(v),2) if v else None,len(v)] for v in speeds],fade=[len(fade),*np.round(np.percentile(fade,[25,50,75]),1)])
print(json.dumps(out,indent=2))
