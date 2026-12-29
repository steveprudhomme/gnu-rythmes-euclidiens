"""Check each named grid against the score, PCM, MIDI and video timing."""
import argparse
import csv
from concurrent.futures import ThreadPoolExecutor
from io import BytesIO
import json
import re
import struct
import subprocess
import wave
import xml.etree.ElementTree as ET

import numpy as np
from PIL import Image
from generer import DOC, DUR, RATE, TEMPOS, CELLS, catalogue, display_order, folder, spacing

def variable(stream):
    value = 0
    while True:
        byte = stream.read(1)[0]
        value = (value << 7) | (byte & 127)
        if byte < 128:
            return value

def midi_hits(path,bpm):
    source = BytesIO(path.read_bytes())
    header,size,kind,ntracks,division = struct.unpack(">4sIHHH",source.read(14))
    assert (header,size,kind)==(b"MThd",6,1)
    starts=[]
    end=0
    tempos=[]
    for _ in range(ntracks):
        tag,size=struct.unpack(">4sI",source.read(8))
        assert tag==b"MTrk"
        track=BytesIO(source.read(size))
        tick=0
        status=None
        while track.tell()<size:
            tick+=variable(track)
            byte=track.read(1)[0]
            if byte==255:
                kind=track.read(1)[0]
                data=track.read(variable(track))
                if kind==81:
                    tempos.append(int.from_bytes(data,"big"))
                continue
            if byte>=128:
                status=byte
            else:
                track.seek(-1,1)
            data=track.read(1 if status>>4 in (12,13) else 2)
            if status>>4==9 and data[1]:
                assert status==0x99
                starts.append(tick)
        end=max(end,tick)
    assert tempos==[60_000_000//bpm]
    return starts,end,division

def check(i,grid,rows,probe,bpm):
    out=folder(i,grid)
    shared=out
    out=out if bpm==120 else out/"60-bpm"
    step=RATE*30//bpm
    durations=spacing(grid)
    expected=" ".join("c'"+DUR[x] for x in durations)
    music=(out/"partition.ly").read_text(encoding="utf8")
    if "podo" not in rows[0]:
        assert expected in music,out
    else:
        podo=rows[0]["podo"]
        assert "\\time "+podo["mesure"] in music,out
        assert re.findall(r'\^"(\w+)"',music)==[f for j,f in enumerate(podo["pas"]) if grid[j]=="1"],out
    positions=[j for j,b in enumerate(grid) if b=="1"]
    for row in rows:
        assert int(row["Pas"])==len(grid) and int(row["Frappes"])==len(positions)
        assert [int(v)-1 for v in row["Pas à activer (base 1)"].split(",")]==positions
    hits,end,division=midi_hits(out/"rythme.mid",bpm)
    assert hits==[x*division//2 for x in positions] and end==len(grid)*division//2,out
    for name in ("partition.png","graphique.png"):
        with Image.open(shared/name) as image:
            image.verify()
    assert grid in ET.parse(shared/"graphique.svg").getroot().findtext("{http://www.w3.org/2000/svg}desc")
    cycles = 2 if len(grid)%2 else 1
    taps,finish,ppq=midi_hits(out/"rythme-clic.mid",bpm)
    expected_ticks=[j*ppq//2 for j,b in enumerate(grid*cycles) if b=="1"]
    expected_ticks.extend(j*ppq//2 for j in range(0,len(grid)*cycles,2))
    assert sorted(taps)==sorted(expected_ticks) and finish==len(grid)*cycles*ppq//2,out
    for name in ("rythme","rythme-clic","konnakol"):
        cycles = 2 if name!="rythme" and len(grid)%2 else 1
        with wave.open(str(out/(name+".wav"))) as w:
            assert (w.getframerate(),w.getsampwidth(),w.getnchannels(),w.getnframes())==(RATE,2,1,step*len(grid)*cycles)
            samples=np.frombuffer(w.readframes(w.getnframes()),dtype="<i2").reshape(-1,step)
            sounding=samples.any(axis=1).tolist()
            assert sounding==([True]*len(samples) if name=="konnakol" else [b=="1" or (name=="rythme-clic" and j%2==0) for j,b in enumerate(grid*cycles)])
            if name=="konnakol":
                # Detect the tick in the delivered mix, including slots with a syllable.
                t = np.arange(round(.035*RATE))/RATE
                tick = np.exp(-155*t)*np.minimum(1,t/.0015)*(
                    np.sin(2*np.pi*1680*t)+.35*np.sin(2*np.pi*2750*t))
                levels = samples[:,:len(t)]@tick/(tick@tick)
                assert levels[::2].min()>7100 and abs(levels[1::2]).max()<1400,out
                words = " ".join(CELLS[n] for n in durations).split()*cycles
                for word,slot in zip(words,samples,strict=True):
                    if word=="mi":
                        assert slot[round(.115*RATE):round(.135*RATE)].any(),out
                        assert not slot[round(.15*RATE):].any(),out
                    if word=="ki":
                        assert not slot[round(0.1*RATE):].any(),out
                if cycles==2:
                    a,b=np.split(samples.astype(float),2)
                    difference=a-b
                    assert np.all(np.abs(difference[:,:round(.035*RATE)]).max(axis=1)>2000),out
                    assert not difference[:,round(.035*RATE):].any(),out
        result=subprocess.check_output([probe,"-v","error","-show_streams","-of","json",str(out/(name+"-4x.mp4"))])
        streams=json.loads(result)["streams"]
        assert [s["codec_name"] for s in streams]==["h264","aac"]
        assert all(abs(float(s["duration"])-len(grid)*120/bpm)<=0.025 for s in streams),out
        assert int(streams[0]["nb_frames"])==24*len(grid)*120//bpm
    assert f"tempo 4 = {bpm}" in (out/"partition.ly").read_text(encoding="utf8")

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--ffprobe",default="ffprobe")
    args=parser.parse_args()
    groups=catalogue()
    reference=next(DOC.glob("*.ly")).read_text(encoding="utf8")
    ordered=display_order(groups)
    books=reference.split(r"\book {")[1:]
    with (DOC/"Catalogue-rythmes-euclidiens.csv").open(encoding="utf-8-sig",newline="") as f:
        public_rows=list(csv.DictReader(f,delimiter=";"))
    assert [(r["Motif"],r["Ancien numéro"],r["Nom"],r["Grille (1 = frappe)"]) for r in public_rows]==[
        (f"{n:02}",f"{legacy:02}",row["Nom"],grid) for n,legacy,(grid,rows) in ordered for row in rows]
    for (number,legacy,(grid,rows)),book in zip(ordered,books,strict=True):
        directory=folder(legacy,grid)
        assert book.lstrip().startswith(f'\\bookOutputSuffix "{number:02}"')
        printed=(directory/"partition.ly").read_text(encoding="utf8").split(r"\score {")[1].strip()
        assert printed in book,directory
        title=ET.parse(directory/"graphique.svg").getroot().findtext("{http://www.w3.org/2000/svg}title")
        assert title.startswith(f"{number:02} "),directory
        for path in (directory,directory/"60-bpm"):
            assert f'title = "{title}"' in (path/"partition.ly").read_text(encoding="utf8"),path
    with ThreadPoolExecutor(max_workers=4) as pool:
        jobs=[pool.submit(check,i,g,rows,args.ffprobe,bpm) for i,(g,rows) in enumerate(groups,1) for bpm in TEMPOS]
        for job in jobs:
            job.result()
    print(f"{sum(len(rows) for _,rows in groups)} entries, {len(groups)} grids, both tempos OK")
