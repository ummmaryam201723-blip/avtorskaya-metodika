(()=>{
const U='https://rdofqxvwhsxiehzotomn.supabase.co',P='sb_publishable_2mbY3lyqwPEagiwuSMZhVg_pN3UgUlh',SK=K+'_sess',OK=K+'_owner';
const get=k=>{try{return JSON.parse(localStorage.getItem(k))}catch(e){return null}},put=(k,v)=>{try{v==null?localStorage.removeItem(k):localStorage.setItem(k,JSON.stringify(v))}catch(e){}};
let ses=get(SK),busy=null,again=false,timer=0,teacher=false;
const box=el('section');box.id='acc';
box.innerHTML='<h2>Вход</h2><div id="out_"><p><small>Можно и без входа: тогда записи хранятся только на этом устройстве. Войдите, чтобы записи сохранялись в базе. Их видите вы и преподаватель.</small></p><label>Почта<input id="em" type="email" autocomplete="email"></label><label>Пароль (не короче 6 знаков)<input id="pw" type="password" autocomplete="current-password"></label><div class="row"><button class="main" id="li">Войти</button><button id="su">Зарегистрироваться</button></div><p><small>Забыли пароль — напишите преподавателю.</small></p></div><div id="in_" hidden><p id="who"></p><button id="lo">Выйти</button></div><p id="am" role="status"></p><div id="tch" hidden><h2>Записи учениц</h2><button id="ts">Показать</button><div id="tl"></div></div>';
$('nm').closest('section').after(box);
const say=t=>$('am').textContent=t;
async function call(path,method,body,token,prefer){
 const h={apikey:P,'Content-Type':'application/json'};if(token)h.Authorization='Bearer '+token;if(prefer)h.Prefer=prefer;
 const r=await fetch(U+path,{method,headers:h,body:body?JSON.stringify(body):undefined}),tx=await r.text();let j=null;try{j=JSON.parse(tx)}catch(e){}
 if(!r.ok){const e=new Error((j&&(j.error_code||j.code||j.msg||j.message))||r.status);e.status=r.status;throw e}return j}
const keep=j=>{ses={at:j.access_token,rt:j.refresh_token,exp:Date.now()+(j.expires_in-60)*1000,uid:j.user.id,email:j.user.email};put(SK,ses)};
async function token(){if(!ses)throw new Error('out');if(Date.now()>ses.exp){try{keep(await call('/auth/v1/token?grant_type=refresh_token','POST',{refresh_token:ses.rt}))}catch(e){if(e.status==400||e.status==401){ses=null;put(SK,null);ui();say('Войдите ещё раз. Записи на телефоне сохранены.')}throw e}}return ses.at}
const rest=async(p,m='GET',b,pr)=>call('/rest/v1/'+p,m,b,await token(),pr);
async function all(p){let out=[];for(let o=0;;o+=1000){const r=await rest(p+'&limit=1000&offset='+o);out=out.concat(r);if(r.length<1000)return out}}
const stable=v=>Array.isArray(v)?'['+v.map(stable)+']':v&&typeof v=='object'?'{'+Object.keys(v).filter(k=>v[k]!==undefined).sort().map(k=>k+':'+stable(v[k]))+'}':JSON.stringify(v);
const key=x=>x.d+'|'+x.p,canon=x=>stable([x.n,!!x.clean,x.e,x.memo||'',...(hasK(x)?[x.k]:[])]),hasK=x=>!!x.k&&Object.keys(x.k).length>0;
const fromRow=r=>{const m=r.errors.find(z=>z&&z.cnt);return{d:r.day,p:r.page,n:r.readings,clean:r.clean,e:r.errors.filter(z=>!(z&&z.cnt)),memo:r.memo,k:m?m.cnt:undefined}};
const toRow=(x,uid)=>({user_id:uid,day:x.d,page:x.p,readings:x.n,clean:!!x.clean,errors:hasK(x)?x.e.concat({cnt:x.k,from:99,fixed:99}):x.e,memo:(x.memo||'').slice(0,5000),updated_at:new Date().toISOString()});
async function once(){
 const uid=ses.uid,bk=K+'_base_'+uid;
 const rows=await all('tartil_pages?select=*&user_id=eq.'+uid+'&order=day,page');
 if(!ses||ses.uid!=uid)return;
 const base=get(bk)||{},next={},loc=new Map(S.map(x=>[key(x),x])),rem=new Map(rows.map(r=>[r.day+'|'+r.page,fromRow(r)]));
 const push=[],del=[],open=S[cur];let changed=false;
 for(const k of new Set([...loc.keys(),...rem.keys()])){
  const l=loc.get(k),r=rem.get(k),b=base[k],send=()=>{push.push(toRow(l,uid));next[k]=canon(l)};
  if(l&&r){if(canon(l)==canon(r))next[k]=canon(l);else if(canon(l)==b){delete l.clean;Object.assign(l,r);next[k]=canon(r);changed=true}else send()}
  else if(l){if(b&&canon(l)==b){S.splice(S.indexOf(l),1);changed=true}else send()}
  else if(b&&canon(r)==b){del.push(r);next[k]=b}
  else{S.push(r);next[k]=canon(r);changed=true}}
 if(changed){cur=Math.max(0,S.indexOf(open));put(K,S);draw()}
 if(push.length)await rest('tartil_pages?on_conflict=user_id,day,page','POST',push,'resolution=merge-duplicates,return=minimal');
 for(const x of del){await rest('tartil_pages?user_id=eq.'+uid+'&day=eq.'+x.d+'&page=eq.'+x.p,'DELETE');delete next[key(x)]}
 put(bk,next);
 const name=$('nm').value.trim().slice(0,80),pr=await rest('profiles?select=name&id=eq.'+uid);
 if(!name&&pr[0]&&pr[0].name){$('nm').value=pr[0].name;$('nm').oninput()}
 else if(!pr[0]||pr[0].name!=name)await rest('profiles?on_conflict=id','POST',[{id:uid,name}],'resolution=merge-duplicates,return=minimal');
}
function sync(){
 if(!ses)return Promise.resolve(false);if(busy){again=true;return busy}
 return busy=(async()=>{try{do{again=false;await once()}while(again&&ses);if(!ses)return false;say('Сохранено в базе в '+new Date().toLocaleTimeString('ru',{hour:'2-digit',minute:'2-digit'}));return true}
  catch(e){console.log('ERR',e.stack);if(ses)say('Пока не сохранено в базе (нет связи или ошибка). Записи на телефоне целы.');return false}finally{busy=null}})()}
const later=()=>{if(!ses)return;say('Сохраняю…');clearTimeout(timer);timer=setTimeout(sync,1500)};
window.onsave=later;$('nm').addEventListener('input',later);
addEventListener('online',sync);document.addEventListener('visibilitychange',()=>{if(!document.hidden)sync()});
function ui(){$('out_').hidden=!!ses;$('in_').hidden=!ses;$('who').textContent=ses?'Вы вошли: '+ses.email:'';if(!ses){teacher=false;$('tch').hidden=true;$('tl').replaceChildren()}}
function adopt(){
 const owner=get(OK),uid=ses.uid;
 if(owner&&owner!=uid){put(K+'_u_'+owner,S);S.splice(0);$('nm').value='';$('nm').oninput()}
 const own=get(K+'_u_'+uid)||[],have=new Set(S.map(key));own.forEach(x=>{if(!have.has(key(x)))S.push(x)});
 put(K+'_u_'+uid,null);put(OK,uid);put(K,S);cur=0;draw()}
async function start(){ui();if(!ses)return;await sync();try{teacher=(await rest('teachers?select=user_id&user_id=eq.'+ses.uid)).length>0}catch(e){}$('tch').hidden=!teacher}
const why={invalid_credentials:'Почта или пароль не подходят.',user_already_exists:'Эта почта уже зарегистрирована: нажмите «Войти».',weak_password:'Пароль слишком простой или короткий.',email_address_invalid:'Проверьте адрес почты.',validation_failed:'Проверьте почту и пароль.',email_not_confirmed:'Почта не подтверждена: напишите преподавателю.',over_email_send_rate_limit:'Регистрация временно не работает: напишите преподавателю.',over_request_rate_limit:'Слишком много попыток, подождите минуту.'};
async function enter(path){
 const email=$('em').value.trim(),password=$('pw').value;if(!email||password.length<6){say('Введите почту и пароль не короче 6 знаков.');return}
 say('Подождите…');$('li').disabled=$('su').disabled=true;
 try{const j=await call(path,'POST',{email,password});if(!j.access_token){say('Нужно подтверждение почты: напишите преподавателю.');return}keep(j);$('pw').value='';adopt();await start()}
 catch(e){say(why[e.message]||'Не получилось. Проверьте связь и попробуйте ещё раз.')}finally{$('li').disabled=$('su').disabled=false}}
$('li').onclick=()=>enter('/auth/v1/token?grant_type=password');$('su').onclick=()=>enter('/auth/v1/signup');
$('lo').onclick=async()=>{clearTimeout(timer);if(!await sync()){say('Сначала нужна связь: записи ещё не сохранены в базе.');return}const uid=ses.uid;try{await call('/auth/v1/logout?scope=local','POST',null,ses.at)}catch(e){}
 ses=null;put(SK,null);put(K+'_u_'+uid,S);S.splice(0);put(K,S);put(OK,null);cur=0;$('nm').value='';$('nm').oninput();ui();draw();say('Вы вышли.')};
$('ts').onclick=async()=>{const tl=$('tl');tl.textContent='Загружаю…';try{
 const people=await all('profiles?select=id,name&order=name'),rows=await all('tartil_pages?select=*&order=day.desc,page,user_id');
 const nodes=people.filter(u=>u.id!=ses.uid).map(u=>{const my=rows.filter(r=>r.user_id==u.id),d=el('details');d.append(el('summary',(u.name||'Без имени')+' · страниц: '+my.length));
  my.forEach(r=>{const x=fromRow(r);d.append(el('p',ru(x.d)+' · стр. '+x.p+' · прочитано '+x.n+(done(x)?' · отработана':'')));if(x.n&&(x.e.length||hasK(x)))d.append(el('p','Ошибок по разам: '+Array.from({length:x.n},(_,i)=>count(x,i+1)).join(', ')));x.e.forEach(y=>d.append(el('p','— строка '+y.line+': '+(y.what||'')+(y.note?' ('+y.note+')':'')+(y.fixed?' — исправлено':' — осталась'))));if(x.memo)d.append(el('p','Заметка: '+x.memo))});return d});
 tl.replaceChildren(...nodes);if(!nodes.length)tl.textContent='Пока нет учениц.'}catch(e){tl.textContent='Не получилось загрузить.'}};
start();
})();
