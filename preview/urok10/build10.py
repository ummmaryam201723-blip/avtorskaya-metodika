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
COMMON='''Одна страница PDF = один слайд. Мой текст переноси дословно: ничего не добавляй, не сокращай и не переставляй. Арабский текст и огласовки копируй без изменений. Оформление самого PDF не копируй, из него бери только текст.
Формат 16:9. Шрифт только Georgia: заголовок 48, основной текст 30–32, не мельче 30, подписи не больше 20. Арабский текст: KFGQPC Uthmanic Script HAFS, файл я прикрепляю; если поставить не получается, возьми Amiri Quran и напиши мне об этом.
Если текст не помещается, не уменьшай его: раздели слайд на два. Схемы и таблицы делай из обычных фигур, без SmartArt и WordArt.
Мои картинки вставляй без изменений, на тот слайд, который я назвала. Если картинка не прикреплена, оставь на этом слайде пустую рамку с номером. Свою вместо моей не придумывай.

После сборки покажи список замечаний: номер слайда, что не так, как предлагаешь исправить. О каждом спроси: «Вносить?» Без моего «да» ничего не меняй.'''
R1='''Утверждаю дизайн № [1, 2 или 3]. Собери всю презентацию .pptx из прикреплённого PDF.
Дизайн повтори точно по выбранному пробному слайду: фон, цвета, плашки, расположение. Если пробных слайдов в этом чате нет, попроси их и жди.
'''+COMMON+' В конце пришли паспорт дизайна: фон, цвета с кодами, шрифты, размеры, плашки.'
R2='''У тебя есть дизайн вводного урока, который я утвердила. В этом же дизайне создай презентацию .pptx из прикреплённого PDF.
Повтори дизайн вводной презентации точно: фон, цвета, шрифт, плашки, расположение. Если вводной презентации в этом чате нет и я её не прикрепила, попроси её и жди.
'''+COMMON
def box(i,text,label='Скопировать'):
    return f'<div class="prm" id="{i}">{text}</div><button class="go2 copy" data-cp="{i}">{label}</button><div class="ok" id="ok{i}" aria-live="polite"></div>'
def link(u,t): return f'<a class="go2" href="{u}" target="_blank" rel="noopener">{t}</a>'
def card(h,p): return f'<div class="c"><h3>{h}</h3>{p}</div>'
T={1:'Вводный урок',2:'Первый урок',3:'Комбинированный урок',4:'Итоговый урок'}
def build_cards(i,first):
    attach=['PDF урока.','Арабский шрифт.','Картинки, если они есть. Назовите каждую по номеру слайда: «Слайд 3».']
    if not first: attach.insert(1,'Готовую вводную презентацию, чтобы нейросеть видела ваш дизайн.')
    rules='R1' if first else 'R2'
    return (card('1. Скачайте урок в PDF',f'<p>В PDF только ваш текст: одна страница — один слайд.</p><div class="lnk"><button class="go2" data-lf="{i}">Скачать PDF</button></div><div class="ok" id="oklf{i}" aria-live="polite"></div>')
     +card('2. Картинки по слайдам',f'<p>Напишите только там, где нужна картинка: что на ней и где поставить.</p><div id="sl{i}"><p>Здесь появятся слайды вашего урока.</p></div>')
     +card('3. Прикрепите всё в нейросеть','<ol class="pl">'+''.join(f'<li>{a}</li>' for a in attach)+'</ol><div class="lnk"><a class="go2" href="preview/sborka/KFGQPC_Uthmanic_Script_HAFS.otf" download>Скачать шрифт</a>'+link('https://chatgpt.com/','Открыть ChatGPT')+'</div>')
     +card('4. Скопируйте промпт, вставьте и отправьте',('<p>Впишите номер своего варианта в первой строке.</p>' if first else '')+f'<details><summary>Посмотреть промпт</summary><div class="prm" id="pr{i}" data-r="{rules}" data-i="{i}"></div></details><button class="go2 copy" data-cp="pr{i}">Скопировать промпт</button><div class="ok" id="okpr{i}" aria-live="polite"></div>')
     +card('5. Проверьте и отправьте куратору',f'<p>Откройте PPTX в Canva, прочитайте каждый слайд, поправьте. Затем в Telegram откройте группу «Авторская экзамен 2027», найдите тему со своим именем и отправьте готовую презентацию туда.</p><p>В эту же тему идут презентации всех четырёх уроков, а потом и запись урока.</p><div class="lnk">{link("https://www.canva.com/","Открыть Canva")}{link("https://t.me/+A8v4YKrSgnRmODFk","Группа для готовых работ")}</div>'))
