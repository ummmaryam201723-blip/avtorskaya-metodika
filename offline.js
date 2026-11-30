(function(){
var h=document.head;[['link','manifest','manifest.webmanifest'],['link','apple-touch-icon','icons/apple-touch-icon.png']].forEach(function(a){var l=document.createElement('link');l.rel=a[1];l.href=a[2];h.appendChild(l)});
var m=document.createElement('meta');m.name='apple-mobile-web-app-capable';m.content='yes';h.appendChild(m);var m2=document.createElement('meta');m2.name='theme-color';m2.content='#7E8C5A';h.appendChild(m2);
if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js').catch(function(){});
var pg=document.getElementById('page-help');if(!pg)return;
var c=document.createElement('div');c.className='inst';c.innerHTML='<img src="icons/icon-192.png" alt=""><div><b>Установите сайт на экран «Домой»</b><small>Открывается как приложение, уроки доступны без интернета</small></div><button type="button">Как это сделать</button>';
var h1=pg.querySelector('h1');h1.parentNode.insertBefore(c,h1.nextSibling);
var o=document.createElement('div');o.className='imod';o.innerHTML='<div class="imw"><div class="imc"><h3>Как установить на экран «Домой»</h3><div class="tabs"><button class="on" data-t="i">iPhone и iPad</button><button data-t="a">Android</button></div><div id="ti"><video controls playsinline preload="none" poster="" src="video/install.mp4"></video><ol><li>Откройте сайт в <b>Safari</b>. В других браузерах пункта «На экран «Домой»» может не быть.</li><li>Нажмите кнопку <b>«Поделиться»</b> (квадрат со стрелкой вверх), затем <b>«Ещё»</b>.</li><li>Выберите <b>«На экран «Домой»»</b>.</li><li>Оставьте название «Авторская методика» и нажмите <b>«Добавить»</b>.</li><li>Значок появится на экране. Открывайте сайт с него, как приложение.</li></ol><p class="imn">Один раз откройте сайт с интернетом, чтобы он сохранился. Потом основные страницы открываются и без сети. Новые уроки и ваши отметки подгрузятся, когда интернет появится.</p></div><div id="ta" style="display:none"><video controls playsinline preload="none" src="video/install-android.mp4" style="max-height:60vh;width:auto;margin:0 auto"></video><ol><li>Откройте сайт в <b>Chrome</b>.</li><li>Нажмите меню (три точки) справа вверху.</li><li>Выберите <b>«Добавить на главный экран»</b> (иногда «Установить приложение»).</li><li>Нажмите <b>«Добавить»</b>, а если система спросит ещё раз, снова <b>«Добавить»</b>. Значок появится на экране.</li></ol><p class="imn">Один раз откройте сайт с интернетом, чтобы он сохранился. Потом основные страницы открываются и без сети.</p></div></div><button class="imx" type="button" aria-label="Закрыть"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>';
document.body.appendChild(o);var vs=o.querySelectorAll('video');
function cl(){o.classList.remove('on');vs.forEach(function(x){x.pause()})}
c.querySelector('button').onclick=function(){o.classList.add('on')};o.querySelector('.imx').onclick=cl;o.onclick=function(e){if(e.target===o)cl()};
o.querySelectorAll('.tabs button').forEach(function(b){b.onclick=function(){o.querySelectorAll('.tabs button').forEach(function(x){x.classList.toggle('on',x===b)});document.getElementById('ti').style.display=b.dataset.t=='i'?'':'none';document.getElementById('ta').style.display=b.dataset.t=='a'?'':'none';vs.forEach(function(x){x.pause()})}});
})();

/* Самообновление: если приложение было свёрнуто больше 10 минут, при возвращении страница перезагружается и берёт свежую версию */
(function(){var h=0,LIM=10*60*1000;
document.addEventListener('visibilitychange',function(){
 if(document.visibilityState==='hidden'){h=Date.now();return}
 if(h&&Date.now()-h>LIM&&navigator.onLine!==false){if(navigator.serviceWorker&&navigator.serviceWorker.getRegistration){navigator.serviceWorker.getRegistration().then(function(r){if(r)r.update()}).catch(function(){})}location.reload()}
 h=0});
})();
