import fitdecode as f,zipfile,sys,io,pickle
from multiprocessing import Pool
def read(n):
 with zipfile.ZipFile(sys.argv[1]) as z, f.FitReader(io.BytesIO(z.read(n))) as r:
  a=[];s=[]
  for m in r:
   if isinstance(m,f.FitDataMessage) and m.name in ('record','session'):
    d={v.name:v.value for v in m.fields}
    if m.name=='record':
     a.append((d.get('timestamp'),d.get('distance'),d.get('heart_rate'),d.get('enhanced_altitude',d.get('altitude')),d.get('position_lat')!=None,d.get('temperature')))
    else:s.append(tuple(d.get(k) for k in 'sport sub_sport start_time total_distance total_timer_time total_elapsed_time'.split()))
  return s,a
if __name__=='__main__':
 with Pool(6) as pool:pickle.dump(pool.map(read,zipfile.ZipFile(sys.argv[1]).namelist(),chunksize=3),open('local.p','wb'))