def sec(lab,h,cards): return f'<section class="sec"><div class="lab">{lab}</div><h2>{h}</h2><div class="grid g1">{cards}</div></section>'
def page(num,title,kind,lead,sections,result,path):
    c=css.replace('content:"10"',f'content:"{num}"')+' .c input{width:100%;box-sizing:border-box;font:inherit;font-size:16px;padding:11px 13px;border-radius:14px;border:1px solid #C9CDBB;background:#fff;margin:6px 0 14px}'
    body=f'<div class="wrap"><div class="drf">Черновик для просмотра. На учебной платформе пока ничего не изменено.</div><header class="hero2"><div class="chip"><i></i>Урок {num} · {kind}</div><h1>{title}</h1><p class="lead">{lead}</p></header>{sections}<div class="key" style="margin-bottom:22px">{result}</div><img class="sig" src="img/rem_podpis_grafit.png" alt="Rem"></div><iframe id="src" src="konstruktor.html" title="ответы" tabindex="-1" aria-hidden="true" style="position:absolute;left:-9999px;width:10px;height:10px;border:0"></iframe>'
    js='<script src="preview/urok10/pdf.js"></script><script>var R1='+json.dumps(R1,ensure_ascii=False)+',R2='+json.dumps(R2,ensure_ascii=False)+';</script><script src="preview/urok10/page.js"></script>'
    open(path,'w',encoding='utf-8').write(f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><base href="../../"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Урок {num}. {title}</title><style>{c}</style></head><body>{body}{js}</body></html>')
design=sec('Шаг 1','Дизайн: три пробных слайда',
 card('1. Найдите картинку',f'<p>Выберите в Pinterest слайд, который вам нравится, и сохраните картинку. Запросы: minimalist educational slides, editorial presentation layout. Не открывается Pinterest: возьмите любую картинку с красивым оформлением.</p><div class="lnk">{link("https://www.pinterest.com/search/pins/?q=minimalist%20educational%20slides","Открыть Pinterest")}</div>')
+card('2. Откройте ChatGPT и прикрепите картинку',f'<div class="lnk">{link("https://chatgpt.com/","Открыть ChatGPT")}</div>')
+card('3. Скопируйте промпт, вставьте и отправьте','<p>Перед отправкой впишите тему и учениц вместо слов в скобках.</p>'+box('p1',P1,'Скопировать промпт'))
+card('4. Выберите один вариант','<p>Не нравится ни один? Прикрепите другую картинку и отправьте:</p>'+box('p2',P2)))
page(10,'Разработка единого дизайна','Практика','Выбираете дизайн и собираете по нему <b>только вводный урок</b>. Всё делайте в одном чате ChatGPT.',
 design+sec('Шаг 2','Вводный урок по выбранному дизайну',build_cards(1,True)),'Результат: ваш дизайн и готовая вводная презентация.','preview/urok10/index.html')
import os;os.makedirs('preview/urok11',exist_ok=True)
page(11,'Создание четырёх презентаций','Практика','Дизайн уже готов. В том же дизайне собираете <b>первый, комбинированный и итоговый уроки</b>, по одному.',
 ''.join(sec(f'Презентация {i}',T[i],build_cards(i,False)) for i in (2,3,4)),'Результат: четыре презентации в одном дизайне.','preview/urok11/index.html')
