"""Actualiser les variantes de pratique des motifs déjà gravés."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import struct
from PIL import ImageDraw, ImageFont
from generer import ROOT, RATE, TEMPOS, CELLS, catalogue, display_order, folder, spacing, tracks, scene
from gestes import positions, export_diagram, export_icons, hand, NAMES

def vlq(n):
    digits=[n&127]
    while n>127:
        n >>= 7
        digits.insert(0,128+n%128)
    return bytes(digits)

def drum_track(name,events,end):
    data=bytearray(b'\x00\xff\x03'+vlq(len(name))+name.encode('ascii'));prev=0
    for tick,note,velocity in sorted(events):
        data.extend(vlq(tick-prev)+bytes([0x99,note,velocity]));prev=tick
    data.extend(vlq(end-prev)+b'\xff\x2f\x00')
    return b'MTrk'+struct.pack('>I',len(data))+data

def practice_midi(path,grid,bpm,pod):
    div=480; beat=div//2; rhythm=[]; clicks=[]
    cycles=2 if len(grid)%2 else 1
    for j,bit in enumerate(grid*cycles):
        active=j%len(grid)
        if bit=='1':
            note={'D':36,'G':77,'Dp':76,'Dt':41}[pod['pas'][active]] if pod else 76
            velocity=(110 if active+1 in pod['accents'] else 79) if pod else 96
            rhythm.extend([(j*beat,note,velocity),(j*beat+50,note,0)])
        if j%2==0:clicks.extend([(j*beat,75,109),(j*beat+38,75,0)])
    end=len(grid)*cycles*beat
    meter=pod['mesure'].split('/') if pod else [len(grid),8]
    meta=b'\x00\xff\x51\x03'+(60000000//bpm).to_bytes(3,'big')+b'\x00\xff\x58\x04'+bytes([int(meter[0]),int(meter[1]).bit_length()-1,24,8])+b'\x00\xff\x2f\x00'
    path.write_bytes(b'MThd'+struct.pack('>IHHH',6,1,3,div)+b'MTrk'+struct.pack('>I',len(meta))+meta+drum_track('Percussion',rhythm,end)+drum_track('Metronome',clicks,end))

def videos(out,grid,title,words,bpm,pod,audio_dir=None,english=False):
    from generer import scratch,run
    gestures=positions(grid)
    with scratch() as work:
        for kind in ('rythme','konnakol'):
            for j,which in enumerate(gestures):
                word=words[j] if kind=='konnakol' else None
                if pod and not word:word={'D':'Pied droit','G':'Pied gauche','Dp':'Pointe droite','Dt':'Talon droit'}.get(pod['pas'][j],'Silence')
                if english and pod and kind=="rythme":
                    word={"D":"Right foot","G":"Left foot","Dp":"Right toe","Dt":"Right heel"}.get(pod["pas"][j],"Rest")
                im,_=scene(grid,title,j,word,english=english)
                icon=hand(which)
                im.paste(icon,(5,282),icon)
                ImageDraw.Draw(im).text((58,408),(("Palm","Little finger","Ring finger","Middle finger") if english else NAMES)[which],fill='#254e46',font=ImageFont.load_default(size=17),anchor='mm')
                im.save(work/f'pas-{j:02}.png')
            cycle=work/'cycle.mp4'
            run('ffmpeg','-v','error','-y','-framerate',str(bpm//30),'-i',str(work/'pas-%02d.png'),'-frames:v',str(len(grid)*720//bpm),'-vf','fps=24','-c:v','libx264','-threads','2','-preset','veryfast','-pix_fmt','yuv420p',str(cycle))
            for base in (('rythme','rythme-clic') if kind=='rythme' else ('konnakol',)):
                run('ffmpeg','-v','error','-y','-stream_loop','3','-i',str(cycle),'-stream_loop','3','-i',str((audio_dir or out)/(base+'.wav')),'-map','0:v','-map','1:a','-t',str(len(grid)*120/bpm),'-c:v','copy','-c:a','aac','-b:a','80k','-movflags','+faststart',str(out/(base+'-4x.mp4')))

def build(item):
    num,legacy,(grid,rows)=item
    pod=rows[0].get('podo');words=' '.join(CELLS[n] for n in spacing(grid)).split()
    export_diagram(folder(legacy,grid),grid)
    for bpm in TEMPOS:
        out=folder(legacy,grid)
        if bpm==60:out=out/'60-bpm'
        tracks(out,grid,words,bpm,pod)
        practice_midi(out/'rythme-clic.mid',grid,bpm,pod)
        videos(out,grid,f"{num:02}   {rows[0]['Nom']}",words,bpm,pod)
    print(num,flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--fiche',type=int)
    parser.add_argument('--jobs',type=int,default=3)
    args=parser.parse_args()
    export_icons(ROOT)
    items=display_order(catalogue())
    if args.fiche:items=[item for item in items if item[0]==args.fiche]
    with ThreadPoolExecutor(args.jobs) as pool:list(pool.map(build,items))
