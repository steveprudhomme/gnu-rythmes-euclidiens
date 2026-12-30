"""Build the English visual media from the same rhythm and vocal tracks."""
import json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from generer import ROOT, TEMPOS, CELLS, catalogue, display_order, folder, spacing, scene, scratch, run
from pratique import videos

EN=ROOT/'en'
terms=json.loads((ROOT/'sources/english.json').read_text(encoding='utf8'))
def tr(s):
    return terms.get(s,s)
def lily(s):
    return s.replace('Main :','Hand:').replace('Exercice adapté : P paume, A auriculaire, R annulaire, M majeur','Adapted exercise: P palm, A little finger, R ring finger, M middle finger')
def pattern(item):
    n,legacy,(grid,rows)=item
    src=folder(legacy,grid);dest=EN/src.relative_to(ROOT)
    dest.mkdir(exist_ok=True,parents=True)
    title=f"{n:02}   {tr(rows[0]['Nom'])}"
    pod=rows[0].get("podo")
    pic,svg=scene(grid,title,english=True)
    pic.save(dest/'graphique.png');(dest/'graphique.svg').write_text(svg,encoding='utf8')
    svg=(src/'gestes.svg').read_text(encoding='utf8')
    for k in ('Compter les croches avec la main droite','Paume face à soi, pouce à gauche. Le point désigne la zone active.','Main droite · exercice adapté, une position par croche','Repartir à la paume sur chaque TA. La barre oblique sépare deux groupes.','Paume','Auriculaire','Annulaire','Majeur'):
        svg=svg.replace(k,tr(k))
    (dest/'gestes.svg').write_text(svg,encoding='utf8')
    words=' '.join(CELLS[x] for x in spacing(grid)).split()
    for bpm in TEMPOS:
        out=dest if bpm==120 else dest/'60-bpm';orig=src if bpm==120 else src/'60-bpm'
        out.mkdir(exist_ok=True)
        music=lily((orig/'partition.ly').read_text(encoding='utf8')).replace(rows[0]['Nom'],tr(rows[0]['Nom']))
        (out/'partition.ly').write_text(music,encoding='utf8')
        if bpm==120:
            with scratch() as work:
                run("lilypond","--png","-dcrop","-dresolution=150","-o","partition",str(out/'partition.ly'),cwd=work)
                (out/'partition.png').write_bytes((work/'partition.cropped.png').read_bytes())
        videos(out,grid,title,words,bpm,pod,orig,english=True)
    print(n,flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(4) as pool:list(pool.map(pattern,display_order(catalogue())))
