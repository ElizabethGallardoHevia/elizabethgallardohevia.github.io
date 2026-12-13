const labels=['1 mi','5 km','10 km','Half','Marathon','50 km','50 mi','100 km'],teal='#146c68'
function group(id,fn,start){
 const buttons=Array.from($(id).children)
 buttons.forEach((b,i)=>b.onclick=()=>{buttons.forEach(c=>c.setAttribute('aria-pressed',b===c));fn(i)})
 buttons[start].click()
}
function view(f){
 $('past').hidden=f;$('future').hidden=!f
 $('history').setAttribute('aria-pressed',!f);$('pairsView').setAttribute('aria-pressed',f)
 if(!f)trend()
}
$('history').onclick=()=>view(false);$('pairsView').onclick=()=>view(true)
group('histTabs',i=>{['speed','heart','late'].forEach((id,j)=>$(id).hidden=i!==j);if(i===1)trend()},0)
view(false)
let pathChart=txt(42,22,'km/h',15,ink,'start')+txt(550,22,'● 2025',16,teal)+txt(650,22,'● 2026',16,pink)
const px=i=>63+i*88,py=v=>285-(v-8)*27
for(let v=8;v<=16;v+=2)pathChart+=line(40,py(v),706,py(v))+txt(20,py(v)+5,v)
labels.forEach((s,i)=>{pathChart+=txt(px(i),311,s,14);$('distance').add(new Option(s,i))})
for(let yr of [2025,2026]){
 let c=yr===2025?teal:pink
 years[yr].best.forEach(([v,n],i)=>{
 if(i)pathChart+=line(px(i-1),py(years[yr].best[i-1][0]),px(i),py(v),c,2)
 pathChart+=dot(px(i),py(v),4,c)
 })
}
function selectDistance(){
 let i=+$('distance').value,[v,n]=years[2025].best[i],[u,m]=years[2026].best[i]
 set('profile',svg(720,328,line(px(i),36,px(i),287,'#f6e6ec',32)+pathChart,'Annual best GPS speeds by distance'))
 set('readout',labels[i]+' · <b>'+pct(100*(u/v-1))+'</b> speed<br>2025 &nbsp; '+v.toFixed(2)+' km/h · '+n+' runs<br>2026 &nbsp; '+u.toFixed(2)+' km/h · '+m+(m===1?' run':' runs'))
}
$('distance').value=2;$('distance').onchange=selectDistance;selectDistance()
set('annual','<tr><th>Distance</th><th>2025 km/h (n)</th><th>2026 km/h (n)</th></tr>'+labels.map((l,i)=>'<tr><td>'+l+'</td>'+[2025,2026].map(y=>'<td>'+years[y].best[i][0].toFixed(2)+' ('+years[y].best[i][1]+')</td>').join('')+'</tr>').join(''))
const fx=v=>170+v*18
let bars=''
for(let v=-5;v<=25;v+=5)bars+=line(fx(v),25,fx(v),145,v? '#ddd':ink)+txt(fx(v),167,v+'%')
;[2025,2026].forEach((yr,i)=>{let [n,l,m,h]=years[yr].fade,y=56+62*i,c=i?pink:teal
bars+=txt(33,y+5,yr,16)+line(fx(l),y,fx(h),y,c,4)+dot(fx(m),y,7,c)+txt(fx(m),y-15,m+'%',16,c)})
set('fade',svg(680,185,bars,'Median slowdown and interquartile ranges'))
const fixtures=[[12.1,72,144,17.4],[11.8,69,158,18.3],[12.2,74,119,17.2],[11.9,67,102,16.9],[12.3,78,184,18.2],[12,73,165,17.6],[12.1,75,176,18.4],[11.7,68,130,16.8]]
const samples=Object.keys(inventory).map((id,i)=>{
 let [v,r,k,e]=fixtures[i],w=wear[id].flat().reduce((a,b)=>a+b,0)/36*100
 return {id,v,r,k,e,w,c:i<4?teal:i<7?pink:'#89541f',ref:i<4?[12,76]:i<7?[12.2,79]:[11.9,74]}
}).sort((a,b)=>a.w-b.w)
samples.forEach(s=>$('pick').add(new Option(s.id,s.id)))
const questions=['Does visible wear predict speed?','Does the foam still return energy?','How closely does the system follow the model?','What changes first?']
const methods=['Compare treadmill speed at a controlled heart rate against visible abrasion. Each point represents one pair.','Energy return = 100 × unloading work / loading work. Compare this with outsole grades to test whether visible and mechanical deterioration track together.','The grey line holds leg stiffness at 20 kN/m. Points illustrate independent system measurements against the passive series prediction.','Pairs are ordered by abrasion, left to right. Condition is 100 minus the wear index. Energy return and speed are percentages of hypothetical unworn same-model values. Select the measures to overlay.']
const limits=['Heart-rate drift and day-to-day variation may mask small differences.','Foam composition and test conditions matter. Vertical stiffness and energy return measure different properties.','Deviation could reflect measurement error, model simplifications or biological regulation. It cannot establish compensation.','These scores have different meanings. Equal percentages do not imply equal functional loss. The soles are illustrations.']
let mode=3
function draw(){
 let p='',s=samples.find(a=>a.id===$('pick').value)
 if(mode===3){
 const y=v=>300-v*2.45
 for(let v=0;v<=100;v+=20)p+=line(43,y(v),699,y(v))+txt(21,y(v)+4,v+'%',12)
 samples.forEach((a,i)=>{
 let x=81+i*82
 if(a===s)p+='<rect x="'+(x-33)+'" y="27" width="66" height="369" fill="#efece4" opacity=".65"/>'
 p+='<g transform="translate('+(x-13)+' 310) scale(.26)">'+sole('sample'+i,false,wear[a.id][0])+'</g>'+txt(x,392,a.id,13)
 ;[100-a.w,100*a.r/a.ref[1],100*a.v/a.ref[0]].forEach((v,j)=>{if($('metric'+j).checked)p+=dot(x+(j-1)*12,y(v),5,['#89541f',teal,pink][j])})
 })
 p+=txt(365,420,'Less visible wear     →     More visible wear',15)
 }else{
 let [lo,hi]=[[11.5,12.5],[60,80],[15,20]][mode],x=v=>60+600*(mode===2?(v-80)/120:v/100),y=v=>280-230*(v-lo)/(hi-lo)
 for(let j=0;j<=5;j++){
 let v=lo+(hi-lo)*j/5
 p+=line(60,y(v),660,y(v))+txt(35,y(v)+5,+v.toFixed(1))+txt(60+j*120,304,mode===2?80+j*24:j*20)
 }
 p+=txt(60,22,['Speed (km/h)','Energy return (%)','System stiffness (kN/m)'][mode],15,ink,'start')+txt(360,338,mode===2?'Shoe stiffness (kN/m)':'Visible wear index',15)
 if(mode===2)for(let k=80;k<200;k++)p+=line(x(k),y(effective(20,k)),x(k+1),y(effective(20,k+1)),gray,2)
 for(let a of [...samples.filter(a=>a!==s),s])p+=dot(x(mode===2?a.k:a.w),y([a.v,a.r,a.e][mode]),a===s?8:5,a.c,a===s?ink:'white')
 }
 set('shoegraph',svg(720,mode===3?434:355,p,'Synthetic illustration. Choose a pair for numbers.'))
 set('inspect','<b>Demo · '+s.id+'</b> · Wear '+s.w.toFixed(1)+'/100 · '+s.v+' km/h · '+s.r+'% energy return · Shoe '+s.k+' kN/m · System '+s.e+' kN/m')
}
$('pick').onchange=draw
group('options',i=>{
 mode=i;set('question',questions[i]);set('method',methods[i]);set('caution',limits[i])
 set('key',i===3?['Condition','Energy return','Speed'].map((l,j)=>'<label style="color:'+['#89541f',teal,pink][j]+'"><input id="metric'+j+'" type="checkbox" checked> '+l+'</label>').join(''):'<b style="color:#146c68">● Nimbus 25</b> &nbsp; <b style="color:#bf1757">● Nimbus 26</b> &nbsp; <b style="color:#89541f">● Cumulus 26</b>')
 $('key').onchange=draw;draw()
},3)
