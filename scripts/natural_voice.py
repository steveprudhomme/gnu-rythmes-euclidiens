"""Render continuous English narration takes from the timed English captions."""
import argparse
import hashlib
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def seconds(stamp):
    h,m,s=stamp.split(':')
    return int(h)*3600+int(m)*60+float(s)
def groups(project):
    chunks=[]
    for block in (ROOT/'video'/project/'en_CA.vtt').read_text(encoding='utf-8-sig').strip().split('\n\n')[1:]:
        timing,line=block.split('\n',1)
        start,end=map(seconds,timing.split(' --> '))
        if line.startswith('['):continue
        if chunks and abs(start-chunks[-1][1])<0.002:
            chunks[-1][1]=end
            chunks[-1][2]+=' '+line
        else:chunks.append([start,end,line])
    return chunks
def filename(text):
    return hashlib.sha256(text.encode()).hexdigest()[:20]+'.wav'
def generate(args):
    import numpy as np
    import soundfile as sf
    import torch
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    torch.set_num_threads(4)
    model=ChatterboxMultilingualTTS.from_pretrained(device=args.device,t3_model='v3')
    directory=ROOT/'build/natural-en'
    directory.mkdir(exist_ok=True)
    for project in ('pilote','film'):
        for i,(start,end,text) in enumerate(groups(project)):
            out=directory/filename(text)
            if out.exists():continue
            torch.manual_seed(4070+i)
            audio=model.generate(text,language_id='en',exaggeration=.42,cfg_weight=.45,temperature=.72).detach().cpu().numpy().reshape(-1)
            if not np.isfinite(audio).all() or len(audio)<2400:raise RuntimeError(text)
            tmp=out.with_suffix('.tmp.wav')
            sf.write(tmp,audio,model.sr)
            tmp.replace(out)
            print(project,i+1,round(len(audio)/model.sr,2),round(end-start,2),flush=True)
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--device',default='cuda')
    generate(parser.parse_args())
