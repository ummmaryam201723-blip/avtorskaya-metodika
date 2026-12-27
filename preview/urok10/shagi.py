import re,html
from playwright.sync_api import sync_playwright
u=open('urok-10.html',encoding='utf-8').read()
prm=lambda i:html.unescape(re.search(r'<div class="prm" id="%s">(.*?)</div>'%i,u,re.S)[1])
R1=eval('"'+re.search(r'var R1="(.*?)",\s*R2=',u,re.S)[1]+'"')
c=open('urok-10-chatgpt.html',encoding='utf-8').read()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(service_workers='block'); pg.goto('file:///home/claude/avtorskaya-metodika/urok-10-chatgpt.html'); pg.wait_for_timeout(800)
    inst=pg.evaluate("()=>{const e=[...document.querySelectorAll('body *')].filter(x=>x.textContent.trim().startsWith('РОЛЬ И ЗАДАЧА')&&x.textContent.includes('КОНТРОЛЬ'));return e[e.length-1].textContent.trim()}")
    b.close()
assert 'КОНТРОЛЬ' in inst and len(inst)>1500, len(inst)
e=html.escape
old="Три пробных слайда создавай только после утверждения анализа, дизайна, паспорта и плана. Полную презентацию собирай только после моей команды: «Дизайн утверждаю»."
assert old in inst
inst=inst.replace(old,"Пробные варианты дизайна делай сразу, когда я прошу. Паспорт дизайна и план слайдов делай после выбора варианта. Полную презентацию собирай только после моей команды «Собирай всю презентацию».")
old="Утверждаю дизайн № [1, 2 или 3]. Собери всю презентацию .pptx из прикреплённого PDF."
assert old in R1
R1=R1.replace(old,"Собирай всю презентацию .pptx из прикреплённого PDF по утверждённому варианту, паспорту дизайна и плану.")
n=[0]
def cp(t,label='Скопировать'):
    n[0]+=1; i='t%d'%n[0]
    return f'<div class="prm" id="{i}">{e(t)}</div><button data-cp="{i}">{label}</button>'
