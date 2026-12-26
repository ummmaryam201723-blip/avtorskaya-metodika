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
P3='Утверждаю дизайн № [1, 2 или 3]. Собери презентацию по прикреплённому файлу.'
RULES='''ЗАДАНИЕ ДЛЯ НЕЙРОСЕТИ
Собери всю презентацию .pptx из раздела «МОЙ УРОК» в этом файле.

ДИЗАЙН
Я его уже утвердила: номер варианта назван в моём сообщении. Повтори этот слайд точно: фон, цвета, плашки, расположение. Если пробных слайдов в этом чате нет и я их не прикрепила, попроси их и жди.

ПРАВИЛА
Формат 16:9.
Шрифт только Georgia: заголовок 48, основной текст 30–32, не мельче 30, подписи не больше 20.
Арабский текст: шрифт KFGQPC Uthmanic Script HAFS, файл я прикрепляю. Если поставить не получается, возьми Amiri Quran и напиши мне об этом.
Один слайд — одна мысль. Если текст не помещается, не уменьшай его: раздели на два слайда.
Мой текст переноси дословно. Арабский текст и огласовки копируй без изменений.
Строка «Слайд 5 · Модуль 1: текст» значит: на слайд 5 идёт текст после двоеточия.
Схемы и таблицы делай из обычных фигур, без SmartArt и WordArt.
Мои картинки вставляй без изменений. Если картинка из списка «Мои картинки» не прикреплена, оставь пустую рамку «Картинка №». Свою вместо моей не придумывай.

ПОСЛЕ СБОРКИ
Покажи список замечаний: номер слайда, что не так, как предлагаешь исправить. О каждом спроси: «Вносить?» Без моего «да» ничего не меняй. В конце пришли паспорт дизайна: фон, цвета с кодами, шрифты, размеры, плашки.'''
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
{card('1. Скачайте файл своего урока',f'<p>В файле уже есть правила, шрифты, ваш заполненный урок и список «Мои картинки». Архива нет, разархивировать ничего не нужно.</p><div class="lnk">{dl}</div><div class="ok" id="oklf" aria-live="polite"></div>')}
{card('2. Скачайте арабский шрифт','<div class="lnk"><a class="go2" href="preview/sborka/KFGQPC_Uthmanic_Script_HAFS.otf" download>Скачать шрифт</a></div>')}
{card('3. Прикрепите всё в тот же чат','<ol class="pl"><li>Файл урока.</li><li>Арабский шрифт.</li><li>Свои картинки, если они есть. Назовите их по списку: «Картинка 1», «Картинка 2».</li></ol>')}
{card('4. Напишите одну фразу','<p>Впишите номер своего варианта.</p>'+box('p3',P3))}
{card('5. Проверьте и отправьте куратору',f'<p>Откройте PPTX в Canva, прочитайте каждый слайд, поправьте. Отправьте куратору только готовую презентацию.</p><div class="lnk">{link("https://www.canva.com/","Открыть Canva")}</div>')}
</div></section>
<div class="key" style="margin-bottom:22px">Результат: ваш дизайн и готовая презентация урока.</div>
<img class="sig" src="img/rem_podpis_grafit.png" alt="Rem">
</div>
<iframe id="src" src="konstruktor.html" title="ответы" tabindex="-1" aria-hidden="true" style="position:absolute;left:-9999px;width:10px;height:10px;border:0"></iframe>'''
js='''<script>var RULES='''+json.dumps(RULES,ensure_ascii=False)+''';
function done(id){document.getElementById(id).textContent='Скопировано'}
document.addEventListener('click',function(e){var b=e.target.closest('[data-cp],[data-lf]');if(!b)return;
 if(b.dataset.cp){var t=document.getElementById(b.dataset.cp).textContent,ok='ok'+b.dataset.cp;
  var fb=function(){var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy')}catch(x){}a.remove();done(ok)};
  if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(function(){done(ok)},fb);else fb();return}
 var i=+b.dataset.lf,w=document.getElementById('src').contentWindow,m=document.getElementById('oklf');
 if(!w||!w.kit){m.textContent='Подождите несколько секунд и нажмите ещё раз.';return}
 var k=w.kit(i);if(k.indexOf(': ')<0){m.textContent='Этот урок пока пустой. Сначала наполните его в домашнем задании.';return}
 var name='Для_нейросети_'+w.KFN[i]+'.txt',a=document.createElement('a');a.href=URL.createObjectURL(new Blob([RULES+'\\n\\nМОЙ УРОК\\n\\n'+k+w.PICS(i)],{type:'text/plain;charset=utf-8'}));a.download=name;document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},500);m.textContent='Файл скачан: '+name});
</script>'''
open('preview/urok10/index.html','w',encoding='utf-8').write(f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><base href="../../"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Урок 10. Разработка единого дизайна</title><style>{css}</style></head><body>{body}{js}</body></html>')
