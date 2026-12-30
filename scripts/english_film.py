"""Render English editions against the exact edit points of the French masters."""
import argparse,json,re,shutil,subprocess,sys,wave
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from english_media import ROOT,EN,tr
sys.path[:0]=[str(ROOT/'video/film'),str(ROOT/'video/pilote')]
import assembler as film, guide, monter as pilot
from PIL import ImageDraw
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def timed(v):
    h,m,s=v.split(':');return 3600*int(h)+60*int(m)+float(s)
def cues(p):
    return [(tuple(map(timed,clock.split(' --> '))),txt) for clock,txt in
            (b.split('\n',1) for b in p.read_text(encoding='utf-8-sig').strip().split('\n\n')[1:])]
def prepare():
    lines=[]
    for kind,file in [('film','fr_CA.vtt'),('pilote','Pilote-02-03.fr_CA.vtt')]:
        p=ROOT/'video'/kind;blocks=[]
        for b in (p/file).read_text(encoding='utf-8-sig').strip().split('\n\n')[1:]:
            clock,fr=b.split('\n',1);en=tr(fr) if not fr.startswith('[') else fr.replace('et métronome','and metronome')
            blocks.append(clock+'\n'+en)
            if not fr.startswith('['):lines.append(en)
        (p/'en_CA.vtt').write_text('WEBVTT\n\n'+'\n\n'.join(blocks)+'\n',encoding='utf8')
        (p/'en_CA.srt').write_text('\n\n'.join(str(i)+'\n'+b.split('\n')[0].replace('.',',')+'\n'+b.split('\n',1)[1] for i,b in enumerate(blocks,1))+'\n',encoding='utf8')
    target=ROOT/'build/tts-en';target.mkdir(parents=True,exist_ok=True)
    (target/'lines.json').write_text(json.dumps(list(dict.fromkeys(lines)),ensure_ascii=False),encoding='utf8')
def caption(v):
    if not isinstance(v,str):return v
    fixed={'D':'R','G':'L','Frappe':'Strike','Silence':'Rest','frappe':'strike','silence':'rest','Noire':'Quarter note','Croche':'Eighth note','CROCHES DU CYCLE':'EIGHTH NOTES IN THE CYCLE','GRILLE CIRCULAIRE':'CIRCULAR GRID','GRILLE DU MOTIF':'PATTERN GRID','Pied droit':'Right foot','Pied gauche':'Left foot','Pointe droite':'Right toe','Talon droit':'Right heel','Pied droit entier':'Whole right foot','Écouter':'Listen','Imiter':'Imitate','Comparer':'Compare','Écoute':'Listen','Réponds':'Answer','Konnakol · une syllabe par croche, métronome à la noire':'Konnakol · one syllable per eighth note, quarter-note click','Percussion · écoute, puis frappe avec le cercle':'Percussion · listen, then strike along with the circle'}
    if v in fixed:return fixed[v]
    for a,b in [('REPÈRE HISTORIQUE','HISTORICAL NOTE'),('MODE D’EMPLOI','HOW TO READ THE ATLAS'),('ATLAS RYTHMIQUE','RHYTHM ATLAS'),('VISITE','GUIDED TOUR'),(' SUR 80',' OF 80'),('MOTIF','PATTERN'),('GRILLE','GRID'),('TOUR   ','CYCLE   '),('clic à la noire','quarter-note click'),('4 tours','4 cycles'),('frappes   ·   ','strokes   ·   '),('croches par cycle','eighth notes per cycle'),('à la noire','quarter-note beat'),('Konnakol et métronome','Konnakol and metronome')]:
        if a in v:v=v.replace(a,b)
    return tr(v)
def translated(fn,position):
    def wrapped(*args,**kw):
        vals=list(args);vals[position]=caption(vals[position]);return fn(*vals,**kw)
    return wrapped
def set_art():
    for mod in (pilot,film,guide):
        mod.label=translated(mod.label,3);mod.para=translated(mod.para,3)
    film.fit=translated(film.fit,3)
    guide.ROOT=EN
    # Poster images in the title shot come from the English print edition.
    frstill=pilot.still
    def still(key):
        if key=='ouverture':
            return guide.carte('bienvenue',{},None,None,None,None,None)
        return frstill(key)
    pilot.still=still
def wave24(p):
    data=subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-f','s16le','-ac','1','-ar','24000','-'])
    return np.frombuffer(data,dtype='<i2')
def count_frames(p):
    data=subprocess.check_output([PROBE,'-v','error','-select_streams','v:0','-show_entries','stream=nb_frames','-of','csv=p=0',str(p)])
    return int(data.strip())
