(()=>{
const css=el('style');css.textContent='#rv{position:fixed;inset:0;z-index:50;overflow:auto;background:#f3ecdf;padding:14px}#rv .in{max-width:640px;margin:0 auto}#rv .bar{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:10px}#rv pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#fff;border-radius:14px;padding:16px;font-family:inherit;font-size:16px;line-height:1.5;color:#2f342c}#rv .sel{outline:3px solid #6f8566}';document.head.append(css);
let all=false,day='';
const pages=()=>S.filter(x=>all||x.d==day).sort((a,b)=>a.d==b.d?a.p-b.p:a.d<b.d?-1:1);
function text(){
 const L=['Отчёт: тартиль, отработка техники чтения'];const nm=$('nm').value.trim();if(nm)L.push('Ученица: '+nm);
 const list=pages();[...new Set(list.map(x=>x.d))].forEach(d=>{const g=list.filter(x=>x.d==d);L.push('',ru(d)+' — отработано '+g.filter(done).length+' из '+g.length);
  g.forEach(x=>{L.push('','Стр. '+x.p+' — прочитано раз: '+x.n+(done(x)?' — отработана':''));
   if(x.n&&(x.e.length||x.k))L.push('Ошибок по разам: '+Array.from({length:x.n},(_,i)=>count(x,i+1)).join(', '));
   if(x.e.length){const f=x.e.filter(y=>y.fixed).length;L.push('Ошибок было: '+x.e.length+', отработано: '+f+', осталось: '+(x.e.length-f));
    x.e.forEach((y,i)=>{const at=[y.line&&'строка '+y.line,y.ayat&&'аят '+y.ayat,y.word&&'слово '+y.word].filter(Boolean).join(', ');L.push((i+1)+') '+(at?at[0].toUpperCase()+at.slice(1)+'. ':'')+'Ошибка: '+(y.what||'не записана'));if(y.note)L.push('    Что отрабатывала: '+y.note);L.push('    Результат: '+(y.fixed?'исправлено на '+y.fixed+'-м чтении':'ещё не исправлено'))})}
   else if(x.clean)L.push('Ошибок не было');
   if(x.memo)L.push('Заметки: '+x.memo)})});
 return L.join('\n')}
// A4 pages drawn on canvas, then wrapped into a PDF as JPEG images
function pdf(){
 const W=1240,H=1754,M=90,shots=[];let c,g,y;
 const sign=document.querySelector('img.rem');
 const next=()=>{c=document.createElement('canvas');c.width=W;c.height=H;g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,W,H);y=M};
 const close=()=>{if(sign&&sign.complete&&sign.naturalWidth){const w=200,h=w*sign.naturalHeight/sign.naturalWidth;g.drawImage(sign,W-M-w,H-h-30,w,h)}shots.push(atob(c.toDataURL('image/jpeg',.92).split(',')[1]))};
 next();
 text().split('\n').forEach((line,i)=>{
  const head=i==0,bold=head||/^(\d\d\.\d\d\.\d{4}|Стр\.)/.test(line),size=head?38:28,lh=size*1.45;
  if(!line){y+=20;return}
  g.font=(bold?'bold ':'')+size+'px Nunito, Arial, sans-serif';
  const rows=[];let row='';
  line.split(' ').forEach(word=>{const t=row?row+' '+word:word;if(g.measureText(t).width<=W-2*M){row=t;return}if(row)rows.push(row);row='';for(const ch of word){if(g.measureText(row+ch).width>W-2*M){rows.push(row);row=''}row+=ch}});
  rows.push(row);
  rows.forEach(r=>{if(y+lh>H-160){close();next()}g.font=(bold?'bold ':'')+size+'px Nunito, Arial, sans-serif';g.fillStyle=bold?'#46583f':'#22251f';g.textBaseline='top';g.fillText(r,M,y);y+=lh})});
 close();
 let out='%PDF-1.4\n';const off=[],obj=(n,b)=>{off[n]=out.length;out+=n+' 0 obj\n'+b+'\nendobj\n'};
 obj(1,'<</Type/Catalog/Pages 2 0 R>>');obj(2,'<</Type/Pages/Count '+shots.length+'/Kids['+shots.map((_,i)=>(3+i*3)+' 0 R').join(' ')+']>>');
 shots.forEach((j,i)=>{const n=3+i*3,draw_='q 595 0 0 842 0 0 cm /I Do Q';
  obj(n,'<</Type/Page/Parent 2 0 R/MediaBox[0 0 595 842]/Resources<</XObject<</I '+(n+2)+' 0 R>>>>/Contents '+(n+1)+' 0 R>>');
  obj(n+1,'<</Length '+draw_.length+'>>\nstream\n'+draw_+'\nendstream');
  obj(n+2,'<</Type/XObject/Subtype/Image/Width '+W+'/Height '+H+'/ColorSpace/DeviceRGB/BitsPerComponent 8/Filter/DCTDecode/Length '+j.length+'>>\nstream\n'+j+'\nendstream')});
 const x=out.length;out+='xref\n0 '+off.length+'\n0000000000 65535 f \n'+off.slice(1).map(o=>String(o).padStart(10,'0')+' 00000 n \n').join('')+'trailer\n<</Size '+off.length+'/Root 1 0 R>>\nstartxref\n'+x+'\n%%EOF';
 return new File([Uint8Array.from(out,ch=>ch.charCodeAt(0))],'Otchet_tartil_'+(all?'vse':day)+'.pdf',{type:'application/pdf'})}
function open(){
 day=S[cur].d;all=false;
 const v=el('div');v.id='rv';const box=el('div');box.className='in';v.append(box);
 const msg=el('p'),pre=el('pre');msg.setAttribute('role','status');
 const btn=(t,f,cls)=>{const b=el('button',t);if(cls)b.className=cls;b.onclick=f;return b};
 const bar=(...k)=>{const d=el('div');d.className='bar';d.append(...k);return d};
 const b1=btn('За '+ru(day),()=>show(false)),b2=btn('За всё время',()=>show(true));
 const show=a=>{all=a;pre.textContent=text();b1.classList.toggle('sel',!a);b2.classList.toggle('sel',a);msg.textContent=''};
 const send=btn('Отправить PDF',async()=>{const f=pdf();
  if(navigator.canShare&&navigator.canShare({files:[f]})){try{await navigator.share({files:[f]})}catch(e){if(e.name!='AbortError')save_(f)}}else save_(f)},'main');
 const save_=f=>{const a=el('a');a.href=URL.createObjectURL(f);a.download=f.name;a.click();msg.textContent='PDF сохранён в «Загрузки». Прикрепите его в сообщении преподавателю.'};
 const copy=btn('Скопировать текст',async()=>{try{await navigator.clipboard.writeText(pre.textContent);msg.textContent='Скопировано. Откройте чат с преподавателем и вставьте.'}catch(e){const r=document.createRange();r.selectNodeContents(pre);getSelection().removeAllRanges();getSelection().addRange(r);msg.textContent='Текст выделен: нажмите «Скопировать».'}});
 box.append(bar(btn('← Назад',()=>v.remove()),b1,b2),bar(send,copy),msg,pre);document.body.append(v);show(false)}
$('rep').onclick=open;
})();
