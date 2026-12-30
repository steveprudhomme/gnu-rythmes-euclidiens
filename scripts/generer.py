"""Render the atlas from its named catalogue. Run from any directory."""
from gestes import lily_legend, export_diagram, export_icons
import argparse
import csv
import json
import math
from contextlib import contextmanager
import subprocess
import shutil
import uuid
import wave
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path
from xml.sax.saxutils import escape

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "documents"
RATE = 24000
TEMPOS = (120, 60)
CELLS = {1: "TA", 2: "TA ka", 3: "TA ki ta", 4: "TA ka di mi"}
DUR = {1: "8", 2: "4", 3: "4.", 4: "2"}
INK, PAPER, TEAL, ACTIVE = "#152e3c", "#fbf8ef", "#087568", "#b54222"

@contextmanager
def scratch():
    path = ROOT / "build" / uuid.uuid4().hex
    path.mkdir(parents=True)
    try:
        yield path
    finally:
        shutil.rmtree(path)

def catalogue():
    with (ROOT/"sources"/"repertoire-euclidien.csv").open(encoding="utf-8-sig", newline="") as source:
        rows = list(csv.DictReader(source, delimiter=";"))
    groups = defaultdict(list)
    for row in rows:
        groups[row["Grille (1 = frappe)"]].append(row)
    result = list(groups.items())
    specs = json.loads((ROOT/"sources"/"podorythmie.json").read_text(encoding="utf-8-sig"))
    for spec in specs:
        grid = "".join("1" if foot in ("D","G","Dp","Dt") else "0" for foot in spec["pas"])
        positions = [str(i) for i, bit in enumerate(grid,1) if bit=="1"]
        workshop = spec["source"]=="bon"
        row = {"Nom":spec["nom"], "Autres noms ou graphies":"Podorythmie québécoise, "+spec["autres"],
               "Tradition ou région documentée":"Québec", "Pas":len(grid), "Frappes":len(positions),
               "Pas à activer (base 1)":", ".join(positions), "podo":spec,
               "Source":("https://www.ondapart.com/wp-content/uploads/2023/01/Bon_Debarras-JVCV-Cahier_pedagogique-VF-2.pdf" if workshop else "https://www.patrimoine-culturel.gouv.qc.ca/rpcq/detail.do?id=83&methode=consulter&type=imma"),
               "Référence bibliographique":"Bon Débarras, p. 7" if workshop else "Répertoire du patrimoine culturel du Québec"}
        result.append((grid,[row]))
    return result

def spacing(grid):
    hits = [i for i, value in enumerate(grid) if value == "1"]
    return [b-a for a,b in zip(hits,hits[1:]+[len(grid)])]

def folder(number, grid):
    return ROOT / "rythmes" / f"{number:02}-E{grid.count('1')}-{len(grid)}"

def run(*args, cwd=None):
    result = subprocess.run(args, cwd=cwd, capture_output=True)
    if result.returncode:
        raise RuntimeError(result.stderr.decode("utf8", "replace"))

def score(out, grid, title, bpm, podo=None):
    groups = spacing(grid)
    notes = " ".join("c'" + DUR[n] for n in groups)
    drums = " ".join("wbh" + DUR[n] for n in groups)
    meter = f"{len(grid)}/8"
    if podo:
        meter = podo["mesure"]
        strokes = [(i,foot) for i,foot in enumerate(podo["pas"],1) if grid[i-1]=="1"]
        notes, drums = [], []
        for (i,foot),duration in zip(strokes,groups,strict=True):
            accent = "->" if i in podo["accents"] else ""
            notes.append(f'''c'{DUR[duration]}{accent}^"{foot}"''')
            timbre = {"D":"bd","G":"wbl","Dp":"wbh","Dt":"tomfl"}[foot]
            drums.append(timbre+DUR[duration]+accent)
        notes, drums = " ".join(notes), " ".join(drums)
    music = f'''\\version "2.26.0"
\\header {{ title = "{title}" {lily_legend(grid)} tagline = ##f }}
\\paper {{ indent = 0 ragged-right = ##f line-width = 180\\mm }}
\\score {{
  \\new RhythmicStaff {{ \\omit Staff.Clef \\time {meter} \\autoBeamOff {notes} \\bar "|." }}
  \\layout {{ }}
}}
\\score {{
  \\new DrumStaff \\drummode {{ \\time {meter} {drums} }}
  \\midi {{ \\tempo 4 = {bpm} }}
}}
'''
    (out/"partition.ly").write_text(music, encoding="utf8")
    with scratch() as work:
        run("lilypond","--png","-dcrop","-dresolution=150","-o","partition",
            str(out/"partition.ly"),cwd=work)
        (out/"partition.png").write_bytes((Path(work)/"partition.cropped.png").read_bytes())
        (out/"rythme.mid").write_bytes(next(Path(work).glob("partition.mid*")).read_bytes())

