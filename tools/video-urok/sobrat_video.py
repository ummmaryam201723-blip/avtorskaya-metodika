#!/usr/bin/env python3
"""Сборка видеоурока дипломной программы: слайды + голосовые + обложка и финал.
Запуск:  python3 -I sobrat_video.py zadanie.json
zadanie.json:
{
 "urok": 3,
 "nazvanie": "Анализ материалов<br>и авторский вклад",
 "pometka": "ТЕОРИЯ",
 "podzagolovok": "Только объяснение, без обсуждения.",
 "pptx": "/путь/Урок 3 · презентация.pptx",
 "out": "/путь/Урок 3 · видео.mp4",
 "slaydy": [["01","/путь/a.ogg",0,23.5], ["02","/путь/a.ogg",26.8,37.5], ...]
}
Каждый элемент slaydy: номер слайда, файл голосового, начало и конец (секунды) в этом файле.
Если начало/конец не указаны (null) — обрезаются по тишине автоматически.
"""
import json,os,re,subprocess,sys,wave,shutil
import numpy as np
from scipy.signal import find_peaks
HERE=os.path.dirname(os.path.abspath(__file__))
SR=48000;FPS=30
TD=0.6            # растворение между слайдами, с
COVER=4.0;END=5.0 # обложка и финал, с
TEMPO_VS_START=1.28  # единый темп = темп первых трёх слайдов ×1.28
TEMPO_MIN,TEMPO_MAX=1.12,1.6
MAXPAUSE=1.3;LONGPAUSE=3.0  # паузы длиннее 1.3 с сокращаются; «пауза на задание» (>4 с) — до 3 с
LUFS=-16
# «бархатный» ровный голос: срез гула, тёплые низкие середины, мягче резкие верхи и шипящие, ровная громкость внутри фразы
VOICE='highpass=f=75,equalizer=f=170:t=q:w=1.0:g=2.5,equalizer=f=3200:t=q:w=1.4:g=-2.0,deesser=i=0.35:m=0.5:f=0.5,acompressor=threshold=-24dB:ratio=2.5:attack=15:release=250:makeup=2,'

def sh(*a,**k): return subprocess.run(list(a),check=True,**k)
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def pcm(f,s,e,sr=SR):
    a=['ffmpeg','-v','error']+(['-ss',str(s)] if s is not None else [])+(['-to',str(e)] if e is not None else [])+['-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-']
    return np.frombuffer(subprocess.run(a,capture_output=True).stdout,dtype=np.float32).copy()
def autotrim(f):
    t=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','silencedetect=noise=-35dB:d=0.8','-f','null','-'],capture_output=True,text=True).stderr
    st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',t)];en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',t)]
    D=dur(f);s=max(0,min(en[0],3.5)-0.3) if st and st[0]==0 and en else 0.5
    e=st[-1]+0.4 if st and (len(en)<len(st) or en[-1]>=D-0.3) else D
    return s,min(e,D)
def rate(x,sr=16000):
    env=np.sqrt(np.convolve(x**2,np.ones(400)/400,'same'))[::160];env=np.convolve(env,np.ones(6)/6,'same')
    thr=max(env.max()*0.08,1e-4);vt=0;run=0
    for v in env>thr:
        if v: vt+=(run if run<=35 else 0)+1;run=0
        else: run+=1
    pk,_=find_peaks(env,height=thr*2.2,distance=8,prominence=thr*1.2)
    return len(pk)/max(vt/100,1)
def squeeze(x):
    w=int(SR*0.02);env=np.sqrt(np.convolve(x**2,np.ones(w)/w,'same'));sil=env<max(env.max()*0.03,5e-4)
    out=[];i=0;N=len(x);mn=int(SR*MAXPAUSE)
    while i<N:
        j=i
        if sil[i]:
            while j<N and sil[j]: j+=1
            L=j-i;out.append(x[i:i+(L if L<=mn else (int(SR*LONGPAUSE) if L>SR*4 else mn))])
        else:
            while j<N and not sil[j]: j+=1
            out.append(x[i:j])
        i=j
    return np.concatenate(out)
def kadr(path,body,shot):
    from playwright.sync_api import sync_playwright
    html=open(os.path.join(HERE,'kadr.html')).read().replace('{{BODY}}',body)
    tmp=os.path.join(HERE,'_k.html');open(tmp,'w').write(html)
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+tmp);pg.wait_for_timeout(500);pg.screenshot(path=shot);b.close()
    os.remove(tmp)

