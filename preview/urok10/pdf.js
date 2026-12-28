/* PDF из ответов ученицы: страница = слайд. Картинка страницы + невидимый точный текст для нейросети. */
function slideTexts(w,n){
 var d=w.document.getElementById('d'+n),out=[];if(!d)return out;
 var Q='textarea[data-n],textarea[data-pr]',boxes=[].slice.call(d.querySelectorAll('.sl'));
 if(!boxes.length)boxes=[].slice.call(d.querySelectorAll(Q)).map(function(t){return {querySelectorAll:function(){return [t]},getAttribute:function(){return null},querySelector:function(){return null}}});
 boxes.forEach(function(b){
  var card=b.getAttribute('data-prcard');if(card&&w.ST.get('l8_off_'+card)=='1')return;
  var lines=[],term={};
  [].slice.call(b.querySelectorAll(Q)).forEach(function(t){
   var pr=t.getAttribute('data-pr'),k=t.getAttribute('data-k'),id=pr?pr+'_'+k:t.getAttribute('data-id'),x=w.v(pr?n:t.getAttribute('data-n'),id);
   if(!x||/^(p_\w\w|ind)_p$/.test(id)||/^ind_s\d/.test(id)||id=='z02p')return;/* z02p — мягкое вступление: говорят словами */
   if(pr=='trm'&&/^b\d/.test(k)&&term[k.slice(1)]!==undefined){lines[term[k.slice(1)]]+=' — '+x;return}
   if(pr=='trm'&&/^a\d/.test(k))term[k.slice(1)]=lines.length;
   var h=pr&&t.parentNode.querySelector&&t.parentNode.parentNode.className=='fr'?t.parentNode.querySelector('h5'):null;
   lines.push(h?h.textContent.trim()+': '+x:x)});
  if(!lines.length)return;
  var nm=card&&b.querySelector('.prn small');if(nm)lines.unshift(nm.textContent.trim());
  out.push(lines.join('\n'))});
 return out}
function adds(w,n){return w.getAdds(n).filter(function(x){return (x.w||'').trim()})}
/* в PDF арабские куски пишутся в видимом порядке, тогда извлекается правильный текст */
function visual(l){return l.replace(/[\u0600-\u06FF\u0750-\u077F](?:[\u0600-\u06FF\u0750-\u077F\s:.,()«»-]*[\u0600-\u06FF\u0750-\u077F])?/g,function(m){return m.split('').reverse().join('')})}
function pageCanvas(text){
 var W=1600,H=900,c=document.createElement('canvas');c.width=W;c.height=H;var g=c.getContext('2d');
 g.fillStyle='#fff';g.fillRect(0,0,W,H);g.fillStyle='#222';g.textBaseline='top';
 var size=48,lines;
 for(;;size-=2){g.font=size+'px Georgia,"Times New Roman",serif';lines=[];
  text.split('\n').forEach(function(p){var l='';p.split(' ').forEach(function(wd){var t=l?l+' '+wd:wd;if(g.measureText(t).width>W-200&&l){lines.push(l);l=wd}else l=t});lines.push(l)});
  if(lines.length*size*1.45<=H-140||size<=18)break}
 lines.forEach(function(l,i){g.fillText(l,100,70+i*size*1.45)});
 return {canvas:c,lines:lines,size:size}}
function makeSlidesPdf(texts){
 var enc=new TextEncoder(),parts=[],len=0,off=[],N=texts.length;
 function put(x){var a=typeof x=='string'?enc.encode(x):x;parts.push(a);len+=a.length}
 function obj(i,dict,stream){off[i]=len;put(i+' 0 obj\n');if(stream){put(dict.replace(/>>$/,' /Length '+stream.length+' >>')+'\nstream\n');put(stream);put('\nendstream')}else put(dict);put('\nendobj\n')}
 function hex(s){var h='';for(var i=0;i<s.length;i++)h+=('000'+s.charCodeAt(i).toString(16)).slice(-4);return h}
 put('%PDF-1.6\n');
 obj(1,'<< /Type /Catalog /Pages 2 0 R >>');
 var kids='';for(var i=0;i<N;i++)kids+=(7+i*3)+' 0 R ';
 obj(2,'<< /Type /Pages /Count '+N+' /Kids ['+kids+'] >>');
 obj(3,'<< /Type /Font /Subtype /Type0 /BaseFont /TextLayer /Encoding /Identity-H /DescendantFonts [4 0 R] /ToUnicode 6 0 R >>');
 obj(4,'<< /Type /Font /Subtype /CIDFontType2 /BaseFont /TextLayer /CIDSystemInfo << /Registry (Adobe) /Ordering (Identity) /Supplement 0 >> /FontDescriptor 5 0 R /DW 500 >>');
 obj(5,'<< /Type /FontDescriptor /FontName /TextLayer /Flags 4 /FontBBox [0 -200 1000 900] /ItalicAngle 0 /Ascent 900 /Descent -200 /CapHeight 700 /StemV 80 >>');
 var cmap='/CIDInit /ProcSet findresource begin 12 dict begin begincmap /CMapName /U def /CMapType 2 def 1 begincodespacerange <0000> <FFFF> endcodespacerange\n';
 var rg=[];for(var h=0;h<256;h++){if(h>=0xD8&&h<=0xDF)continue;var p=('0'+h.toString(16)).slice(-2);rg.push('<'+p+'00> <'+p+'FF> <'+p+'00>')}
 for(var k=0;k<rg.length;k+=100){var s=rg.slice(k,k+100);cmap+=s.length+' beginbfrange\n'+s.join('\n')+'\nendbfrange\n'}
 cmap+='endcmap CMapName currentdict /CMap defineresource pop end end';
 obj(6,'<< >>',enc.encode(cmap));
 texts.forEach(function(t,i){var pc=pageCanvas(t),b=atob(pc.canvas.toDataURL('image/jpeg',0.9).split(',')[1]),img=new Uint8Array(b.length);for(var j=0;j<b.length;j++)img[j]=b.charCodeAt(j);
  var p=7+i*3,cs='q 960 0 0 540 0 0 cm /I Do Q\nBT 3 Tr\n';
  pc.lines.forEach(function(l,n){if(!l)return;var fs=pc.size*0.6,y=540-(70+n*pc.size*1.45)*0.6-fs;cs+='/F '+fs.toFixed(1)+' Tf 1 0 0 1 60 '+y.toFixed(1)+' Tm <'+hex(visual(l))+'> Tj\n'});cs+='ET';
  obj(p,'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 960 540] /Resources << /Font << /F 3 0 R >> /XObject << /I '+(p+2)+' 0 R >> >> /Contents '+(p+1)+' 0 R >>');
  obj(p+1,'<< >>',enc.encode(cs));
  obj(p+2,'<< /Type /XObject /Subtype /Image /Width 1600 /Height 900 /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode >>',img)});
 var x=len,total=6+N*3;put('xref\n0 '+(total+1)+'\n0000000000 65535 f \n');for(var q=1;q<=total;q++)put(('000000000'+off[q]).slice(-10)+' 00000 n \n');
 put('trailer\n<< /Size '+(total+1)+' /Root 1 0 R >>\nstartxref\n'+x+'\n%%EOF');
 return new Blob(parts,{type:'application/pdf'})}
