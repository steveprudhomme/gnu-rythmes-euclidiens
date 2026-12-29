"""Render the single 02/03 pilot. The chapter boundaries also serve as edit points."""
from pathlib import Path
from functools import lru_cache
import io
import json
import math
import re
import subprocess
import wave
from zipfile import ZipFile

import numpy as np
from PIL import Image, ImageDraw, ImageFont
import pymupdf

ROOT = Path(__file__).resolve().parents[2]
DEST = Path(__file__).resolve().parent
WORK = ROOT/"build"/"pilote"
RATE, FPS = 24000, 24
W,H = 1280,720
PAPER,INK,GREEN,PALE,GOLD = "#f7f3e8","#153b38","#006a59","#d9e8dd","#edba63"
LIGHT="#fffbef"
MUTE="#4c6561"
DARK="#102e2c"
GRID=(1,0,1,1)
FEET=("Pied droit entier","Silence","Pointe droite","Pied gauche")
WORDS=("TA","ka","TA","TA")
SOURCE02=ROOT/"rythmes"/"02-E3-4"
SOURCE03=ROOT/"rythmes"/"76-E3-4"
FONTDIR=Path("C:/Windows/Fonts")

@lru_cache(None)
def font(size,style="ui"):
    return ImageFont.truetype(str(FONTDIR/{"ui":"segoeui.ttf","bold":"segoeuib.ttf","serif":"georgia.ttf","italic":"georgiai.ttf"}[style]),size)

def label(d,x,y,s,n=24,style="ui",fill=INK,anchor="la"):
    d.text((x,y),s,font=font(n,style),fill=fill,anchor=anchor)

def para(d,x,y,s,width,n=24,leading=34,fill=MUTE):
    line=""
    for word in s.split():
        trial=(line+" "+word).strip()
        if d.textlength(trial,font=font(n))>width and line:
            label(d,x,y,line,n,fill=fill);y+=leading;line=word
        else:line=trial
    if line:label(d,x,y,line,n,fill=fill)
    return y+leading

@lru_cache(None)
def flag(code):
    with pymupdf.open(ROOT/"web"/"flags"/(code+".svg")) as pdf:
        page=pdf[0];scale=146/page.rect.width;pix=page.get_pixmap(matrix=pymupdf.Matrix(scale,scale),alpha=True)
        return Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGBA")

def emblem(im,code,x,y,h):
    f=flag(code);f=f.resize((round(h*f.width/f.height),h),Image.Resampling.LANCZOS)
    im.paste(f,(x,y),f)
    return f.width

def frame_base(section,title,sub):
    im=Image.new("RGB",(W,H),PAPER);d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,13),fill=GREEN)
    label(d,52,33,"ATLAS RYTHMIQUE",22,"bold",GREEN)
    label(d,1228,35,section,19,"bold",GREEN,"ra")
    label(d,50,83,title,51,"serif")
    label(d,54,162,sub,23,fill=MUTE)
    d.line((52,207,1228,207),fill="#adc1b4",width=2)
    return im

def ring(d,cx,cy,r,step=None,phase=0):
    pts=[(cx,cy-r),(cx+r,cy),(cx,cy+r),(cx-r,cy)]
    d.ellipse((cx-r,cy-r,cx+r,cy+r),outline="#88a59c",width=3)
    d.line([pts[i] for i in [0,2,3,0]],fill="#83b6aa",width=3)
    for i,(x,y) in enumerate(pts):
        d.ellipse((x-10,y-10,x+10,y+10),fill=(GOLD if i==0 else PALE) if GRID[i] else DARK,outline=PALE,width=3)
        xx=cx+(x-cx)*(r+29)/r;yy=cy+(y-cy)*(r+29)/r
        label(d,xx,yy,str(i+1),23,"bold",LIGHT,"mm")
    if step is not None:
        x,y=pts[step];a=19-round(5*phase)
        d.ellipse((x-a,y-a,x+a,y+a),outline=GOLD,width=4)
        ang=(step+phase)*math.pi/2
        x=cx+math.sin(ang)*r;y=cy-math.cos(ang)*r
        d.ellipse((x-4,y-4,x+4,y+4),fill=GOLD)

