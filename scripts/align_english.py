"""Align English sentence captions to the final spoken track; retain all chapter boundaries."""
import argparse
from difflib import SequenceMatcher
from pathlib import Path
import re
import subprocess
import unicodedata
import wave
import numpy as np
from natural_voice import ROOT, seconds

def norm(word):
    return ''.join(c for c in unicodedata.normalize('NFKD',word.lower()) if c.isalnum())
def stamp(value):
    ms=round(value*1000)
    h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);s,ms=divmod(ms,1000)
    return f'{h:02}:{m:02}:{s:02}.{ms:03}'
def align(kind,model):
    folder=ROOT/'video'/kind
    french='fr_CA.vtt' if kind=='film' else 'Pilote-02-03.fr_CA.vtt'
    def blocks(f):return (folder/f).read_text(encoding='utf-8-sig').strip().split('\n\n')[1:]
    rows=[]
    for original,en in zip(blocks(french),blocks('en_CA.vtt'),strict=True):
        a,b=map(seconds,original.splitlines()[0].split(' --> '))
        rows.append([a,b,en.split('\n',1)[1]])
    with wave.open(str(ROOT/'build'/('english-'+kind)/'english.wav')) as audio:
        rate=audio.getframerate()
        i=0
        while i<len(rows):
            j=i+1
            while j<len(rows) and rows[j][0]==rows[j-1][1] and not any(r[2].startswith('[') for r in rows[j-1:j+1]):j+=1
            a,b=rows[i][0],rows[j-1][1]
            if rows[i][2].startswith('['):i=j;continue
            audio.setpos(round(a*rate))
            samples=np.frombuffer(audio.readframes(round(b*rate)-round(a*rate)),dtype='<i2')
            active=np.flatnonzero(np.abs(samples.astype(float))>160)
            if not len(active):raise ValueError(rows[i])
            end=min(b,a+(active[-1]+1)/rate+.14)
            if j>i+1:
                # Whisper accepts a 16 kHz mono waveform.
                raw=subprocess.run(['ffmpeg','-v','error','-f','s16le','-ar',str(rate),'-ac','1','-i','pipe:0','-f','f32le','-ar','16000','pipe:1'],input=samples.tobytes(),stdout=subprocess.PIPE,check=True).stdout
                segments,_=model.transcribe(np.frombuffer(raw,'<f4'),language='en',word_timestamps=True,beam_size=2,condition_on_previous_text=False)
                spoken=[w for seg in segments for w in seg.words if norm(w.word)]
                text=[norm(t) for row in rows[i:j] for t in row[2].split() if norm(t)]
                matcher=SequenceMatcher(None,text,[norm(w.word) for w in spoken],autojunk=False)
                anchors={x+k:a+spoken[y+k].start for x,y,n in matcher.get_matching_blocks() for k in range(n)}
                if len(anchors)<len(text)*.60:raise ValueError(('Alignment mismatch',rows[i][2],spoken))
                anchors[0]=a;anchors[len(text)]=end
                keys=sorted(anchors);pos=0
                for n in range(i+1,j):
                    pos+=sum(bool(norm(t)) for t in rows[n-1][2].split())
                    t=float(np.interp(pos,keys,[anchors[k] for k in keys]))
                    t=max(rows[n-1][0]+.08,min(end-(j-n)*.08,t))
                    rows[n-1][1]=rows[n][0]=t
            rows[j-1][1]=end;i=j
    captions=[f'{stamp(a)} --> {stamp(b)}\n{line}' for a,b,line in rows]
    assert all(a<b for a,b,_ in rows)
    vtt='WEBVTT\n\n'+'\n\n'.join(captions)+'\n'
    srt='\n\n'.join(f'{i}\n'+c.split('\n',1)[0].replace('.',',')+'\n'+c.split('\n',1)[1] for i,c in enumerate(captions,1))+'\n'
    mp4=folder/('Rhythm-Atlas-80.en.mp4' if kind=='film' else 'Pilot-02-03.en.mp4')
    work=ROOT/'build'/('english-'+kind)
    cap=work/'aligned.vtt';cap.write_text(vtt,encoding='utf8')
    output=work/'aligned.mp4'
    subprocess.run(['ffmpeg','-y','-v','error','-i',str(mp4),'-i',str(cap),'-map','0:v:0','-map','0:a:0','-map','1:0','-map','0:s:1','-map_chapters','0','-map_metadata','0','-c','copy','-c:s:0','mov_text','-metadata:s:s:0','language=eng','-movflags','+faststart',str(output)],check=True)
    output.replace(mp4)
    (folder/'en_CA.vtt').write_text(vtt,encoding='utf8')
    (folder/'en_CA.srt').write_text(srt,encoding='utf8')
if __name__=='__main__':
    from faster_whisper import WhisperModel
    p=argparse.ArgumentParser();p.add_argument('kind',choices=['pilote','film']);p.add_argument('--model',default='large-v3');args=p.parse_args()
    align(args.kind,WhisperModel(args.model,device='cpu',compute_type='int8',cpu_threads=4))
