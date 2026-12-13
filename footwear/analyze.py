"""Run beside trusted local.p only. No individual data exported."""
import pickle,statistics as st,collections,json
runs={}
for sessions,a in pickle.load(open('local.p','rb')):
 if len(sessions)!=1 or not a:continue
 sport,sub,t,d,h,e=sessions[0]
 if sport!='running' or t.year<2025 or (d or 0)<804.672 or not h:continue
 if t not in runs or runs[t][0]<d:runs[t]=(d,h,sub,a)
w=collections.defaultdict(list)
for t,(d,h,sub,a) in runs.items():
 if sub not in (None,'generic'):continue
 for i in range(600,2400,300):
  b=a[i:i+301]
  if len(b)!=301 or not all(all(v!=None for v in x[:4]) and x[4] for x in b):continue
  if any((x[0]-t).total_seconds()!=i+j for j,x in enumerate(b)):continue
  hr=[x[2] for x in b];alt=[x[3] for x in b]
  v=[(b[j+60][1]-b[j][1])*.06 for j in range(0,300,60)]
  if max(alt)-min(alt)>6 or max(hr)-min(hr)>12 or min(v)<6 or max(v)>24 or st.stdev(v)>.05*st.mean(v):continue
  w[t].append((st.median(hr),st.mean(v)))
band=collections.Counter(int(h//10)*10 for a in w.values() for h,v in a).most_common(1)[0][0]
print(len(runs),min(runs),max(runs),band,len(w))
q=collections.defaultdict(list)
for t,a in w.items():
 vals=[v for h,v in a if band<=h<band+10]
 if vals:q[f'{t.year} Q{(t.month-1)//3+1}'].append(st.median(vals))
rows=[]
for k,a in sorted(q.items()):
 if len(a)>=5:
  lo,m,hi=st.quantiles(a,method='inclusive')
  rows.append([k,len(a),round(lo,2),round(m,2),round(hi,2)])
out=dict(band=band,runs=len(runs),miles=round(sum(d for d,*_ in runs.values())/1609.344),hours=round(sum(h for d,h,*_ in runs.values())/3600),long=sum(d>42195 for d,*_ in runs.values()),quarters=rows)
print(out)
json.dump(out,open('performance.json','w'),indent=2)