@lru_cache(None)
def voice(word, bpm):
    path = ROOT/"sources"/"voix"/(("ta-accent" if word=="TA" else word)+".wav")
    with wave.open(str(path)) as wav:
        duration = wav.getnframes()/wav.getframerate()
    step = 30/bpm
    target = min(duration, step*(0.92 if word=="TA" else 0.80))
    if word == "ki":
        target = min(target, 0.095)  # A short vowel after the unaltered consonant.
    elif word == "mi":
        target = min(target, 0.145)  # Leave the nasal onset in place and sustain the i.
    # Time compression preserves the natural pitch of the Tamil voice.
    tempo = duration/target
    command = ["ffmpeg","-loglevel","error","-i",str(path),"-af",f"atempo={tempo}",
               "-ar",str(RATE),"-f","s16le","pipe:1"]
    if word != "TA":
        # Keep each consonant at its original speed. Shorten the sustained
        # vowel at the fast tempo and soften its ending below.
        # The bundled mi has a 140 ms nasal lead-in. Retain its final
        # 25 ms so the vowel is heard promptly without losing the initial m.
        seek = ["-ss","0.115"] if word == "mi" else []
        command = ["ffmpeg","-loglevel","error","-i",str(path),*seek,"-t",str(target),
                   "-ar",str(RATE),"-f","s16le","pipe:1"]
    samples = np.frombuffer(subprocess.check_output(command),dtype="<i2").astype(float)
    samples = samples[:round(step*RATE)-64]
    fade = min(len(samples)//2,round(RATE*0.022) if word!="TA" else 120)
    if word == "mi":
        attack = round(RATE*0.003)
        samples[:attack] *= np.linspace(0,1,attack)
        fade = round(RATE*0.012)
    samples[-fade:] *= np.linspace(1,0,fade)
    return samples * (16400/max(abs(samples)))

def add_quarter_clicks(cycle, step, odd_length):
    # Two odd-length cycles bring the quarter-note pulse back to its phase.
    mix = np.tile(cycle, 2) if odd_length else cycle.copy()
    t = np.arange(round(RATE*0.035))/RATE
    envelope = np.minimum(1, t/0.0015)*np.exp(-155*t)
    tick = 12500*envelope*(np.sin(2*np.pi*1680*t)+0.35*np.sin(2*np.pi*2750*t))/1.35
    tick[-48:] *= np.linspace(1,0,48)
    for start in range(0, len(mix), 2*step):
        mix[start:start+len(tick)] += tick
    return mix

def tracks(out, grid, words, bpm, podo=None):
    step = RATE*30//bpm
    t = np.arange(step)/RATE
    click = 23500*np.exp(-35*t)*(np.sin(2*np.pi*770*t)+0.28*np.sin(2*np.pi*1920*t))/1.28
    for name in ("rythme","konnakol"):
        data = np.zeros(len(grid)*step)
        for i,(bit,word) in enumerate(zip(grid,words,strict=True)):
            if name=="konnakol":
                sound = voice(word,bpm)*(1 if bit=="1" else 0.80)
            elif bit=="1":
                sound = click
                if podo:
                    pitch = {"D":105,"G":180,"Dp":490,"Dt":125}[podo["pas"][i]]
                    level = 21500 if i+1 in podo["accents"] else 15000
                    sound = level*np.exp(-45*t)*(np.sin(2*np.pi*pitch*t)+.4*np.sin(2*np.pi*3.7*pitch*t))/1.4
            else:
                continue
            data[i*step:i*step+len(sound)] = sound
        if name == "rythme":
            pulse = add_quarter_clicks(data,step,len(grid)%2)
            with wave.open(str(out/"rythme-clic.wav"),"wb") as wav:
                wav.setparams((1,2,RATE,0,"NONE","none"))
                wav.writeframes(np.clip(pulse,-32767,32767).astype("<i2").tobytes())
        if name == "konnakol":
            data = add_quarter_clicks(data,step,len(grid)%2)
        with wave.open(str(out/(name+".wav")),"wb") as wav:
            wav.setparams((1,2,RATE,0,"NONE","none"))
            wav.writeframes(np.clip(data,-32767,32767).astype("<i2").tobytes())

def scene(grid,title,step=None,word=None,english=False):
    im = Image.new("RGB",(640,480),PAPER)
    draw = ImageDraw.Draw(im)
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="480" viewBox="0 0 640 480"><title>{escape(title)}</title><desc>{grid} ; 1 = {"stroke" if english else "frappe"}.</desc><rect width="640" height="480" fill="{PAPER}"/>']
    def label(x,y,s,size,color=INK):
        font = ImageFont.load_default(size=size)
        draw.text((x,y),s,fill=color,font=font,anchor="mm")
        svg.append(f'<text x="{x}" y="{y}" text-anchor="middle" dominant-baseline="central" font-family="sans-serif" font-size="{size}" fill="{color}">{escape(s)}</text>')
    def circle(x,y,r,fill,stroke,width):
        draw.ellipse((x-r,y-r,x+r,y+r),fill=fill,outline=stroke,width=width)
        svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill or "none"}" stroke="{stroke}" stroke-width="{width}"/>')
    label(320,28,title,25)
    circle(320,240,145,None,INK,2)
    points=[]
    for i in range(len(grid)):
        a=2*math.pi*i/len(grid)
        points.append((round(320+145*math.sin(a)),round(240-145*math.cos(a))))
    hits=[p for p,b in zip(points,grid) if b=="1"]
    draw.line(hits+[hits[0]], fill=TEAL,width=2)
    coords=" ".join(f"{x},{y}" for x,y in hits)
    svg.append(f'<polygon points="{coords}" fill="none" stroke="{TEAL}" stroke-width="2"/>')
    for i,((x,y),b) in enumerate(zip(points,grid)):
        if i==step:
            circle(x,y,13,None,ACTIVE,3)
        circle(x,y,7,TEAL if b=="1" else PAPER,INK,2)
        label(round(320+(x-320)*1.20),round(240+(y-240)*1.20),str(i+1),15)
    if step is None:
        label(320,235,f"{grid.count('1')} / {len(grid)}",32)
    else:
        label(320,221,word or (("Strike" if english else "Frappe") if grid[step]=="1" else ("Rest" if english else "Silence")),38,ACTIVE)
        label(320,262,f"{'Step' if english else 'Pas'} {step+1} / {len(grid)}",18)
    label(320,448,"Filled dot = stroke     /     Open dot = rest" if english else "Point plein = frappe     /     Point vide = silence",18)
    return im,"".join(svg)+"</svg>\n"

