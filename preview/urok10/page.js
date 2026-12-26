var NAMES={1:'Урок_1_Вводный',2:'Урок_2_Первый',3:'Урок_3_Комбинированный',4:'Урок_4_Итоговый'};
function src(){var w=document.getElementById('src').contentWindow;return w&&w.getAdds&&w.document.getElementById('d8')?w:null}
function pagesOf(w,i){return slideTexts(w,i+4).concat(adds(w,i+4).map(function(x){return x.w.trim()}))}
function picKey(i,t){return 'dfk_slpic'+i+'_'+t.slice(0,40)}
function get(k){try{return localStorage.getItem(k)||''}catch(e){return ''}}
function promptText(i){
 var el=document.getElementById('pr'+i),out=el.dataset.r=='R1'?R1:R2,w=src();if(!w)return out;
 var pages=pagesOf(w,i),n=slideTexts(w,i+4).length;
 adds(w,i+4).forEach(function(x,j){out+='\n\nСтраница '+(n+j+1)+' PDF — дополнение. Поставь этот слайд: '+(x.p||'где подходит по смыслу')+'.'});
 var pic=[];pages.forEach(function(t,j){var v=get(picKey(i,t)).trim();if(v)pic.push('Слайд '+(j+1)+': '+v)});
 if(pic.length)out+='\n\nКАРТИНКИ ПО СЛАЙДАМ (номера — по страницам PDF)\n'+pic.join('\n');
 return out}
function drawSlides(i){
 var w=src(),box=document.getElementById('sl'+i);if(!w||!box)return;
 var pages=pagesOf(w,i);box.textContent='';
 if(!pages.length){box.textContent='Урок пока пустой. Сначала наполните его в домашнем задании.'}
 var list=w.PICS(i);if(list&&pages.length){var h=document.createElement('p');h.style.whiteSpace='pre-line';h.textContent='Ваш список из урока 9:'+list.replace('МОИ КАРТИНКИ','');box.appendChild(h)}
 pages.forEach(function(t,j){var l=document.createElement('label'),f=document.createElement('input'),b=document.createElement('b');
  b.textContent='Слайд '+(j+1)+'. ';l.appendChild(b);l.appendChild(document.createTextNode(t.split('\n')[0].slice(0,60)));
  f.placeholder='Картинка: что на ней, где поставить';f.value=get(picKey(i,t));
  f.oninput=function(){try{localStorage.setItem(picKey(i,t),f.value)}catch(e){}document.getElementById('pr'+i).textContent=promptText(i)};
  l.appendChild(f);box.appendChild(l)});
 document.getElementById('pr'+i).textContent=promptText(i)}
function all(){[].forEach.call(document.querySelectorAll('[data-r]'),function(e){e.textContent=promptText(+e.dataset.i);drawSlides(+e.dataset.i)})}
(function wait(k){if(src())all();else if(k<60)setTimeout(function(){wait(k+1)},250)})(0);
window.addEventListener('focus',function(){if(src()&&!(document.activeElement&&document.activeElement.tagName=='INPUT'))all()});
document.addEventListener('click',function(e){var b=e.target.closest('[data-cp],[data-lf]');if(!b)return;
 if(b.dataset.cp){var id=b.dataset.cp,el=document.getElementById(id),ok=document.getElementById('ok'+id),t=el.dataset.r?promptText(+el.dataset.i):el.textContent;
  var done=function(){ok.textContent='Скопировано'};
  var fb=function(){var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy')}catch(x){}a.remove();done()};
  if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(done,fb);else fb();return}
 var i=+b.dataset.lf,m=document.getElementById('oklf'+i),w=src();
 if(!w){m.textContent='Подождите несколько секунд и нажмите ещё раз.';return}
 var pages=pagesOf(w,i);
 if(!pages.length){m.textContent='Этот урок пока пустой. Сначала наполните его в домашнем задании.';return}
 var name=NAMES[i]+'.pdf',blob=makeSlidesPdf(pages),file=null;try{file=new File([blob],name,{type:'application/pdf'})}catch(x){}
 if(file&&navigator.canShare&&navigator.maxTouchPoints>1&&navigator.canShare({files:[file]})){navigator.share({files:[file]}).then(function(){m.textContent='PDF готов: '+name+', слайдов: '+pages.length}).catch(function(){m.textContent='PDF не сохранён. Нажмите ещё раз и выберите «Сохранить в Файлы».'});m.textContent='Выберите «Сохранить в Файлы».';drawSlides(i);return}
 var a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},4000);
 m.textContent='PDF скачан: '+name+', слайдов: '+pages.length;drawSlides(i)});

(function(){var a=document.createElement('a');a.href='konstruktor.html';a.textContent='← Назад в домашние задания';a.style.cssText='display:block;text-align:center;margin:28px 16px;font:600 17px/1.4 sans-serif;color:#2F3D2E';document.body.appendChild(a)})();