def render(kind):
    src=ROOT/'build'/kind;dest=ROOT/'video'/kind;work=ROOT/'build'/('english-'+kind);work.mkdir(exist_ok=True)
    pilot_mode=kind=='pilote';fps=24 if pilot_mode else 4
    listing=(src/('montage.txt' if pilot_mode else 'liste.txt')).read_text(encoding='utf8')
    names=re.findall(r"file '([^']+)'",listing)
    tot=0;spoken=[]
    with wave.open(str(src/('master.wav' if pilot_mode else 'piste.wav'))) as w:
        assert w.getframerate()==24000;audio=np.frombuffer(w.readframes(w.getnframes()),'<i2').copy()
    atlas=read(ROOT/'build/film/catalogue.json')
    for m in atlas:
        m['history']['texte']=tr(m['history']['texte'])
        for r in m['rows']:
            for k in ('name','other'):r[k]=tr(r[k])
            r['geo']['text']=tr(r['geo']['text'])
    def draw(name):
        original=src/name;out=work/name;frames=count_frames(original);key=Path(name).stem
        if out.is_file() and out.stat().st_size>2000:return frames
        if pilot_mode:
            i=int(key.split('-')[1]);entry=pilot.PROGRAMME[i];part=entry[0]
            if len(entry)==1:images=[pilot.still(part)];rate=1
            elif part=='ready':images=[pilot.frame_base('PRACTICE','Ready?',str(entry[1])+' BPM')];rate=1
            else:
                bpm=entry[1];rate=bpm//30;images=[pilot.playframe(part,bpm,j%4,0,1+j//4,part=='challenge' and j>=8) for j in range(16)]
            proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r',str(rate),'-i','pipe:0','-vf',f'fps=24,tpad=stop_mode=clone:stop_duration={frames/24+1}','-frames:v',str(frames),'-c:v','libx264','-threads','2','-preset','veryfast','-crf','21','-bf','0','-pix_fmt','yuv420p','-video_track_timescale','24000',str(out)],stdin=subprocess.PIPE)
            for im in images:proc.stdin.write(im.tobytes())
            proc.stdin.close()
            if proc.wait():raise RuntimeError(out)
        elif key.startswith('guide-'):
            bits=key.split('-');phase=bits[1];m=atlas[2] if phase=='quebec' else atlas[1];bpm=int(bits[2]) if len(bits)>2 else 0
            images=[guide.carte(phase,m,j,film.cercle,film.sheet,film.slide,film.exercise) for j in (range(4) if bpm else [None])]
            if bpm:
                for im in images:pilot.label(ImageDraw.Draw(im),670 if phase=='quebec' else 53,661,f'{bpm} BPM · '+('Konnakol and metronome' if phase in ('voix','tempo') else 'Percussion'),18,'bold',pilot.GREEN)
            film.clip(out,images,bpm//30 if bpm else 4,None if bpm else frames)
        else:
            num,part=key.split('-');m=atlas[int(num)-1]
            if part in ('60','120'):film.clip(out,film.exercise(m,int(part)),int(part)//30)
            else:film.clip(out,[film.history_card(m) if part=='histoire' else film.slide(m)],4,frames)
        return frames
    with ThreadPoolExecutor(3) as pool:counts=dict(zip(dict.fromkeys(names),pool.map(draw,dict.fromkeys(names))))
    for name in names:
        end=tot+counts[name]
        if pilot_mode:isvoice=len(pilot.PROGRAMME[int(Path(name).stem.split('-')[1])])==1
        else:isvoice=not Path(name).stem.endswith(('-60','-120'))
        if isvoice:audio[tot*24000//fps:end*24000//fps]=0
        tot=end
    from natural_voice import groups, filename
    voices=ROOT/'build/natural-en'
    for a,b,line in groups(kind):
        voice=wave24(voices/filename(line)).astype(float)
        onset=np.flatnonzero(np.abs(voice)>90)
        if not len(onset):raise ValueError(line)
        voice=voice[max(0,onset[0]-360):onset[-1]+960]
        active=voice[np.abs(voice)>350]
        gain=min(4000/np.sqrt(np.mean(active**2)),28500/np.max(np.abs(voice)))
        voice=np.rint(voice*gain).astype('<i2')
        limit=round((b-a)*24000)
        if len(voice)>limit:
            speed=len(voice)/limit*1.014
            raw=subprocess.run(['ffmpeg','-v','error','-f','s16le','-ar','24000','-ac','1','-i','pipe:0','-af',f'atempo={speed}','-f','s16le','pipe:1'],input=voice.tobytes(),stdout=subprocess.PIPE,check=True).stdout
            voice=np.frombuffer(raw,'<i2')[:limit]
        start=round(a*24000);audio[start:start+len(voice)]=voice
    with wave.open(str(work/'english.wav'),'wb') as w:w.setparams((1,2,24000,0,'NONE','none'));w.writeframes(audio.tobytes())
    (work/'list.txt').write_text(listing,encoding='utf8')
    meta=(src/('chapitres.txt' if pilot_mode else 'meta.txt')).read_text(encoding='utf8')
    meta=re.sub(r'^title=(.*)$',lambda m:'title='+caption(m[1]),meta,flags=re.M)
    (work/'meta.txt').write_text(meta,encoding='utf8')
    output=dest/('Pilot-02-03.en.mp4' if pilot_mode else 'Rhythm-Atlas-80.en.mp4')
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(work/'list.txt'),'-i',str(work/'english.wav'),'-f','ffmetadata','-i',str(work/'meta.txt'),'-i',str(dest/'en_CA.vtt'),'-i',str(dest/('Pilote-02-03.fr_CA.vtt' if pilot_mode else 'fr_CA.vtt')),'-map','0:v','-map','1:a','-map','3:s','-map','4:s','-map_chapters','2','-map_metadata','2','-c:v','copy','-c:a','aac','-b:a','96k','-c:s','mov_text','-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng','-metadata:s:s:1','language=fra','-movflags','+faststart',str(output)],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-ss','1','-i',str(output),'-frames:v','1','-update','1',str(dest/'preview.en.jpg')],check=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','film','pilote']);p.add_argument('--ffprobe',default='ffprobe');args=p.parse_args();PROBE=args.ffprobe
    if args.action=='prepare':prepare()
    else:set_art();render(args.action)
