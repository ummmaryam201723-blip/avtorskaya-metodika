/* 26.12.2026: программа 20 уроков → 15. Один раз переносит сохранённые записи ученицы на новые номера. Ничего не удаляет: записи убранных уроков остаются под именем dfk_old… */
(function(){
var M={11:10,18:13,19:14,20:15};
window.num15map=function(k){var m=k.match(/^dfk_(st|sent|adds|l)(\d+)(_.*)?$/);if(!m||(m[1]=='l')!==!!m[3])return k;var n=+m[2];if(n<9)return k;return M[n]?'dfk_'+m[1]+M[n]+(m[3]||''):'dfk_old_'+m[1]+n+(m[3]||'')};
try{if(localStorage.getItem('dfk_num15'))return;var a=[],i,k;for(i=0;i<localStorage.length;i++){k=localStorage.key(i);if(k.indexOf('dfk_')==0&&window.num15map(k)!==k)a.push([k,localStorage.getItem(k)])}
a.forEach(function(x){localStorage.removeItem(x[0])});a.forEach(function(x){localStorage.setItem(window.num15map(x[0]),x[1])});localStorage.setItem('dfk_num15','1')}catch(e){}
})();
