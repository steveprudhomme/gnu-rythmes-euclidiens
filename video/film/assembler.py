"""Monter la visite complète à partir des prises et du catalogue de l'atlas."""
import json, math, subprocess, sys, wave, io
from pathlib import Path
from zipfile import ZipFile
import numpy as np
from PIL import Image, ImageDraw
ROOT=Path(__file__).resolve().parents[2]
DEST=ROOT/'video/film'
WORK=ROOT/'build/film'
sys.path.insert(0,str(ROOT/'video/pilote'))
sys.path.insert(0,str(ROOT/'scripts'))
from gestes import hand, positions, NAMES
from monter import para, frame_base, label, emblem, font, sole, load_audio, stamp, DARK, PALE, GOLD, GREEN, MUTE, INK, LIGHT, pymupdf

def fit(d,x,y,s,width,size=23,style='ui',color=INK):
    while size>11 and d.textlength(s,font=font(size,style))>width:size-=1
    label(d,x,y,s,size,style,color)

def cercle(d,g,step=None):
    cx,cy,r=239,413,127
    pts=[(round(cx+r*math.sin(i*2*math.pi/len(g))),round(cy-r*math.cos(i*2*math.pi/len(g)))) for i in range(len(g))]
    on=[p for p,b in zip(pts,g) if b=='1']
    d.ellipse((cx-r,cy-r,cx+r,cy+r),outline='#729b90',width=2)
    d.line(on+[on[0]],fill='#94bcac',width=3)
    for j,(x,y) in enumerate(pts):
        d.ellipse((x-6,y-6,x+6,y+6),fill=PALE if g[j]=='1' else DARK,outline=PALE,width=2)
        if j==step:d.ellipse((x-11,y-11,x+11,y+11),outline=GOLD,width=4)
    if step is not None:label(d,cx,cy,str(step+1),40,'serif',GOLD,'mm')

def sheet(m):
    f=ROOT/'build/print'/f"{m['id']:02}.cropped.pdf"
    with pymupdf.open(f) as pdf:
        pix=pdf[0].get_pixmap(matrix=pymupdf.Matrix(6,6),alpha=False)
        im=Image.open(io.BytesIO(pix.tobytes('png'))).convert('RGB')
    im.thumbnail((710,144),Image.Resampling.LANCZOS)
    return im