def main(cfg):
    C=json.load(open(cfg));W=os.path.join(os.path.dirname(os.path.abspath(C['out'])),'_video_tmp');os.makedirs(W,exist_ok=True)
    n=C['urok'];tag=f"УРОК {n} · {C.get('pometka','ТЕОРИЯ')}"
    # 1. слайды в PNG 1920×1080
    sh('soffice','--headless','--convert-to','pdf','--outdir',W,C['pptx'],capture_output=True)
    pdf=os.path.join(W,os.path.splitext(os.path.basename(C['pptx']))[0]+'.pdf')
    sh('pdftoppm','-png','-scale-to-x','1920','-scale-to-y','1080',pdf,os.path.join(W,'sl'))
    pngs=sorted(f for f in os.listdir(W) if f.startswith('sl-'));pad=len(pngs[0])-7
    # 2. обложка и финал
    kadr(None,f'<span class="tag">{tag}</span><h1>{C["nazvanie"]}</h1><p>{C.get("podzagolovok","Только объяснение, без обсуждения.")}</p><p class="sm">Авторская методика: от идеи до диплома</p>',os.path.join(W,'cover.png'))
    kadr(None,f'<span class="tag">{tag}</span><h1>Баракаллаху фикунна!</h1><p>Успешного выполнения домашнего задания к уроку {n}.</p><p class="sm">Задание — в разделе «Домашние задания» на учебной платформе.</p>',os.path.join(W,'end.png'))
    # 3. звук: обрезка, темп, паузы, громкость
    segs=[]
    for num,f,s,e in C['slaydy']:
        if s is None or e is None: s,e=autotrim(f)
        segs.append((num,f,s,e,rate(pcm(f,s,e,16000))))
    TARGET=np.mean([r for *_,r in segs[:3]])*TEMPO_VS_START
    items=[]
    for num,f,s,e,r in segs:
        y=squeeze(pcm(f,s,e));wv=os.path.join(W,f'p_{num}.wav')
        with wave.open(wv,'wb') as o: o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
        t=min(TEMPO_MAX,max(TEMPO_MIN,TARGET/r));q=os.path.join(W,f'q_{num}.wav')
        sh('ffmpeg','-y','-v','error','-i',wv,'-af',f'{VOICE}atempo={t:.3f},loudnorm=I=-18:TP=-2:LRA=7,apad=pad_dur=0.8,aresample={SR}','-ac','2',q)
        items.append((os.path.join(W,f'sl-{int(num):0{pad}d}.png'),q,dur(q)))
    # 4. видео: обложка → слайды с растворением → финал
    seq=[(os.path.join(W,'cover.png'),None,COVER)]+items+[(os.path.join(W,'end.png'),None,END)]
    inp=[];fc=[];N=len(seq)
    for img,_,d in seq: inp+=['-loop','1','-framerate',str(FPS),'-t',f'{d:.3f}','-i',img]
    for img,a,d in seq: inp+=(['-i',a] if a else ['-f','lavfi','-t',f'{d:.3f}','-i',f'anullsrc=r={SR}:cl=stereo'])
    for k in range(N): fc.append(f'[{k}:v]format=yuv420p,setsar=1[v{k}]')
    cur='v0';acc=seq[0][2];cura=f'[{N}:a]'
    for k in range(1,N):
        off=acc-TD;fc.append(f'[{cur}][v{k}]xfade=transition=fade:duration={TD}:offset={off:.3f}[x{k}]');cur=f'x{k}'
        fc.append(f'{cura}[{N+k}:a]acrossfade=d={TD}:c1=tri:c2=tri[a{k}]');cura=f'[a{k}]';acc=off+seq[k][2]
    fc.append(f'[{cur}]fade=t=in:st=0:d=1.0,fade=t=out:st={acc-2.0:.3f}:d=2.0[vout]')
    fc.append(f'{cura}afade=t=in:st=0:d=0.8,afade=t=out:st={acc-2.0:.3f}:d=2.0,loudnorm=I={LUFS}:TP=-1.5:LRA=9[aout]')
    open(os.path.join(W,'fc.txt'),'w').write(';\n'.join(fc))
    tmpv=os.path.join(W,'v.mp4')
    sh('ffmpeg','-y','-v','error',*inp,'-filter_complex_script',os.path.join(W,'fc.txt'),'-map','[vout]','-map','[aout]','-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p','-r',str(FPS),'-c:a','aac','-b:a','192k','-ar',str(SR),tmpv)
    # 5. обложка видео в Telegram = кадр обложки
    sh('ffmpeg','-y','-v','error','-i',tmpv,'-i',os.path.join(W,'cover.png'),'-map','0','-map','1','-c','copy','-c:v:1','png','-disposition:v:1','attached_pic','-movflags','+faststart',C['out'])
    print('Готово:',C['out'],round(dur(C['out'])/60,1),'мин')

if __name__=='__main__': main(sys.argv[1])
