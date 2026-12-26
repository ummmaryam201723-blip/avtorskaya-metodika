import re,base64
src=open('urok-8.html',encoding='utf-8').read()
css=re.search(r'<style>(.*?)</style>',src,re.S)[1].replace('content:"8"','content:"9"')
css+='''
.st{display:flex;gap:16px;align-items:flex-start;padding:18px 20px;border-radius:24px;cursor:pointer}
.st input{appearance:none;-webkit-appearance:none;width:30px;height:30px;flex:none;margin:2px 0 0;border-radius:50%;border:2px solid #7F8E67;background:#fff;cursor:pointer}
.st input:checked{background:#7F8E67 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='3.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M6 12.5l4 4 8-9'/%3E%3C/svg%3E") center/20px no-repeat}
.st input:focus-visible,button:focus-visible,a:focus-visible{outline:3px solid #713B43;outline-offset:3px}
.st h3{margin:0 0 5px}.st p{color:#4a4f45}.cnt{font-weight:600;color:#596748;margin:16px 0 0}
.prm{background:#fff;border-radius:22px;padding:20px 22px;font-size:16.5px;line-height:1.6;color:#303631;margin:0 0 16px}
button.go2{border:0;font-family:inherit;cursor:pointer}.lnk{display:flex;flex-wrap:wrap;gap:10px}.lnk .go2{margin-top:0}
.opt{border:2px dashed #A9B494;background:rgba(255,255,255,.5)}.opt li,.pl li{margin-bottom:5px}
.drf{background:#303631;color:#fff;border-radius:16px;padding:11px 18px;font-size:14.5px;margin:0 0 16px}
.c textarea{width:100%;box-sizing:border-box;font:inherit;font-size:16px;line-height:1.5;padding:12px 14px;border-radius:16px;border:1px solid #C9CDBB;background:#fff;margin-top:8px}
.aut{margin-top:46px}.aut .row{align-items:start}
'''
for m in set(re.findall(r'url\((img/[^)]+)\)',css)):
    css=css.replace(m,'data:font/woff2;base64,'+base64.b64encode(open(m,'rb').read()).decode())
sig='data:image/png;base64,'+base64.b64encode(open('img/rem_podpis_grafit.png','rb').read()).decode()
P='https://ummmaryam201723-blip.github.io/avtorskaya-metodika/'
n=[0]
def st(h,p):
    n[0]+=1
    return f'<label class="c st"><input type="checkbox" data-c="{n[0]}"><span><h3>{h}</h3><p>{p}</p></span></label>'
d1=''.join([
 st('Личное','Уберите со слайдов всё, что касается лично вас: настоящее имя и фамилию. Вместо них напишите никнейм. Особенно проверьте уроки 5 и 6.'),
 st('Связь четырёх уроков','Одна ли цель и одна ли аудитория во всех уроках? Проверяет ли итоговый урок то, чему вы учили?'),
 st('Термины','Каждый термин написан верно и одинаково во всех четырёх уроках.'),
 st('Аяты и арабские слова','Сверьте их с источником.')])
d2=''.join([
 st('Ошибки в тексте','Прочитайте каждый слайд вслух. Исправьте ошибки в словах, окончаниях и знаках препинания.'),
 st('Исправление на платформе','Внесите все исправления в задания 5, 6, 7 и 8 на учебной платформе.'),
 st('Отправка','Отправьте все четыре задания в бот ещё раз. Это ваш чистовой вариант.')])
