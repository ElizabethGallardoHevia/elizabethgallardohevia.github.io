from pathlib import Path
from html import escape
import pandas as pd,numpy as np
D=pd.read_csv('private/runs.csv',parse_dates=['t'])
P=Path('site/figures');P.mkdir(exist_ok=True)
pink='#be1656';ink='#20221e';gray='#deded7'
def txt(x,y,s,size=16,a='start',color=ink,b=400):
 return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{a}" fill="{color}" font-weight="{b}">{escape(str(s))}</text>'
def rect(x,y,w,h,c=ink):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'
def dot(x,y,r,c):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def bars(labels,values,fmt,top=None):
 s='';step=226/len(labels)
 for i,(l,v) in enumerate(zip(labels,values)):
  y=65+step*i
  s+=txt(22,y,l)+txt(378,y,fmt(v),18,'end',pink,700)+rect(22,y+10,356,10,gray)+rect(22,y+10,356*v/(top or max(values)),10,pink if v==max(values) else ink)
 return s
def hero(value,sub):return txt(20,113,value,74,'start',pink,700)+txt(23,142,sub,17)
figures={}
def fig(name,title,unit,s,caption,alt):
 (P/(name+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 290" width="1000" height="725" font-family="Arial,sans-serif"><title>{escape(title)}</title><desc>{escape(alt)}</desc>'+rect(0,0,400,290,'#f8f7f2')+txt(22,30,unit.upper(),13,'start',ink,700)+s+'</svg>')
 figures[name]=f'<article><h4>{title}</h4><a href="figures/{name}.svg"><img src="figures/{name}.svg" alt="{escape(alt)}" width="400" height="290"></a><p>{caption}</p></article>'
def ci(x,fun=np.mean):
 return np.percentile(fun(np.random.default_rng(12).choice(x,(10000,len(x))),axis=1),[2.5,97.5])
m=D.dropna(subset=['during','other']);delta=m.during-m.other;lo,hi=ci(delta)
v=[m.during.mean(),m.other.mean()]
s=hero(f'+{delta.mean():.1f} pts','in back-to-back repeats')
for i,l in enumerate(['On a run','Other weeks']):
 y=187+i*55;s+=txt(22,y,l)+txt(378,y,f'{v[i]:.1f}%',18,'end',ink,700)+rect(22,y+9,356,12,gray)+rect(22,y+9,3.56*v[i],12,[pink,ink][i])
a=fig('repeat','Do I hit repeat more on a run?','Mean share of adjacent plays',s,f'Across {len(m)} matched runs, the same track came up twice in a row {v[0]:.1f}% of the time, versus {v[1]:.1f}% in comparison windows. The paired difference was {delta.mean():.1f} percentage points (bootstrap 95% interval {lo:.1f} to {hi:.1f}). Playlist choice could explain the gap.',f'Consecutive repeats during runs {v[0]:.1f}%, comparison {v[1]:.1f}%.')
def distribution(k,title,unit,note):
 x=D[k].dropna();lo,hi=ci(x,np.median);q=x.quantile([.25,.75]).values
 s=hero(f'{x.median():+g} {unit}','median change within a run')
 bound=int(np.ceil(abs(x).max()/5)*5);xx=lambda v:200+v*165/bound
 s+=rect(199,165,2,75,gray)
 counts,edges=np.histogram(x,bins=np.arange(-bound,bound+2,2))
 for j,count in enumerate(counts):
  h=72*count/max(counts)
  s+=rect(xx(edges[j])+0.5,238-h,330/bound-1,h,pink if edges[j]>=0 else ink)
 s+=txt(22,162,f'Peak: {max(counts)} runs',13)
 for val in [-bound,0,bound]:s+=txt(xx(val),265,val,15,'middle')
 return fig(k,title,'Minute 50–60 minus 10–20 · '+unit,s,f'At 3.0–3.3 m/s, the middle half of {len(x)} changes ran from {q[0]:g} to {q[1]:g} {unit}. The median’s 95% bootstrap interval was {lo:g} to {hi:g} {unit}. '+note,f'Histogram of runs in two-unit bins. Median change {x.median():g} {unit}. Pink includes zero and increases.')
distribution('hr','Does my pulse climb at a similar speed?','bpm','A single average hides runs moving in opposite directions. Heat and grade remain uncontrolled.')
distribution('w','What happens to watch power after 50 minutes?','W','This is a device estimate. Slope, wind and small speed differences could shift it without any change in efficiency.')
def pace(v):
 m,s=divmod(round(v),60);return f'{m}:{s:02}'
r=D[(D.t.dt.strftime('%Y%m%d')=='20260516')].nlargest(1,'mi').iloc[0]
v=r[list('abcd')].to_numpy(float)
s=''
for i,p in enumerate(v):
 x=30+i*90;y=235-155*p/max(v)
 s+=rect(x,y,67,235-y,pink if i==2 else ink)+txt(x+33,y-10,pace(p),19,'middle')+txt(x+33,263,f'Q{i+1}',15,'middle')
a=fig('keys','Where did my pace change most at Keys100?','Minutes / mile · equal distances',s,f'I stopped at mile 87. The biggest shift came heading into the third quarter of my recording, from {pace(v[1])} to {pace(v[2])} per mile. That’s where I’d look first in my crew notes. Each bar covers about {r.mi/4:.1f} miles.','Quarter paces in minutes per mile: '+', '.join(map(pace,v)))
g=D.groupby(pd.cut(D.mi,[3,6,10,15,26]),observed=True).change.agg(['count','median'])
labels=[f'{k.left}–{k.right} mi  ·  {int(o["count"])} runs' for k,o in g.iterrows()]
s=''
for i,(l,v) in enumerate(zip(labels,g['median'])):
 y=65+i*55;w=150*v/max(abs(g['median']))
 s+=txt(22,y,l)+txt(378,y,f'{v:+.1f}%',17,'end')+rect(199,y+5,2,22,ink)+rect(200+min(w,0),y+10,abs(w),12,pink if v>0 else ink)
b=fig('splits','How much does my pace shift by the finish?', 'Median pace change · Q4 vs Q1',s,f'In the 10–15 mile group, {(D[D.mi.between(10,15,inclusive="right")].change.dropna()>0).mean():.0%} of runs ended slower than they began. Positive values mean more time per mile. Warm-ups, cooldowns and planned intervals all count.','Median change in time per mile: '+', '.join(f'{l} {v:+.1f}%' for l,v in zip(labels,g['median'])))
x=D[(D.mi>6)&(D.mi<=10)&(D.pace.between(300,900))].copy()
x['period']=x.t.dt.strftime('%Y')+' H'+np.where(x.t.dt.month<=6,'1','2')
g=x.groupby('period').pace.agg(['median','size']);g=g[g['size']>=10]
s=''
for i,(k,o) in enumerate(g.iterrows()):
 y=75+i*54;u=x[x.period==k].pace;f=lambda v:145+(v-x.pace.min())*170/(x.pace.max()-x.pace.min())
 s+=txt(18,y,k)+txt(115,y,int(o['size']),14,'middle')+rect(f(u.quantile(.25)),y-6,f(u.quantile(.75))-f(u.quantile(.25)),5,ink)+dot(f(o['median']),y-4,7,pink)+txt(380,y,pace(o['median']),17,'end')
c=fig('season','My six-to-ten-mile benchmark','Half-year   /   runs   /   min per mile',s,f"Pink marks the median timer pace. The median moved from {pace(g.iloc[0]['median'])} to {pace(g.iloc[2]['median'])}, then back to {pace(g.iloc[-1]['median'])}. Each line spans the middle half of runs, with faster times to the left. Changes in workout mix or indoor mileage can move that dot.",'Median minutes per mile: '+', '.join(f'{k} {pace(v)}' for k,v in g['median'].items()))

r=D.nlargest(1,'loop').iloc[0];n=int(r.loop)
s=hero(f'{n}×','consecutive plays')
cols=int(np.ceil(n/4))
for j in range(n):s+=dot(32+336*(j%cols)/(cols-1),174+27*(j//cols),min(8,135/cols),pink)
a=fig('loop','One run. One song. How many times?','One dot per qualifying play',s,f'On a {r.mi:.1f}-mile run, “{escape(r.title)}” took {n} consecutive spots in my Spotify history. That’s my longest streak inside a recorded run. Short skips are filtered out.',f'{n} plays of the same song in a row.')
r=D.nlargest(1,'mi').iloc[0];s=hero(f'{r.mi:.1f} mi','in one watch recording')
for j in range(4):
 amount=np.clip(r.mi/26.21875-j,0,1)
 s+=rect(22,167+j*25,356,14,gray)+rect(22,167+j*25,356*amount,14,pink if j==3 else ink)
b=fig('distance','How many marathons fit in one run?','Each row is one marathon',s,f'My longest recorded run lasted {r.elapsed/3600:.1f} hours from start to stop. After three marathons, there were still {r.mi-3*26.21875:.1f} miles to go. Watch distance can differ from the official course.',f'{r.mi/26.21875:.2f} marathons.')
g=D[D.t.dt.year==2025].groupby(D.t.dt.month).mi.sum().reindex(range(1,13),fill_value=0)
import calendar
s=''
for i,v in enumerate(g):
 x=22+i%4*90;y=51+i//4*76
 s+=rect(x,y,84,70,pink if v==g.max() else gray)+txt(x+42,y+22,calendar.month_abbr[i+1],14,'middle','white' if v==g.max() else ink)+txt(x+42,y+52,round(v),24,'middle','white' if v==g.max() else ink,700)
c=fig('calendar','A year measured in miles','2025 · miles by month',s,f'{calendar.month_name[g.idxmax()]} alone accounted for {g.max()/g.sum():.0%} of my recorded miles in 2025. That month averaged {g.max()/calendar.monthrange(2025,g.idxmax())[1]:.1f} miles per calendar day, rest days included.','Monthly mileage: '+', '.join(f'{calendar.month_abbr[i]} {v:.0f}' for i,v in g.items()))

methods=f'''<p>One athlete, {len(D)} runs, {D.t.min():%B %Y} to {D.t.max():%B %Y}. Of 696 COROS files, 651 were labeled running. I kept sessions of at least half a mile with samples and positive timer time, retaining the longest distance at identical starts. Indoor and outdoor runs are pooled. Some FIT field definitions triggered size warnings. Sensor coverage varies.</p>
<p>Distance quarters use sample counts as seconds where cumulative distance is monotone, agrees with the summary within 3%, and sample count agrees with timer seconds within 2%. Pauses may be omitted. Pace benchmarks use runs above 6 through 10 miles at 5–15 min/mi. H1 and H2 are calendar halves with at least ten observations. Dates use UTC.</p>
<p>Sensor comparisons use 1–3 hour runs near one sample per timer second, with at least 120 readings in the speed band in each window. The histograms group differences between two medians in bins of two units. Pink starts at zero. These are sample-based minutes. Neither terrain nor exact speed is matched.</p>
<p>Spotify extended history ends November 19, 2026. I removed duplicate rows on the retained fields and kept track IDs with 30 seconds to 20 minutes of play. I estimated start by subtracting play time from the UTC end and required both inside the session, including breaks. Offline logging, skips and pauses can distort alignment. Playback does not establish who listened.</p>
<p>Repeat rates compare adjacent track IDs in windows of at least ten plays. Each run is paired with the mean of available windows at the same UTC time and duration one or two weeks either side, excluding overlap with retained running sessions. Other exercise is possible. Each pair counts equally. Intervals use 10,000 run-level bootstrap resamples. Shared windows and serial dependence may make them too narrow. These exploratory associations cannot establish cause or predict another runner’s response.</p>
<p>Open any figure for its scalable original. Track photo by Finisher’s Focus.</p>'''
def publish(figures,methods):
 import re
 pars=re.findall(r'<p>.*?</p>',methods,re.S)
 for filename,keys,indices in [('on-repeat',['repeat','loop'],[0,3,4]),('start-to-finish',['keys','distance','splits'],[0,1]),('holding-steady',['hr','w','season','calendar'],[0,1,2])]:
  mark='music' if filename=='on-repeat' else 'figures'
  path=Path(filename+'.html')
  s=path.read_text()
  parts=[]
  for key in keys:
   html=figures[key]
   title,img,para=re.fullmatch(r'<article>(<h4>.*?</h4>)(.*?)(<p>.*?</p>)</article>',html,re.S).groups()
   parts.append('<article><div>'+title+para+'</div>'+img+'</article>')
  parts.append('<details><summary>Data &amp; methods</summary>'+''.join(pars[i] for i in indices)+'</details>')
  path.write_text(s.split('<!--'+mark+'-->')[0]+'<!--'+mark+'-->'+''.join(parts)+'<!--/'+mark+'-->'+s.split('<!--/'+mark+'-->')[1])
import os
os.chdir('site')
Path('index.html').write_text(Path('research/page.html').read_text())
publish(figures,methods)