def video(out,grid,title,words,name,work,bpm,podo=None):
    for i in range(len(grid)):
        label = words[i] if name=="konnakol" else None
        if podo and name=="rythme":
            label = {"D":"Pied droit","G":"Pied gauche","Dp":"Pointe droite","Dt":"Talon droit"}.get(podo["pas"][i],"Silence")
        image,_ = scene(grid,title,i,label)
        image.save(work/f"pas-{i:02}.png")
    run("ffmpeg","-loglevel","error","-y","-framerate",str(bpm//30),"-i",str(work/"pas-%02d.png"),
        "-c:v","libx264","-threads","2","-preset","veryfast","-pix_fmt","yuv420p","-r","24",str(work/"cycle.mp4"))
    run("ffmpeg","-loglevel","error","-y","-stream_loop","3","-i",str(work/"cycle.mp4"),
        "-stream_loop","3","-i",str(out/(name+".wav")),"-map","0:v","-map","1:a",
        "-c:v","copy","-c:a","aac","-b:a","80k","-t",str(len(grid)*120//bpm),"-movflags","+faststart",str(out/(name+"-4x.mp4")))

def render(item):
    number,legacy,(grid,rows)=item
    out=folder(legacy,grid)
    out.mkdir(parents=True,exist_ok=True)
    title=f"{number:02}   E({grid.count('1')}, {len(grid)})"
    podo=rows[0].get("podo")
    if podo:
        title="{:02}   {}   {}".format(number,podo["nom"],podo["mesure"])
    export_diagram(out,grid)
    words=" ".join(CELLS[x] for x in spacing(grid)).split()
    image,svg=scene(grid,title)
    image.save(out/"graphique.png")
    (out/"graphique.svg").write_text(svg,encoding="utf8")
    for bpm in TEMPOS:
        dest = out if bpm==120 else out/"60-bpm"
        dest.mkdir(exist_ok=True)
        score(dest,grid,title,bpm,podo)
        tracks(dest,grid,words,bpm,podo)
        from pratique import practice_midi, videos
        practice_midi(dest/"rythme-clic.mid",grid,bpm,podo)
        videos(dest,grid,title,words,bpm,podo)
    print(out.name,flush=True)

def display_order(groups):
    """Sort by cycle length and onset count, preserving permanent motif IDs."""
    def key(item):
        _, (grid, _) = item
        return len(grid), grid.count("1")
    ordered = sorted(enumerate(groups, 1), key=key)
    return [(number,legacy,group) for number,(legacy,group) in enumerate(ordered,1)]

def index(groups):
    lines=["# Index des rythmes / Rhythm index","","| Motif | Ancien nº / Former no. | Nom / Name | Tradition | Grille / Grid |","|---|---|---|---|---|"]
    for i,legacy,(grid,rows) in display_order(groups):
        out=folder(legacy,grid)
        for row in rows:
            lines.append(f"| [{i:02}]({out.relative_to(ROOT).as_posix()}/) | {legacy:02} | {row['Nom']} | {row['Tradition ou région documentée']} | `{grid}` |")
    (ROOT/"INDEX.md").write_text("\n".join(lines)+"\n",encoding="utf8")

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--motif",type=int,action="append",help="Number in the workbook (repeatable)")
    parser.add_argument("--fiche",type=int,action="append",help="Current catalogue number (repeatable)")
    parser.add_argument("--jobs",type=int,default=3)
    args=parser.parse_args()
    groups=catalogue()
    current_numbers = set(args.fiche or [])
    former_numbers = set(args.motif or [])
    if not (current_numbers | former_numbers) <= set(range(1,len(groups)+1)):
        parser.error("Motif absent du catalogue")
    export_icons(ROOT)
    index(groups)
    selected = display_order(groups)
    if current_numbers or former_numbers:
        selected = [item for item in selected if item[0] in current_numbers or item[1] in former_numbers]
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        list(pool.map(render,selected))