def slide(m):
    g=m['grid'];rows=m['rows'];name=rows[0]['name']
    im=frame_base(f"VISITE   /   {m['id']:02} SUR 80", name, f"{g.count('1')} frappes   ·   {len(g)} croches par cycle")
    d=ImageDraw.Draw(im);d.rounded_rectangle((52,226,426,631),20,fill=DARK)
    cercle(d,g)
    label(d,239,585,'GRILLE CIRCULAIRE',17,'bold',PALE,'mm')
    pitch=min(75,404//len(rows))
    for i,row in enumerate(rows):
        y=228+i*pitch;x=459
        for code,alt in row['geo']['flags']:x+=emblem(im,code,x,y+4,22)+5
        fit(d,x+5,y,row['name']+('  ·  '+row['other'] if row['other'] else ''),1210-x,23,'bold')
        fit(d,459,y+28,row['geo']['text']+'   ·   '+row['cite'],755,17,'ui',MUTE)
    fit(d,55,658,m['chant'],1165,22,'bold',GREEN)
    return im

def exercise(m,bpm):
    g=m['grid'];n=len(g);p=m.get('podo');words=m['chant'].replace('/',' ').split();assert len(words)==n
    im=frame_base(f"MOTIF   /   {m['id']:02}",m['rows'][0]['name'],('Percussion · écoute, puis frappe avec le cercle' if bpm==60 else 'Konnakol · une syllabe par croche, métronome à la noire'))
    d=ImageDraw.Draw(im);d.rounded_rectangle((52,226,426,631),20,fill=DARK)
    score=sheet(m);im.paste(score,(475+(720-score.width)//2,255+(145-score.height)//2))
    label(d,480,445,'CROCHES DU CYCLE',17,'bold',GREEN)
    label(d,480,568,f'{bpm} BPM   ·   clic à la noire   ·   4 tours',22,'bold',GREEN)
    x=55
    for c,_ in m['rows'][0]['geo']['flags']:x+=emblem(im,c,x,662,23)+5
    fit(d,x+4,659,m['rows'][0]['geo']['text'],1150-x,20,'ui',MUTE)
    for j in range(n):
        pic=im.copy();d=ImageDraw.Draw(pic)
        if p:
            code=p['pas'][j];nm={'D':'Pied droit','G':'Pied gauche','Dp':'Pointe droite','Dt':'Talon droit','–':'Silence'}[code]
            for xx,right in [(187,False),(292,True)]:
                active=(code.startswith('D') if right else code=='G')
                sole(d,xx,418,right,active and code!='Dt',code=='Dp')
                if active and code=='Dt':d.ellipse((xx-13,448,xx+10,467),fill=GOLD)
                label(d,xx,507,'D' if right else 'G',19,'bold',PALE,'mm')
            label(d,239,570,nm+(' · accent' if j+1 in p['accents'] else ''),23,'bold',GOLD,'mm')
        else:
            cercle(d,g,j);label(d,239,578,words[j] if bpm==120 else ('Frappe' if g[j]=='1' else 'Silence'),26,'bold',GOLD,'mm')
        for k in range(n):
            xx=480+round(k*718/n);end=480+round((k+1)*718/n)-2
            d.rounded_rectangle((xx,489,end,538),3,fill=GREEN if j==k else PALE)
            label(d,(xx+end)//2,514,words[k] if bpm==120 else str(k+1),min(20,int(610/n)),'bold',LIGHT if j==k else INK,'mm')
        gesture=positions(g)[j]
        icon=hand(gesture).resize((62,64),Image.Resampling.LANCZOS)
        pic.paste(icon,(942,555),icon)
        label(d,1014,575,NAMES[gesture],22,'bold',GREEN)
        yield pic

def history_card(m):
    row=m['rows'][0]
    history=m['history']
    im=frame_base(f"REPÈRE HISTORIQUE   /   {m['id']:02}",row['name'],row['geo']['text'])
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((52,226,426,631),20,fill=DARK)
    cercle(d,m['grid'])
    label(d,239,585,'GRILLE DU MOTIF',17,'bold',PALE,'mm')
    x=475
    for code,_ in row['geo']['flags']:
        x+=emblem(im,code,x,248,36)+10
    para(d,475,310,history['texte'],715,32,47,INK)
    fit(d,475,593,history['court'],714,19,'ui',MUTE)
    return im

def clip(path,images,rate,frames=None):
    cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-framerate',str(rate),'-i','pipe:0','-vf','fps=4'+(f',tpad=stop_mode=clone:stop_duration={frames/4+1}' if frames else '')]
    if frames:cmd+=['-frames:v',str(frames)]
    proc=subprocess.Popen(cmd+['-c:v','libx264','-threads','3','-preset','veryfast','-crf','21','-bf','0','-pix_fmt','yuv420p','-video_track_timescale','24000',str(path)],stdin=subprocess.PIPE)
    try:
        for im in images:proc.stdin.write(im.tobytes())
    finally:proc.stdin.close()
    if proc.wait():raise RuntimeError(path)

def make():
    from guide import add_guide
    WORK.mkdir(parents=True,exist_ok=True)
    subprocess.run(['node',str(DEST/'catalogue.cjs')],cwd=ROOT,check=True)
    atlas=json.loads((WORK/'catalogue.json').read_text(encoding='utf8'))
    nar=dict(json.loads((DEST/'narration.json').read_text(encoding='utf8')))
    if (DEST/'narration.zip').is_file():
        with ZipFile(DEST/'narration.zip') as z:
            for k in nar:
                z.extract(k+'.wav',WORK)
    with ZipFile(DEST/'histoire-voix.zip') as z:
        for key in nar:
            z.extract('hist-'+key+'.wav',WORK)
    timeline=[];chapters=[];subs=[];total=0
    with wave.open(str(WORK/'piste.wav'),'wb') as out:
        out.setparams((1,2,24000,0,'NONE','none'))
        total=add_guide(atlas,timeline,subs,out,clip,cercle,sheet,slide,exercise)
        chapters.append(('Intro','Lire l’atlas rythmique',0,total))
        for m in atlas:
            key=f"{m['id']:02}"; name=m['rows'][0]['name'];start=total
            history_voice=load_audio(WORK/('hist-'+key+'.wav'))
            history_frames=math.ceil(len(history_voice)/6000)+1
            history_path=WORK/(key+'-histoire.mp4')
            clip(history_path,[history_card(m)],4,history_frames)
            timeline.append(history_path)
            out.writeframes(np.pad(history_voice,(0,history_frames*6000-len(history_voice))).tobytes())
            subs.append((start/4,start/4+len(history_voice)/24000,m['history']['texte']))
            total+=history_frames
            voice=load_audio(WORK/(key+'.wav'));frames=math.ceil(len(voice)/6000)+2
            still=slide(m)
            path=WORK/(key+'-intro.mp4')
            clip(path,[still],4,frames)
            timeline.append(path);out.writeframes(np.pad(voice,(0,frames*6000-len(voice))).tobytes())
            subs.append((total/4,(total+frames-1)/4,nar[key]));total+=frames
            for bpm in (60,120):
                path=WORK/f'{key}-{bpm}.mp4';clip(path,exercise(m,bpm),bpm//30)
                timeline.extend([path]*4);frames=4*len(m['grid'])*(120//bpm)
                a=load_audio(ROOT/m['tempo'][str(bpm)]['path']/('konnakol.wav' if bpm==120 else 'rythme-clic.wav'))
                size=frames*6000
                out.writeframes(np.tile(a,math.ceil(size/len(a)))[:size].tobytes());total+=frames
            chapters.append((key,name,start,total));print(key,total/4,flush=True)
    (WORK/'liste.txt').write_text(''.join("file '"+p.name+"'\n" for p in timeline),encoding='utf8')
    (WORK/'meta.txt').write_text(';FFMETADATA1\ntitle=Atlas rythmique · Les 80 motifs\n'+''.join(f'[CHAPTER]\nTIMEBASE=1/4\nSTART={a}\nEND={b}\ntitle={k} · {name}\n' for k,name,a,b in chapters),encoding='utf8')
    (DEST/'chapitres.tsv').write_text('motif\tnom\tdébut (s)\tfin exclusive (s)\n'+''.join(f'{k}\t{name}\t{a/4:.2f}\t{b/4:.2f}\n' for k,name,a,b in chapters),encoding='utf8')
    (DEST/'fr_CA.vtt').write_text('WEBVTT\n\n'+''.join(f"{stamp(a).replace(',','.')} --> {stamp(b).replace(',','.')}\n{s}\n\n" for a,b,s in subs),encoding='utf8')
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(WORK/'liste.txt'),'-i',str(WORK/'piste.wav'),'-f','ffmetadata','-i',str(WORK/'meta.txt'),'-i',str(DEST/'fr_CA.vtt'),'-map','0:v','-map','1:a','-map','3:s','-map_chapters','2','-map_metadata','2','-c:v','copy','-c:a','aac','-b:a','96k','-c:s','mov_text','-metadata:s:s:0','language=fra','-movflags','+faststart',str(WORK/'Atlas-rythmique-80.mp4')],check=True)
if __name__=='__main__':make()