PR=["Собери из прикреплённого файла презентацию .pptx. В файле один полный урок. Работай по шагам. После каждого шага остановись и жди моего «да».",
"Шаг 1. Покажи, как разделишь текст на слайды: номер слайда и его текст. Презентацию пока не делай.",
"Шаг 2. Собери файл .pptx. Мой текст перенеси дословно. Оформление возьми с прикреплённой картинки-образца: фон, цвета, шрифт, плашки. Если заметишь ошибку, не исправляй её.",
"Шаг 3. Сравни слайды с моим файлом и покажи список замечаний: номер слайда, что пропущено, изменено или написано с ошибкой, как предлагаешь исправить. Сам ничего не исправляй.",
"Шаг 4. Спроси по каждому замечанию: «Вносить?» Исправь только то, на что я ответила «да», и пришли готовый файл.",
"Всегда: без моего «да» ничего не меняй. Мой текст не сокращай и не дополняй. Арабский текст и огласовки копируй без изменений. Если что-то непонятно, спроси меня."]
prm='\n\n'.join(PR)
pics=''.join(f'<div class="c"><h3><label for="p{i}">{t}</label></h3><textarea id="p{i}" data-p="{i}" rows="6" placeholder="№ 1. Что на картинке: …&#10;После каких слов в тексте: …&#10;Где на слайде: справа / слева / внизу / на весь слайд&#10;Картинка: прикреплю / вставлю сама"></textarea></div>' for i,t in enumerate(['Вводный урок','Первый урок','Комбинированный урок','Итоговый урок'],1))
body=f'''<div class="wrap"><div class="drf">Черновик для просмотра. На учебной платформе пока ничего не изменено.</div>
<header class="hero2"><div class="chip"><i></i>Урок 9 · Самостоятельная работа</div><h1>Чистовой вариант четырёх уроков</h1><p class="lead">Вы построили четыре урока. Теперь посмотрите на них целиком, исправьте ошибки и подготовьте чистовой вариант. <b>На него вы будете накладывать дизайн.</b></p><p class="lead" style="margin:0"><b>На работу: 2 дня.</b></p></header>
<section class="sec"><div class="lab">День 1</div><h2>Проверяете сами</h2><p class="lead">Откройте задания 5, 6, 7 и 8. Отмечайте галочкой то, что уже проверили.</p><div class="grid g1">{d1}</div></section>
<section class="sec"><div class="lab">День 1</div><h2>Мои картинки</h2><p class="lead">Пока читаете уроки, выпишите для каждого, где нужна картинка. Номера слайдов не пишите: нейросеть назовёт их на сборке. Записи сохраняются на вашем устройстве и попадут в промпт.</p><ul class="pl"><li>Прикрепляйте только свою картинку или ту, которую разрешено использовать.</li><li>Фото людей и имена не загружайте.</li><li>Перед сдачей презентации пустых рамок не должно остаться.</li></ul><div class="grid g1" style="margin-top:16px">{pics}</div></section>
<section class="sec"><div class="lab">День 2</div><h2>Исправляете и сдаёте</h2><div class="grid g1">{d2}</div><p class="cnt" id="cnt" aria-live="polite"></p></section>
<section class="next"><div class="lab">Исправить и отправить</div><h2>Ваши четыре урока</h2><p>Откройте задание, внесите исправления прямо в поля и отправьте в бот ещё раз.</p><div class="lnk" style="margin-top:18px">{''.join(f'<a class="go2" href="{P}konstruktor.html#l{i}" target="_blank" rel="noopener">Задание {i}</a>' for i in (5,6,7,8))}</div></section>
<div class="key" style="margin-bottom:22px">Результат: четыре урока без ошибок, готовые к дизайну.</div>
<section class="sec opt"><div class="lab">Дополнительно · по желанию</div><h2>Знакомство с нейросетью Kimi</h2><p class="lead" style="color:#4a4f45">Если вы уже работаете в ChatGPT, Gemini, Grok или другой нейросети, продолжайте в ней. Kimi изучать не обязательно.</p><p style="font-weight:600;margin:0 0 8px">Загляните сюда, если:</p><ul class="pl"><li>у вас ещё нет своей нейросети;</li><li>вы хотите сравнить, как разные нейросети делают дизайн;</li><li>вы хотите освоить Kimi для будущих уроков.</li></ul><p style="font-size:16.5px;line-height:1.55">Начать можно бесплатно. Платный тариф стоит около 20 долларов в месяц.</p><div class="lnk"><a class="go2" href="{P}kimi-1.html" target="_blank" rel="noopener">Как войти и настроить</a><a class="go2" href="{P}kimi-2.html" target="_blank" rel="noopener">Как собрать презентацию</a></div><p style="font-weight:600;margin:20px 0 0">Сначала закончите чистовой вариант. Kimi можно посмотреть параллельно или позже.</p></section>
<img class="sig" src="{sig}" alt="Rem">
</div>
<script>(function(){{var b=[].slice.call(document.querySelectorAll('[data-c]')),K='dfk_ur9',s={{}};try{{s=JSON.parse(localStorage.getItem(K))||{{}}}}catch(e){{}}
function r(){{var k=b.filter(function(x){{return x.checked}}).length;document.getElementById('cnt').textContent=k==b.length?'Всё проверено. Можно отправлять.':'Проверено: '+k+' из '+b.length}}
document.querySelectorAll('[data-p]').forEach(function(t){{var k='dfk_pics'+t.dataset.p;try{{t.value=localStorage.getItem(k)||''}}catch(e){{}}t.oninput=function(){{try{{localStorage.setItem(k,t.value)}}catch(e){{}}}}}});
b.forEach(function(x){{x.checked=!!s[x.dataset.c];x.onchange=function(){{s[x.dataset.c]=x.checked;try{{localStorage.setItem(K,JSON.stringify(s))}}catch(e){{}}r()}}}});r();
}})()</script>'''
open('preview/urok9/index.html','w',encoding='utf-8').write(f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Урок 9. Чистовой вариант четырёх уроков</title><style>{css}</style></head><body>{body}</body></html>')

# рабочая страница: относительные ссылки, без строки «Черновик»
raw=re.search(r'<style>(.*?)</style>',src,re.S)[1]
live=css
for m in set(re.findall(r'url\((img/[^)]+)\)',raw)):
    live=live.replace('data:font/woff2;base64,'+base64.b64encode(open(m,'rb').read()).decode(),m)
lb=re.sub(r'<div class="drf">.*?</div>','',body,count=1).replace(sig,'img/rem_podpis_grafit.png').replace(P,'').replace(' target="_blank" rel="noopener"','')
open('urok-9.html','w',encoding='utf-8').write(f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Чистовой вариант четырёх уроков</title><style>{live}</style></head><body>{lb}</body></html>')