def sole(d,x,y,right,active,tip=False):
    # Plan view of the foot; the two contact zones distinguish toe and whole foot.
    dx=1 if right else -1
    coords=[(-19,-49),(-9,-59),(3,-63),(16,-58),(23,-44),(24,-22),(18,-4),(11,15),(12,33),(9,50),(1,56),(-12,55),(-18,46),(-17,28),(-12,8),(-16,-7),(-23,-27)]
    poly=[(x+dx*a,y+b) for a,b in coords]
    d.polygon(poly,fill=GOLD if active and not tip else "#5d8075")
    if active and tip:d.ellipse((x-19,y-54,x+20,y-23),fill=GOLD)
    d.line((x-25,y+65,x+25,y+65),fill=GOLD if active else "#55756e",width=3 if active else 1)

def notes(d,x,y,step,foot=False):
    xs=[x+50,x+187,x+324,x+461]
    d.line((x+8,y,x+525,y),fill=MUTE,width=2)
    d.line((x+522,y-12,x+522,y+12),fill=INK,width=3)
    d.line((x+530,y-12,x+530,y+12),fill=INK,width=5)
    for i in (0,2,3):
        xx=xs[i];col=GREEN if step!=i else "#ab481f"
        d.ellipse((xx-10,y-5,xx+9,y+6),fill=col)
        d.line((xx+8,y,xx+8,y-40),fill=col,width=3)
        if i in (2,3):d.line([(xx+8,y-40),(xx+18,y-29),(xx+21,y-21),(xx+19,y-13)],fill=col,width=3)
        if foot and i==0:d.line([(xx-8,y+10),(xx+8,y+15),(xx-8,y+20)],fill=col,width=2)
    return xs

@lru_cache(maxsize=240)
def playframe(kind,bpm,step,sub,cycle,hidden):
    foot=kind in ("foot","challenge"); voice=kind=="voice"
    title={"grid":"Trois frappes, quatre croches","foot":"Le ti-galop, pas à pas","voice":"Une syllabe par croche","challenge":"À toi de garder le pas"}[kind]
    subhead={"grid":"Écoute la cellule du motif 02, puis frappe avec elle.","foot":"Accente le premier appui. Reviens plus légèrement sur la pointe.","voice":"Le métronome marque les noires. La voix remplit les quatre croches.","challenge":"Deux tours avec les gestes, puis deux tours de mémoire."}[kind]
    im=frame_base("MOTIF 03   /   QUÉBEC" if foot or voice else "MOTIF 02   /   GRILLE",title,subhead)
    d=ImageDraw.Draw(im);ph=sub/(FPS*30/bpm)
    d.rounded_rectangle((52,227,464,635),20,fill=DARK)
    if foot and not hidden:
        for i,(x,right) in enumerate(((206,False),(310,True))):
            on=(right and step in (0,2)) or (not right and step==3)
            sole(d,x,433+(int(5*(1-ph)) if on else 0),right,on,step==2)
            label(d,x,546,"G" if not right else "D",21,"bold",PALE,"mm")
        label(d,258,294,"VUE DE TES PIEDS",18,"bold",PALE,"mm")
    else:
        ring(d,258,425,123,step,ph)
    label(d,258,600,("À toi !" if hidden else FEET[step]) if foot else (WORDS[step] if voice else ("Frappe" if GRID[step] else "Silence")),29,"bold",GOLD,"mm")
    label(d,512,250,"MESURE À DEUX TEMPS" if foot or voice else "CYCLE DE QUATRE CROCHES",18,"bold",GREEN)
    xs=notes(d,527,355,step,foot)
    for i,xx in enumerate(xs):
        active=step==i
        d.rounded_rectangle((xx-48,405,xx+48,476),12,fill=GREEN if active else PALE)
        label(d,xx,440,str(i+1),32,"bold",LIGHT if active else INK,"mm")
        token="•" if hidden else (WORDS[i] if voice else (("D","–","Dp","G")[i] if foot else ("frappe" if GRID[i] else "silence")))
        label(d,xx,514,token,23,"bold",INK,"mm")
    d.line((522,560,1204,560),fill="#b4c5ba",width=2)
    label(d,522,578,"TOUR   "+str(cycle)+" / 4",21,"bold",GREEN)
    label(d,1200,578,str(bpm)+" BPM  ·  à la noire",21,fill=MUTE,anchor="ra")
    label(d,54,663,"ÉTUDE RYTHMIQUE    /    02—03",17,"bold",MUTE)
    for i in range(4):
        d.rounded_rectangle((970+64*i,673,1023+64*i,680),3,fill=GREEN if i<cycle else "#c8d6cb")
    return im

