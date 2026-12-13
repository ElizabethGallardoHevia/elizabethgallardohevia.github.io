const $=id=>document.getElementById(id), set=(id,html)=>$(id).innerHTML=html
const pink='#bf1757', ink='#181916', gray='#878780'
const svg=(w,h,body,title)=>`<svg viewBox="0 0 ${w} ${h}" role="img" aria-label="${title}">${body}</svg>`
const line=(x,y,u,v,c='#deded9',s=1)=>`<path d="M${x} ${y}L${u} ${v}" stroke="${c}" stroke-width="${s}"/>`
const txt=(x,y,t,size=14,c=ink,a='middle')=>`<text x="${x}" y="${y}" font-size="${size}" fill="${c}" text-anchor="${a}">${t}</text>`
const dot=(x,y,r,c,stroke=c)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" stroke="${stroke}" stroke-width="2"/>`
const colors=['#e3e5da','#ffcd80','#ee794d','#a41351']
const zones=['Toe','Lateral forefoot','Medial forefoot','Midfoot','Lateral heel','Medial heel']
const outline='M66 4 C95 7 99 56 92 95 S75 137 84 174 Q97 250 50 246 C5 242 23 188 17 146 C8 103 -4 69 14 36 Q36 0 66 4Z'
function sole(id,right,g,base='#343834'){
 let pads=''
 for(let i=0;i<16;i++)for(let j=0;j<4;j++){
  const region=i<3?0:i<8?1+(j>=2):i<11?3:4+(j>=2)
  pads+=`<rect x="${j*25+2}" y="${i*15+5}" width="22" height="12" rx="4" fill="${g?colors[g[region]]:base}" transform="rotate(${j<2?-10:10} ${j*25+13} ${i*15+11})"/>`
 }
 return `<g transform="${right?'translate(100 0) scale(-1 1)':''}"><clipPath id="${id}"><path d="${outline}"/></clipPath><path d="${outline}" fill="#f7f5ee" stroke="#bbb"/><g clip-path="url(#${id})">${pads}<path d="M49 25Q63 80 44 150T50 228" fill="none" stroke="#faf9f5" stroke-width="5"/></g></g>`
}
let hero=''
for(let i=0;i<16;i++)hero+=`<g transform="translate(${i%8*111} ${Math.floor(i/8)*284})">${sole('h'+i,i%2,null,['#303737','#576d66',pink,'#383435','#985035','#263232','#798684','#342f33'][i>>1])}</g>`
set('cover',svg(700,670,`<g transform="translate(-145 140) rotate(-14)">${hero}</g>`,'Illustration of eight pairs of shoes'))
const demo=cfg.mode==='demo'
let current=Object.keys(inventory)[0],mapped=true
function atlas(){
 const pair=inventory[current], sides=wear[current], vals=sides.map(x=>demo?x:x?.grades||Array(6).fill(null))
 set('label','01 &nbsp; / &nbsp; '+(demo?'SYNTHETIC DEMO · schematic soles and invented grades · no photographs yet':'Photographs · manually graded regions'))
 $('plain').textContent=demo?'Schematic':'Photo'
 for(const b of $('pairs').children)b.setAttribute('aria-pressed',b.textContent===current)
 $('map').setAttribute('aria-pressed',mapped);$('plain').setAttribute('aria-pressed',!mapped)
 set('model',pair.model);set('meta',current+' · Acquired '+(pair.year??'—')+' · Rotation '+(pair.active==null?'unconfirmed':pair.active?'yes':'no'))
 set('feet',sides.map((x,i)=>{
 let body=demo?sole('f'+i,i,mapped?x:null):x?`<image width="100" height="250" href="data:image/webp;base64,${x.image}"/>`:''
 if(!demo&&x&&mapped)body+= [[50,25],[26,83],[74,83],[50,143],[35,208],[65,208]].map(([u,v],j)=>x.grades[j]==null?'':dot(i?100-u:u,v,8,colors[x.grades[j]],'white')).join('')
 return '<div>'+svg(100,250,body,'Outsole, regional values in table')+(i?'Right':'Left')+(x?'':' unavailable')+'</div>'
 }).join(''))
 set('regions','<tr><th>Region</th><th>L</th><th>R</th></tr>'+zones.map((z,j)=>'<tr><td>'+z+'</td>'+vals.map(a=>'<td><b style="background:'+colors[a[j]]+'"></b>'+(a[j]??'—')+'</td>').join('')+'</tr>').join(''))
 let dif=zones.map((z,j)=>vals.every(a=>a[j]!=null)?Math.abs(vals[0][j]-vals[1][j]):-1),m=Math.max(...dif)
 set('difference',(demo?'Demo · ':'')+(m<0?'No comparable regions':m===0?'All comparable grades match':'Largest grade gap ('+m+') in '+zones.filter((z,j)=>dif[j]===m).join(', ').toLowerCase()))
}
for(let k in inventory){let b=document.createElement('button');b.textContent=k;b.onclick=()=>{current=k;atlas()};$('pairs').append(b)}
$('map').onclick=()=>{mapped=true;atlas()};$('plain').onclick=()=>{mapped=false;atlas()};atlas()
const effective=(L,K)=>L*K/(L+K),pct=x=>(x>0?'+':'')+x.toFixed(1)+'%'
function model(){
 let L=+$('leg').value,K=+$('shoe').value,R=cfg.reference,k=effective(L,K),ref=effective(L,R),S=L/(L+K)
 set('sv',K+' kN/m');set('lv',L+' kN/m');set('answer',k.toFixed(2)+' kN/m')
 set('delta','Against '+R+' kN/m at this leg setting, the shoe changes by <strong>'+pct(100*(K/R-1))+'</strong> and the system by <strong>'+pct(100*(k/ref-1))+'</strong> from '+ref.toFixed(2)+' kN/m. Local sensitivity S = '+S.toFixed(3)+'.')
 let x=v=>40+v,y=v=>230-v*5,p=''
 for(let n=0;n<=40;n+=10)p+=line(40,y(n),400,y(n))+txt(28,y(n)+5,n)
 for(let n=0;n<=360;n+=90)p+=txt(x(n),250,n)
 for(let a of [10,20,30,40,L]){
 let pts=Array.from({length:181},(_,i)=>x(2*i)+','+y(effective(a,2*i)))
 p+='<polyline fill="none" stroke="'+(a===L?pink:'#bbb')+'" stroke-width="'+(a===L?3:1.4)+'" points="'+pts.join(' ')+'"/>'
 }
 for(let a of [10,20,30,40])p+=txt(420,y(effective(a,360))+4,a)
 set('curve',svg(442,286,p+txt(40,16,'System (kN/m)',14,ink,'start')+txt(220,278,'Shoe stiffness (kN/m)')+dot(x(R),y(ref),6,'white',ink)+dot(x(K),y(k),5,pink),'Effective stiffness by shoe stiffness'))
 let joint=254-800/K,top=joint-146+130/L
 function spring(a,b,name,c){
 let d='M60 '+a
 for(let j=1;j<12;j++)d+=' L'+(60+(j%2?10:-10))+' '+(a+(b-a)*j/12)
 let mid=(a+b)/2
 return line(36,b,135,b,ink,2)+`<path d="${d} L60 ${b}" fill="none" stroke="${c}" stroke-width="2"/><path d="M108 ${a}V${mid}m-9 0h18m-20 -9v22h22v-22m-11 22V${b}" fill="none" stroke="${gray}" stroke-width="2"/>`+txt(148,mid,name,15,c,'start')
 }
 set('rig',svg(245,360,`<rect x="36" y="${top-49}" width="99" height="49" rx="8" fill="${ink}"/>`+txt(85,top-19,'Mass m',16,'white')+spring(top,joint,'Leg '+L,ink)+spring(joint,329,'Shoe '+K,pink)+txt(86,350,'Rigid ground')+txt(150,30,'kN/m'), 'Series leg and shoe with parallel dampers, schematic only'))
}
$('shoe').oninput=$('leg').oninput=model
$('reset').onclick=()=>{$('shoe').value=cfg.shoe;$('leg').value=cfg.leg;model()};$('reset').click()
function trend(){
 const q=data.quarters,w=Math.max(320,$('trend').clientWidth),dx=(w-44)/q.length,y=v=>260-(v-11)*100
 let p=txt(8,18,'Speed (km/h)',14,ink,'start')
 for(let v=11;v<=13.5;v+=.5)p+=line(39,y(v),w,y(v))+txt(32,y(v)+4,v,12,ink,'end')
 let path=''
 q.forEach(([date,n,l,m,h],i)=>{
 let x=44+(i+.5)*dx
 path+=(i?'L':'M')+x+' '+y(m)
 p+=line(x,y(l),x,y(h),'#e3a1ba',Math.min(14,dx*.35))+dot(x,y(m),4,pink)+txt(x,282,date.slice(-2),13)+txt(x,304,n,13)
 if(i%4===1)p+=txt(x+dx/2,331,date.slice(0,4),15)
 if(i===4)p+=line(x-dx/2,24,x-dx/2,335,gray)
 })
 set('trend',svg(w,345,p+txt(22,304,'n')+'<path d="'+path+'" fill="none" stroke="'+pink+'" stroke-width="2"/>','Quarterly speed and interquartile ranges, data table below'))
}
set('caption','03 &nbsp; / &nbsp; COROS observations · '+data.band+'–'+(data.band+9)+' bpm · '+data.quarters.reduce((n,a)=>n+a[1],0)+' runs')
set('values','<tr><th>Quarter</th><th>n</th><th>P25</th><th>Median</th><th>P75</th></tr>'+data.quarters.map(r=>'<tr>'+r.map(x=>'<td>'+x+'</td>').join('')+'</tr>').join(''))
set('stats',[[data.runs,'runs'],[data.miles.toLocaleString('en-US'),'miles'],[data.hours,'timer hours'],[data.long,'runs >42.195 km'],[2023,'oldest pairs'],[0,'reported injuries']].map(([n,l])=>'<div><b>'+n+'</b>'+l+'</div>').join(''))
trend();window.addEventListener('resize',trend)
