"""Lecture guidée du motif 02 avant le premier chapitre du catalogue."""
import json
import math
import re
from pathlib import Path
from zipfile import ZipFile
import numpy as np
from PIL import Image, ImageDraw
from monter import frame_base, font, label, para, load_audio, GREEN, GOLD, DARK, PALE, INK, LIGHT, MUTE

P=Path(__file__).resolve().parent
ROOT=P.parents[1]
WORK=ROOT/'build/film'
TITLES={
    'bienvenue':('Bienvenue dans l’atlas rythmique','Les 80 motifs en mouvement'),
    'atlas':('À quoi sert un atlas rythmique ?','Écouter un motif, le reproduire et le comparer à un autre.'),
    'fiches':('Ce qu’on trouve sur une fiche','Le motif 02 associe une grille à plusieurs appellations.'),
    'euclide':('Pourquoi « euclidien » ?','Répartir les frappes aussi régulièrement que le nombre de places le permet.'),
    'forme':('Trois frappes, quatre places','Une place vaut une croche. Les quatre croches ont la même durée.'),
    'cercle':('Comment lire le cercle','Le premier pas se trouve en haut. La lecture suit les aiguilles d’une montre.'),
    'cycle':('Où recommence le cycle ?','Après la quatrième croche, on revient directement à la première.'),
    'portee':('Du cercle à la portée','Une même succession de frappes, écrite de gauche à droite.'),
    'notes':('Une noire et deux croches','Suis les départs des notes sur les cases 1, 3 et 4.'),
    'voix':('À quoi sert le konnakol ?','La voix donne une syllabe à chacune des quatre croches.'),
    'tempo':('Entendre la pulsation','Le clic marque la noire pendant que la voix articule les croches.'),
    'quebec':('Du calypso au ti-galop de reel','La même grille se joue ici avec les pieds.'),
    'depart':('À toi de jouer','Le film va maintenant parcourir les 80 motifs dans l’ordre du catalogue.')
}
def carte(phase,m,step,cercle,sheet,slide,exercise):
    title,sub=TITLES[phase]
    im=frame_base('MODE D’EMPLOI   /   ATLAS RYTHMIQUE',title,sub)
    d=ImageDraw.Draw(im)
    if phase=='bienvenue':
        with Image.open(ROOT/'documents/Atlas-rythmique-24x36-300ppp.png') as poster:
            poster.thumbnail((1160,463),Image.Resampling.LANCZOS)
            im.paste(poster,((im.width-poster.width)//2,225))
        return im
    if phase=='atlas':
        with Image.open(ROOT/'documents/Atlas-rythmique-24x36-300ppp.png') as poster:
            poster.thumbnail((585,416),Image.Resampling.LANCZOS)
            im.paste(poster,(53,237))
        for i,(tag,txt) in enumerate([('Écouter','Repérer le moment où tombe chaque frappe.'),('Imiter','Rejouer le cycle avec les mains, les pieds ou la voix.'),('Comparer','Retrouver une grille dans plusieurs traditions.')]):
            y=245+i*124;label(d,687,y,tag,31,'serif',GREEN);para(d,687,y+49,txt,493,23,29)
        return im
    if phase=='fiches':
        card=slide(m);im.paste(card.crop((45,225,1236,637)),(45,225))
        label(d,55,661,'À gauche, la grille. À droite, les traditions et leurs sources.',22,'bold',GREEN)
        return im
    if phase=='quebec':
        example=list(exercise(m,60))[0 if step is None else step]
        im.paste(example.crop((0,213,1280,718)),(0,213))
        return im
    if phase=='depart':
        for i,(n,h,t) in enumerate([('1','Écoute','Quatre tours de percussion, à 60 BPM.'),('2','Réponds','Quatre tours de konnakol, à 120 BPM.'),('3','Reviens au motif','Choisis son numéro dans le sommaire du film.')]):
            y=250+i*115;d.ellipse((68,y,126,y+58),fill=GREEN)
            label(d,97,y+29,n,27,'bold',LIGHT,'mm');label(d,159,y,h,29,'serif');label(d,159,y+46,t,24,fill=MUTE)
        return im
    d.rounded_rectangle((52,226,426,631),20,fill=DARK)
    cercle(d,m['grid'],step)
    for i,(x,y) in enumerate([(239,254),(399,413),(239,566),(81,413)]):
        label(d,x,y,str(i+1),19,'bold',GOLD,'mm')
    x=497
    if phase=='euclide':
        for y,pattern,caption in [(261,'1011','En partant du haut'),(420,'1101','La même répartition, décalée d’une croche')]:
            label(d,x,y,caption,24,'bold',GREEN)
            for i,b in enumerate(pattern):
                xx=x+155*i
                d.rounded_rectangle((xx,y+54,xx+135,y+115),10,fill=DARK)
                d.ellipse((xx+56,y+72,xx+80,y+96),fill=GOLD if b=='1' else DARK,outline=GOLD,width=3)
        label(d,x,597,'Trois frappes · quatre croches',22,fill=MUTE)
        return im
    if phase in ('portee','notes'):
        score=sheet(m);im.paste(score,(x+(680-score.width)//2,238+(147-score.height)//2))
        label(d,x,407,'4/8 · Quatre croches dans la mesure' if phase=='portee' else 'Une noire couvre les cases 1 et 2',20,'bold',GREEN)
        for k,(a,b,txt) in enumerate([(0,2,'Noire'),(2,3,'Croche'),(3,4,'Croche')]):
            xx=x+a*168;rr=x+b*168-5
            d.rounded_rectangle((xx,451,rr,498),6,fill=GREEN if step is not None and a<=step<b else PALE)
            label(d,(xx+rr)//2,475,txt,22,'bold',LIGHT if step is not None and a<=step<b else INK,'mm')
    else:
        cues={
            'forme':('E(3, 4)','Trois frappes sur quatre positions. Le 3 compte les frappes, le 4 compte toutes les croches.'),
            'cercle':('Plein ou creux ?','Point plein : on frappe. Point creux : on laisse passer la croche.'),
            'cycle':('1   ·   2   ·   3   ·   4','Garde la deuxième place dans ta tête, même sans frappe.'),
            'voix':('TA ka   /   TA   /   TA','Le « ka » fait entendre la deuxième croche, entre deux frappes.'),
            'tempo':('Deux croches par clic','Le métronome tombe sur les cases 1 et 3 de cette grille.')
        }
        heading,detail=cues[phase]
        label(d,x,258,heading,43,'serif');para(d,x,348,detail,680,28,39)
    for k,word in enumerate(('TA','ka','TA','TA')):
        xx=x+168*k;chosen=k==step
        d.rounded_rectangle((xx,529,xx+161,591),8,fill=GREEN if chosen else PALE)
        label(d,xx+80,560,word if phase in ('voix','tempo') else str(k+1),25,'bold',LIGHT if chosen else INK,'mm')
    label(d,x,614,{'voix':'Une syllabe par case','tempo':'Clic  ·  —  ·  clic  ·  —'}.get(phase,'Frappe   ·   laisse passer   ·   frappe   ·   frappe'),20,fill=MUTE)
    return im

def add_guide(atlas,timeline,subs,out,clip,cercle,sheet,slide,exercise):
    lines=json.loads((P/'guide.json').read_text(encoding='utf-8-sig'))
    total=0
    examples={'cycle':[(60,'rythme',2)],'notes':[(60,'rythme',1)],'voix':[(60,'konnakol',2)],
              'tempo':[(60,'konnakol',2),(120,'konnakol',4)],'quebec':[(60,'rythme',2)]}
    with ZipFile(P/'guide-voix.zip') as archive:
        for key,line in lines:
            phase=key.removeprefix('guide-')
            m=atlas[2] if phase=='quebec' else atlas[1]
            wav=WORK/(key+'.wav')
            archive.extract(wav.name,WORK)
            a=load_audio(wav);frames=math.ceil(len(a)/6000)+2
            still=carte(phase,m,None,cercle,sheet,slide,exercise)
            if phase=='bienvenue':still.save(P/'apercu.jpg',quality=90)
            path=WORK/(key+'.mp4');clip(path,[still],4,frames);timeline.append(path)
            out.writeframes(np.pad(a,(0,frames*6000-len(a))).tobytes())
            sentences=re.split(r'(?<=[.!?])\s+',line)
            weights=[len(s.split()) for s in sentences];cursor=total/4
            for sentence,weight in zip(sentences,weights):
                end=cursor+len(a)/24000*weight/sum(weights)
                subs.append((cursor,end,sentence));cursor=end
            total+=frames
            for bpm,sound,tours in examples.get(phase,[]):
                frames=4*(120//bpm)
                pics=[carte(phase,m,j,cercle,sheet,slide,exercise) for j in range(4)]
                for pic in pics:
                    label(ImageDraw.Draw(pic),(670 if phase=='quebec' else 53),661,f'{bpm} BPM   ·   '+('Percussion' if sound=='rythme' else 'Konnakol et métronome'),18,'bold',GREEN)
                path=WORK/f'{key}-{bpm}.mp4';clip(path,pics,bpm//30)
                timeline.extend([path]*tours)
                phrase=load_audio(ROOT/m['tempo'][str(bpm)]['path']/(('rythme-clic' if sound=='rythme' else sound)+'.wav'))
                out.writeframes(np.tile(phrase[:frames*6000],tours).tobytes())
                subs.append((total/4,(total+frames*tours)/4,'['+('Percussion' if sound=='rythme' else 'Konnakol et métronome')+f', {bpm} BPM]'))
                total+=frames*tours
    return total

