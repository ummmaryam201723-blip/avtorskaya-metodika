import json,re
src=open('urok-9.html',encoding='utf-8').read()
css=re.search(r'<style>(.*?)</style>',src,re.S)[1].replace('content:"9"','content:"10"')
css+='''
.prm{white-space:pre-line}ol.pl li{margin-bottom:8px}.copy{margin:4px 0 6px}.ok{font-weight:600;color:#596748;min-height:22px;margin:4px 0 10px}
'''
P1='''Я прикрепляю картинку из Pinterest. Это стиль, который мне нравится.
Сделай 3 пробных слайда: три разных варианта дизайна для моей учебной презентации. Больше ничего не делай.
Тема курса: [впишите тему]. Для кого: [впишите, кто ваши ученицы].
На каждом слайде: название «Вариант 1», «Вариант 2» или «Вариант 3»; заголовок; подзаголовок; строки «Тема урока», «Цель», «Задание»; плашка с заданием и нижняя плашка.
Варианты отличаются фоном, плашками и расположением блоков. Бери идею с картинки, чужие надписи, имена и логотипы не переноси.
Шрифт только Georgia: заголовок 48, основной текст 30–32, не мельче 30, подписи не больше 20. Формат 16:9.
Пришли один файл .pptx с тремя слайдами и жди моего ответа.'''
P2='Мне не подходит. Прикрепляю другую картинку. Сделай ещё 3 варианта по тем же правилам.'
RULES='''Утверждаю дизайн № [1, 2 или 3]. Собери всю презентацию .pptx из прикреплённого PDF.

Одна страница PDF = один слайд. Мой текст переноси дословно: ничего не добавляй, не сокращай и не переставляй. Арабский текст и огласовки копируй без изменений.
Дизайн повтори точно по выбранному пробному слайду: фон, цвета, плашки, расположение. Оформление самого PDF не копируй, из него бери только текст. Если пробных слайдов в этом чате нет, попроси их и жди.
Формат 16:9. Шрифт только Georgia: заголовок 48, основной текст 30–32, не мельче 30, подписи не больше 20. Арабский текст: KFGQPC Uthmanic Script HAFS, файл я прикрепляю; если поставить не получается, возьми Amiri Quran и напиши мне об этом.
Если текст не помещается, не уменьшай его: раздели слайд на два. Схемы и таблицы делай из обычных фигур, без SmartArt и WordArt.
Мои картинки вставляй без изменений. Если картинка из списка не прикреплена, оставь пустую рамку «Картинка №». Свою вместо моей не придумывай.

После сборки покажи список замечаний: номер слайда, что не так, как предлагаешь исправить. О каждом спроси: «Вносить?» Без моего «да» ничего не меняй. В конце пришли паспорт дизайна: фон, цвета с кодами, шрифты, размеры, плашки.'''
def box(i,text,label='Скопировать'):
    return f'<div class="prm" id="{i}">{text}</div><button class="go2 copy" data-cp="{i}">{label}</button><div class="ok" id="ok{i}" aria-live="polite"></div>'