Q=[('Минимализм',['Minimalist Presentation Design','Clean Editorial Presentation','Minimalist Educational Slides']),
('Премиальный стиль',['Luxury Editorial Presentation','Elegant Presentation Layout','Premium Brand Presentation']),
('Образовательные',['Educational Presentation Design','Learning Presentation Slides','Course Presentation Layout']),
('Журнальная вёрстка',['Editorial Layout Design','Magazine Style Presentation','Typography Grid Layout']),
('Схемы и инфографика',['Presentation Infographic Layout','Minimalist Diagram Design','Visual Learning Slides']),
('Исламские и тематические',['Islamic Educational Presentation Design','Islamic Minimalist Presentation','Elegant Beige Presentation Design','Editorial Religious Education Slides'])]
def sec(num,title,body): return f'<section><div class="lab">Шаг {num}</div><h2>{title}</h2>{body}</section>'
def pics(*l): return '<div class="pics">'+''.join(f'<img src="img/u10/s{i}.jpg" alt="Схема экрана ChatGPT">' for i in l)+'</div>'
S=[sec(1,'Pinterest: найдите картинку','<p><b>Зачем это.</b> Придумывать дизайн самой не нужно. Вы находите в Pinterest один красивый образец, а нейросеть по нему оформляет ваш урок.</p><p><b>Как выбрать.</b> Копировать всё подряд не нужно. Выберите один стиль, который вам нравится, и скопируйте из него один запрос. Например, хотите исламский стиль — берите запрос из группы «Исламские и тематические».</p><p><b>Что сделать.</b> Вставьте запрос в поиск Pinterest и сохраните одну картинку. Если ничего не понравилось, попробуйте другой запрос.</p>'+''.join(f'<h3>{g}</h3>'+''.join(f'<div class="q"><span id="q{g[:3]}{k}">{q}</span><button data-cp="q{g[:3]}{k}">Скопировать</button></div>' for k,q in enumerate(l)) for g,l in Q)),
sec(2,'Создайте проект в ChatGPT','<p>Меню → «Проекты» → «Новый проект». Нажмите на шестерёнку и выберите память «Только для проекта». Впишите название своего курса вместо слов в скобках.</p>'+pics(0,1,2,3)+cp('[название курса] | Учебные материалы и презентации')),
sec(3,'Добавьте инструкцию проекта','<p>Три точки → «Настройки проекта» → «Инструкции». Вставьте текст и замените слова в квадратных скобках: название курса и ваших учениц.</p>'+pics(5,6)+cp(inst)),
sec(4,'Проверьте проект','<p>Откройте новый чат внутри проекта и отправьте.</p>'+cp('Перескажи коротко постоянные инструкции этого проекта. Какие правила ты соблюдаешь?')),
sec(5,'Получите три пробных слайда','<p>Прикрепите картинку из Pinterest. Впишите тему и своих учениц вместо слов в скобках.</p>'+cp(prm('p1'))+'<p>Если ChatGPT сначала предложит анализ или план, отправьте:</p>'+cp('Анализ и план пока не нужны. Сразу сделай 3 пробных слайда.')),
sec(6,'Выберите один вариант','<p>Не нравится ни один? Прикрепите другую картинку и отправьте.</p>'+cp(prm('p2'))),
sec(7,'Сделайте паспорт дизайна','<p>Паспорт нужен, чтобы все четыре урока были в одном стиле.</p>'+cp('Я выбираю вариант № [1, 2 или 3]. Составь паспорт дизайна на одну страницу: фон, цвета с кодами, шрифт и размеры, плашки, расположение заголовка и текста. Пришли его файлом. Презентацию пока не собирай.')+'<p>Сохраните этот файл и добавьте в «Источники» проекта.</p>'),
sec(8,'Подготовьте файлы','<p>Откройте урок 10 и нажмите «Скачать PDF», потом «Скачать шрифт». В PDF только ваш текст: одна страница — один слайд.</p><p>На бесплатном тарифе ChatGPT число загрузок в день ограничено. Если файл не загружается, продолжите завтра.</p><a class="go" href="urok-10.html">Открыть урок 10</a>'),
sec(9,'Попросите план слайдов','<p>Прикрепите PDF и отправьте. Проверьте план до сборки.</p>'+cp('Прикрепляю PDF моего урока. Составь план слайдов таблицей: номер, заголовок, что на слайде, нужна ли картинка или схема, нужно ли делить слайд. Мой текст не меняй. Презентацию пока не собирай.')),
sec(10,'Проверьте на трёх слайдах','<p>Прикрепите шрифт. Если на трёх слайдах всё хорошо, идите дальше. Если нет, напишите, что поправить.</p>'+cp('Сделай 3 пробных слайда из моего урока по паспорту дизайна: самый длинный, с арабским текстом и с заданием. Остальные не делай, жди моего «да».')),
sec(11,'Соберите вводный урок','<p>Прикрепите картинки, если они есть, и назовите их по номеру слайда: «Слайд 3».</p>'+cp(R1)),
sec(12,'Исправьте и сверьте','<p>Нашли ошибку на одном слайде:</p>'+cp('Исправь только слайд № [номер]: [что не так]. Остальные слайды не меняй. Пришли весь файл заново.')+'<p>Когда всё исправлено:</p>'+cp('Сверь презентацию с PDF. Покажи таблицей: номер слайда, пропущенный или изменённый текст, потерянные огласовки, текст за краем, слишком мелкий текст. Ничего не исправляй без моего «да».')),
sec(13,'Проверьте и отправьте','<p>Откройте PPTX в Canva. Проверьте:</p><ul><li>весь ваш текст на месте;</li><li>каждое арабское слово и огласовки совпадают с PDF — шрифт мог замениться;</li><li>ничего не выходит за край;</li><li>текст читается с телефона;</li><li>нет пустых рамок.</li></ul><p>Потом в Telegram откройте группу «Экзамен Институт 2027», найдите тему со своим именем и отправьте туда презентацию.</p>')]
page='''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Урок 10. Шаги и промпты</title><style>
body{margin:0;background:#f6f4ee;color:#303631;font:17px/1.55 -apple-system,Inter,Arial,sans-serif}main{max-width:720px;margin:0 auto;padding:18px 14px 50px}
h1{font-size:26px;line-height:1.25;margin:8px 0}h2{font-size:21px;margin:4px 0 8px}h3{font-size:17px;margin:16px 0 6px}
section{background:#fff;border-radius:24px;padding:18px;margin:14px 0;box-shadow:0 6px 18px #0000000f}.lab{font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:#713B43;font-weight:700}
.prm{white-space:pre-wrap;background:#f1f0ea;border-radius:14px;padding:13px 15px;font-size:15.5px;max-height:240px;overflow:auto}
button,.go{display:inline-block;border:0;border-radius:30px;background:#7F8E67;color:#fff;font:600 15px inherit;padding:10px 18px;margin:8px 0;text-decoration:none;cursor:pointer}
.q{display:flex;gap:10px;align-items:center;justify-content:space-between;background:#f1f0ea;border-radius:14px;padding:4px 8px 4px 14px;margin:6px 0;font-size:15.5px}.q button{flex:none;margin:2px 0}
.pics{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:10px 0;max-width:440px;align-items:start}.pics img{width:100%;border-radius:12px}
.drf{background:#303631;color:#fff;border-radius:14px;padding:10px 16px;font-size:14px}</style></head><body><main>
<a class="go" href="urok-10.html">← Урок 10</a><h1>Урок 10. Шаги и промпты</h1><p>Идите по порядку и нажимайте «Скопировать».</p>'''+''.join(S)+'''</main><script>
document.addEventListener('click',function(ev){var b=ev.target.closest('[data-cp]');if(!b)return;var el=document.getElementById(b.dataset.cp),t=el.textContent,old=b.textContent;
function ok(){b.textContent='Скопировано ✓';setTimeout(function(){b.textContent=old},1500)}
function sel(){var r=document.createRange();r.selectNodeContents(el);var s=getSelection();s.removeAllRanges();s.addRange(r);try{if(document.execCommand('copy'))ok()}catch(e){}}
if(navigator.clipboard)navigator.clipboard.writeText(t).then(ok,sel);else sel();});
</script></body></html>'''
open('urok-10-shagi.html','w',encoding='utf-8').write(page); print(len(inst),len(R1))
# кнопка «Назад» для приложения на весь экран
_p='/home/claude/avtorskaya-metodika/urok-10-shagi.html'
_b='<a id="nazad" href="index.html#z10" style="position:fixed;left:12px;bottom:calc(14px + env(safe-area-inset-bottom));z-index:9999;padding:12px 20px;border-radius:999px;background:#2F3D2E;color:#fff;font:600 17px/1.2 -apple-system,sans-serif;text-decoration:none;box-shadow:0 4px 14px rgba(0,0,0,.25)">‹ Назад</a>\n<div style="height:80px"></div>\n<script>document.getElementById("nazad").onclick=function(e){if(history.length>1&&document.referrer.indexOf(location.host)>-1){e.preventDefault();history.back()}}</script>\n'
import glob
_t=open(_p,encoding="utf-8").read()
if 'id="nazad"' not in _t: open(_p,"w",encoding="utf-8").write(_t.replace("</body>",_b+"</body>"))