@lru_cache(None)
def still(key):
    title,sub={
      "ouverture":("Une grille, deux façons de la jouer","Du calypso au ti-galop de reel"),
      "cercle":("Où tombe le silence ?","Suis le cercle dans le sens des aiguilles d’une montre."),
      "ecoute":("Essaie la cellule","Motif 02   ·   Quatre croches, à 60 BPM"),
      "noms":("Une grille dans plusieurs traditions","Cinq appellations associées au motif 02 dans l’atlas."),
      "quebec":("Le ti-galop de reel","Motif 03   ·   Québec   ·   Podorythmie en 2/4"),
      "geste":("Comment placer les pieds ?","Assieds-toi, les deux pieds posés devant toi."),
      "voix":("La voix compte le silence","Konnakol   ·   Quatre croches pour une mesure"),
      "defi":("Le défi à 120 BPM","Garde ton appui quand les gestes disparaissent."),
      "fin":("Qu’est-ce qui a changé ?","La même grille, deux lectures à comparer.")
    }[key]
    im=frame_base("CHAPITRE PILOTE   /   02—03",title,sub);d=ImageDraw.Draw(im)
    d.rounded_rectangle((52,230,547,644),20,fill=DARK)
    ring(d,300,423,120)
    label(d,300,601,"1    ·    3    ·    4",25,"bold",GOLD,"mm")
    x=592
    if key=="noms":
        for i,(name,region,code) in enumerate([("Calypso","Trinité","tt"),("Chorée trochoïde","Grèce antique · chouette d’Athènes","athenes"),("Cumbia","Colombie","co"),("Khalif-e-saghil","Perse médiévale · exemple ghaznévide","ghaznevides"),("Rumba · pas de danse","Cuba","cu")]):
            y=247+i*75
            if code:emblem(im,code,x,y+5,24)
            label(d,x+67,y,name,26,"bold");label(d,x+67,y+35,region,18,fill=MUTE)
    elif key in ("quebec","geste","defi"):
        emblem(im,"qc",x,249,40);label(d,x+80,247,"QUÉBEC",24,"bold",GREEN)
        for i,g in enumerate(FEET):
            y=318+i*66
            label(d,x,y,f"0{i+1}",23,"bold",GREEN);label(d,x+75,y,g,28,"bold" if i==0 else "ui")
            d.line((x,y+47,1202,y+47),fill="#c1d0c3",width=1)
    elif key=="ouverture":
        img=Image.open(ROOT/"documents"/"Atlas-rythmique-24x36-300ppp.png")
        img.thumbnail((610,361),Image.Resampling.LANCZOS);im.paste(img,(x,245))
        label(d,x,619,"Extrait de l’atlas imprimé  ·  cartes 02 et 03",18,fill=MUTE)
    elif key=="fin":
        label(d,x,248,"POUR REJOUER",19,"bold",GREEN)
        para(d,x,295,"Frappe aux pas 1, 3 et 4. Ajoute l’accent, puis change le pied qui répond.",610,32,44,INK)
        label(d,x,477,"Sources de la carte",22,"bold",GREEN)
        para(d,x,516,"Toussaint (2005) · Rythmes euclidiens. Oakes (1987) · International folk dance rhythms. Répertoire du patrimoine culturel du Québec · Podorythmie. Références complètes dans les fiches 02 et 03.",610,20,29)
    else:
        label(d,x,254,"QUATRE SUBDIVISIONS",19,"bold",GREEN)
        notes(d,x,374,None)
        for i,t in enumerate(WORDS if key=="voix" else ("1","2","3","4")):
            label(d,x+50+137*i,440,t,31,"bold",GREEN,"mm")
        para(d,x,525,"Sur « ka », les pieds se taisent. Le clic garde la pulsation." if key=="voix" else "Une noire, puis deux croches. Le deuxième pas prolonge la première note.",610,25,35)
    return im