def link(u,t): return f'<a class="go2" href="{u}" target="_blank" rel="noopener">{t}</a>'
def card(h,p): return f'<div class="c"><h3>{h}</h3>{p}</div>'
dl=''.join(f'<button class="go2" data-lf="{i}">{t}</button>' for i,t in enumerate(['Вводный урок','Первый урок','Комбинированный урок','Итоговый урок'],1))
body=f'''<div class="wrap"><div class="drf">Черновик для просмотра. На учебной платформе пока ничего не изменено.</div>
<header class="hero2"><div class="chip"><i></i>Урок 10 · Практика</div><h1>Разработка единого дизайна</h1><p class="lead">Сначала выбираете дизайн. Потом по нему собираете презентацию. Обе части делайте <b>в одном чате</b> ChatGPT.</p></header>
<section class="sec"><div class="lab">Шаг 1</div><h2>Дизайн: три пробных слайда</h2><div class="grid g1">
{card('1. Найдите картинку',f'<p>Выберите в Pinterest слайд, который вам нравится, и сохраните картинку. Запросы: minimalist educational slides, editorial presentation layout. Не открывается Pinterest: возьмите любую картинку с красивым оформлением.</p><div class="lnk">{link("https://www.pinterest.com/search/pins/?q=minimalist%20educational%20slides","Открыть Pinterest")}</div>')}
{card('2. Откройте ChatGPT и прикрепите картинку',f'<div class="lnk">{link("https://chatgpt.com/","Открыть ChatGPT")}</div>')}
{card('3. Скопируйте промпт, вставьте и отправьте','<p>Перед отправкой впишите тему и учениц вместо слов в скобках.</p>'+box('p1',P1,'Скопировать промпт'))}
{card('4. Выберите один вариант','<p>Не нравится ни один? Прикрепите другую картинку и отправьте:</p>'+box('p2',P2))}
</div></section>
<section class="sec"><div class="lab">Шаг 2</div><h2>Презентация по выбранному дизайну</h2><div class="grid g1">
{card('1. Скачайте свой урок в PDF',f'<p>В PDF только ваш текст: одна страница — один слайд. Сначала наполните урок в домашнем задании.</p><div class="lnk">{dl}</div><div class="ok" id="oklf" aria-live="polite"></div>')}
{card('2. Скачайте арабский шрифт','<div class="lnk"><a class="go2" href="preview/sborka/KFGQPC_Uthmanic_Script_HAFS.otf" download>Скачать шрифт</a></div>')}
{card('3. Прикрепите всё в тот же чат','<ol class="pl"><li>PDF урока.</li><li>Арабский шрифт.</li><li>Свои картинки, если они есть. Назовите их по списку: «Картинка 1», «Картинка 2».</li></ol>')}
{card('4. Скопируйте промпт, вставьте и отправьте','<p>Впишите номер своего варианта в первой строке.</p><details><summary>Посмотреть промпт</summary><div class="prm" id="p3">'+RULES+'</div></details><button class="go2 copy" data-cp="p3">Скопировать промпт</button><div class="ok" id="okp3" aria-live="polite"></div>')}
{card('5. Проверьте и отправьте в группу',f'<p>Откройте PPTX в Canva, прочитайте каждый слайд, поправьте. Затем откройте группу в Telegram, выберите тему своего урока и отправьте туда готовую презентацию.</p><div class="lnk">{link("https://www.canva.com/","Открыть Canva")}{link("https://t.me/+A8v4YKrSgnRmODFk","Группа для готовых работ")}</div>')}
</div></section>
<div class="key" style="margin-bottom:22px">Результат: ваш дизайн и готовая презентация урока.</div>
<img class="sig" src="img/rem_podpis_grafit.png" alt="Rem">
</div>
<iframe id="src" src="konstruktor.html" title="ответы" tabindex="-1" aria-hidden="true" style="position:absolute;left:-9999px;width:10px;height:10px;border:0"></iframe>'''
js='''<script src="preview/urok10/pdf.js"></script><script>var NAMES={1:'Урок_1_Вводный',2:'Урок_2_Первый',3:'Урок_3_Комбинированный',4:'Урок_4_Итоговый'},RULES=document.getElementById('p3').textContent,LAST=0;
function done(id){document.getElementById(id).textContent='Скопировано'}
function extra(w){var out=RULES;if(!LAST)return out;var n=LAST+4,a=adds(w,n),base=slideTexts(w,n).length;
 a.forEach(function(x,i){out+='\\n\\nСтраница '+(base+i+1)+' PDF — дополнение. Поставь этот слайд: '+(x.p||'где подходит по смыслу')+'.'});
 var p=w.PICS(LAST);if(p)out+=p;return out}
document.addEventListener('click',function(e){var b=e.target.closest('[data-cp],[data-lf]');if(!b)return;var w=document.getElementById('src').contentWindow;
 if(b.dataset.cp){var id=b.dataset.cp,t=document.getElementById(id).textContent,ok='ok'+id;if(id=='p3'&&w&&w.PICS)t=extra(w);
  var fb=function(){var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy')}catch(x){}a.remove();done(ok)};
  if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(function(){done(ok)},fb);else fb();return}
 var i=+b.dataset.lf,m=document.getElementById('oklf');
 if(!w||!w.getAdds||!w.document.getElementById('d8')){m.textContent='Подождите несколько секунд и нажмите ещё раз.';return}
 var pages=slideTexts(w,i+4).concat(adds(w,i+4).map(function(x){return x.w.trim()}));
 if(!pages.length){m.textContent='Этот урок пока пустой. Сначала наполните его в домашнем задании.';return}
 LAST=i;var name=NAMES[i]+'.pdf',a=document.createElement('a');a.href=URL.createObjectURL(makeSlidesPdf(pages));a.download=name;document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},4000);m.textContent='PDF скачан: '+name+', страниц: '+pages.length});
</script>'''
open('preview/urok10/index.html','w',encoding='utf-8').write(f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><base href="../../"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Урок 10. Разработка единого дизайна</title><style>{css}</style></head><body>{body}{js}</body></html>')
