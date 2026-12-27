# вставляет шаги и промпты из urok-10-shagi.html в карточку урока 10 на главной
import re
src=open('urok-10-shagi.html',encoding='utf-8').read()
body=re.search(r'<main>(.*)</main>',src,re.S).group(1)
body=body[body.index('<section>'):]
body=body.replace('<section>','<div class="st">').replace('</section>','</div>')
body=body.replace('<h2>','<h4>').replace('</h2>','</h4>').replace('<h3>','<h5>').replace('</h3>','</h5>')
body=body.replace('data-cp="','data-cp="sh-').replace(' id="',' id="sh-').replace('<img ','<img loading="lazy" ')
body=re.sub(r'class="(go|lab|pics|prm|q)"',r'class="sh-\1"',body)
css=('<style>.sh10 .st{background:#fff;border-radius:20px;padding:14px;margin:12px 0;box-shadow:0 4px 14px #0000000f;text-align:left}'
'.sh10 h4{font-size:19px;margin:4px 0 8px}.sh10 h5{font-size:16px;margin:14px 0 4px}.sh10 p{margin:8px 0}'
'.sh10 .sh-lab{font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:#713B43;font-weight:700}'
'.sh10 .sh-prm{white-space:pre-wrap;background:#f1f0ea;border-radius:14px;padding:12px;font-size:15px;max-height:240px;overflow:auto}'
'.sh10 button,.sh10 .sh-go{display:inline-block;border:0;border-radius:30px;background:#7F8E67;color:#fff;font:600 15px/1.3 inherit;font-family:inherit;padding:10px 18px;margin:8px 0;text-decoration:none;cursor:pointer}'
'.sh10 .sh-q{display:flex;gap:10px;align-items:center;justify-content:space-between;background:#f1f0ea;border-radius:14px;padding:4px 8px 4px 12px;margin:6px 0;font-size:15px}.sh10 .sh-q button{flex:none;margin:2px 0}'
'.sh10 .sh-pics{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:10px 0;max-width:440px;align-items:start}.sh10 .sh-pics img{width:100%;border-radius:12px}'
'#sh10>summary{display:block;cursor:pointer;background:#7F8E67;color:#fff;border-radius:30px;padding:14px 20px;font-weight:700;margin:10px 0}</style>')
js=('<script>document.getElementById("sh10").addEventListener("click",function(ev){var b=ev.target.closest("[data-cp]");if(!b)return;ev.preventDefault();'
'var el=document.getElementById(b.dataset.cp),t=el.textContent,old=b.textContent;function ok(){b.textContent="Скопировано ✓";setTimeout(function(){b.textContent=old},1500)}'
'function sel(){var r=document.createRange();r.selectNodeContents(el);var s=getSelection();s.removeAllRanges();s.addRange(r);try{if(document.execCommand("copy"))ok()}catch(e){}}'
'if(navigator.clipboard)navigator.clipboard.writeText(t).then(ok,sel);else sel()});</script>')
block='<!--sh10-->'+css+'<details id="sh10" class="sh10"><summary>Шаги сборки в ChatGPT и промпты</summary>'+body+'</details>'+js+'<!--/sh10-->'
s=open('index.html',encoding='utf-8').read()
if '<!--sh10-->' in s:
    s=re.sub(r'<!--sh10-->.*?<!--/sh10-->',lambda m:block,s,flags=re.S)
else:
    a='Три пробных дизайна, выбор одного и готовые промпты.</p>'
    assert s.count(a)==1
    s=s.replace(a,a+block)
    s=s.replace('<a class="ch pres" style="--i:2" href="urok-10-shagi.html">Шаги и промпты</a><a class="ch main" style="--i:3" href="konstruktor.html#l10">','<a class="ch main" style="--i:2" href="konstruktor.html#l10">')
open('index.html','w',encoding='utf-8').write(s)