# One continuous programme. Start times are calculated from the recorded speech.
PROGRAMME=[
    ("ouverture",),("cercle",),("ecoute",),("grid",60),("noms",),
    ("quebec",),("geste",),("ready",60),("foot",60),("voix",),("voice",60),
    ("defi",),("ready",120),("challenge",120),("fin",)]
CHAPTERS={"ouverture":"Ouverture","cercle":"02 · La grille commune",
          "quebec":"03 · Le ti-galop de reel","defi":"Défi à 120 BPM","fin":"Retour et sources"}

def stamp(seconds):
    ms=round(seconds*1000)
    return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"

def load_audio(path):
    with wave.open(str(path)) as w:
        assert w.getframerate()==RATE and w.getnchannels()==1 and w.getsampwidth()==2,path
        return np.frombuffer(w.readframes(w.getnframes()),"<i2").copy()

def run(cmd):
    subprocess.run(cmd,check=True)

def pan_to_cards(seg,count,ff,opts):
    poster=Image.open(ROOT/"documents"/"Atlas-rythmique-24x36-300ppp.png").convert("RGB")
    poster.thumbnail((3000,2000),Image.Resampling.LANCZOS)
    pw,ph=poster.size
    base=still("ouverture").copy()
    proc=subprocess.Popen(ff+["-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","pipe:0"]+opts+[str(seg)],stdin=subprocess.PIPE)
    try:
        for frame in range(count):
            z=max(0,min(1,(frame/FPS-.6)/5.5))
            z=z*z*(3-2*z)
            box=(pw*.109*z,ph*.045*z,pw*(1-.644*z),ph*(1-.705*z))
            crop=poster.crop(tuple(round(v) for v in box)).resize((542,361),Image.Resampling.LANCZOS)
            base.paste(crop,(592,245))
            proc.stdin.write(base.tobytes())
    finally:
        proc.stdin.close()
        poster.close()
    if proc.wait():raise RuntimeError(seg)

def make_film():
    script=dict(json.loads((DEST/"narration.json").read_text(encoding="utf-8-sig")))
    WORK.mkdir(parents=True,exist_ok=True)
    archive=DEST/"sources"/"prises-narration.zip"
    with ZipFile(archive) as takes:
        for key in script:
            (WORK/(key+".wav")).write_bytes(takes.read(key+".wav"))

    cues=[];chapters=[];samples=[];segments=[];total=0
    opts=["-an","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-bf","0","-threads","4","-video_track_timescale","24000"]
    ff=["ffmpeg","-hide_banner","-v","error","-y"]
    for i,entry in enumerate(PROGRAMME):
        key=entry[0];seg=WORK/f"scene-{i:02}.mp4"
        if key in CHAPTERS:chapters.append((total,CHAPTERS[key]))
        if len(entry)==1:
            a=load_audio(WORK/(key+".wav"))
            # Remove extended synthetic lead-in/tail and leave edit handles.
            hits=np.flatnonzero(np.abs(a.astype(float))>220)
            a=a[max(0,hits[0]-2400):min(len(a),hits[-1]+3600)]
            rms=np.sqrt(np.mean(a.astype(float)**2))
            gain=min(3600/max(1,rms),28500/max(1,np.abs(a.astype(float)).max()))
            a=np.round(a*gain).astype("<i2")
            a=np.pad(a,(6000,9000))
            count=math.ceil(len(a)/(RATE/FPS))
            still_path=WORK/(key+".png");still(key).save(still_path)
            if key=="ouverture":
                pan_to_cards(seg,count,ff,opts)
            else:
                run(ff+["-loop","1","-framerate",str(FPS),"-i",str(still_path),"-frames:v",str(count)]+opts+[str(seg)])
            phrases=[s.strip() for s in re.split(r"(?<=[.!?])\s+",script[key]) if s.strip()]
            start=(total/FPS)+.25
            span=(len(a)-15000)/RATE
            length=sum(map(len,phrases))
            for phrase in phrases:
                end=start+span*len(phrase)/length;cues.append((start,end,phrase));start=end
        elif key=="ready":
            bpm=entry[1];count=FPS*120//bpm
            a=np.zeros(count*RATE//FPS,dtype="<i2")
            t=np.arange(850)/RATE
            tick=(10000*np.exp(-100*t)*np.sin(2*np.pi*1200*t)).astype("<i2")
            a[:len(tick)]=tick
            a[len(a)//2:len(a)//2+len(tick)]=tick
            proc=subprocess.Popen(ff+["-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","pipe:0"]+opts+[str(seg)],stdin=subprocess.PIPE)
            for beat in (1,2):
                img=frame_base("MOTIF 03   /   DÉPART","Prépare tes pieds",f"Deux temps de départ  ·  {bpm} BPM")
                d=ImageDraw.Draw(img)
                label(d,640,421,str(beat),160,"serif",GREEN,"mm")
                proc.stdin.write(img.tobytes()*(count//2))
            proc.stdin.close()
            if proc.wait():raise RuntimeError(seg)
        else:
            bpm=entry[1];step_frames=FPS*30//bpm;count=16*step_frames
            src=SOURCE02 if key=="grid" else SOURCE03
            if bpm==60:src=src/"60-bpm"
            a=np.tile(load_audio(src/("konnakol.wav" if key=="voice" else "rythme.wav")),4)
            assert len(a)==count*RATE//FPS
            proc=subprocess.Popen(ff+["-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","pipe:0"]+opts+[str(seg)],stdin=subprocess.PIPE)
            try:
                for frame in range(count):
                    step=(frame//step_frames)%4;cycle=1+frame//(step_frames*4)
                    pic=playframe(key,bpm,step,frame%step_frames,cycle,key=="challenge" and cycle>2)
                    proc.stdin.write(pic.tobytes())
            finally:proc.stdin.close()
            if proc.wait():raise RuntimeError(seg)
            playframe.cache_clear()
        samples.append(np.pad(a,(0,count*RATE//FPS-len(a))))
        segments.append(seg);total+=count
        print(key,round(total/FPS,2),flush=True)
    audio=WORK/"master.wav"
    with wave.open(str(audio),"wb") as w:
        w.setparams((1,2,RATE,0,"NONE","none"));w.writeframes(np.concatenate(samples).astype("<i2").tobytes())
    srt=DEST/"Pilote-02-03.fr_CA.srt"
    srt.write_text("\n".join(f"{i}\n{stamp(a)} --> {stamp(b)}\n{txt}\n" for i,(a,b,txt) in enumerate(cues,1)),encoding="utf8")
    (DEST/"Pilote-02-03.fr_CA.vtt").write_text("WEBVTT\n\n"+"\n".join(f"{stamp(a).replace(',', '.')} --> {stamp(b).replace(',', '.')}\n{txt}\n" for a,b,txt in cues),encoding="utf8")
    cover=still("ouverture").copy()
    cover.save(DEST/"apercu.jpg",quality=90)
    chapter_file=WORK/"chapitres.txt"
    meta=[";FFMETADATA1","title=Une grille, deux façons de la jouer · Motifs 02 et 03"]
    for j,(start,name) in enumerate(chapters):
        end=chapters[j+1][0] if j+1<len(chapters) else total
        meta+=["[CHAPTER]","TIMEBASE=1/24",f"START={start}",f"END={end}","title="+name]
    chapter_file.write_text("\n".join(meta)+"\n",encoding="utf8")
    (DEST/"reperes.tsv").write_text("Chapitre\tDébut (image à 24 i/s)\tFin exclusive (image)\n"+"".join(f"{name}\t{start}\t{chapters[j+1][0] if j+1<len(chapters) else total}\n" for j,(start,name) in enumerate(chapters)),encoding="utf8")
    playlist=WORK/"montage.txt";playlist.write_text("".join("file '"+p.name+"'\n" for p in segments),encoding="utf8")
    run(ff+["-f","concat","-safe","0","-i",str(playlist),"-i",str(audio),"-f","ffmetadata","-i",str(chapter_file),"-i",str(srt),"-map","0:v","-map","1:a","-map","3:s","-map_metadata","2","-map_chapters","2","-c:v","copy","-c:a","aac","-ar","48000","-b:a","144k","-c:s","mov_text","-metadata:s:s:0","language=fra","-movflags","+faststart",str(DEST/"Pilote-02-03.mp4")])

if __name__=="__main__":
    make_film()
