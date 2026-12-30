"""Render English workbooks and posters with the existing print layout."""
import json
from english_media import ROOT,EN,tr
import imprimes as fr
from reportlab.lib.utils import ImageReader
import pymupdf

def wording(s):
    special={
        'Pas   ':'Steps   ','Pieds   ':'Feet   ','Pas à activer   ':'Strike on steps   ',
        'Espacements   ':'Spacing   ','      Appuis   ':'      Accents   ',
        ' · podorythmie':' · foot percussion',' motifs   ·   ':' patterns   ·   ',
        ' entrées   ·   cycles de 3 à 34 pas':' entries   ·   cycles of 3 to 34 steps',
        'ATLAS RYTHMIQUE   /   AFFICHE':'RHYTHM ATLAS   /   POSTER',
        'ATLAS RYTHMIQUE   /   CAHIER DE LECTURE':'RHYTHM ATLAS   /   WORKBOOK',
        '1 pas   TA':'1 step   TA',' pas   TA':' steps   TA','Pas ternaire':'Compound step','Valse':'Waltz'}
    if s in special:return special[s]
    if tr(s)!=s:return tr(s)
    for key,val in special.items():s=s.replace(key,val)
    return s
def main():
    groups=fr.readings()
    for _,_,(_,rows) in groups:
        for r in rows:
            for k in ('Nom','Autres noms ou graphies','Interprétation','Tradition ou région documentée'):
                if k in r:r[k]=tr(r[k])
            r['geo']['text']=tr(r['geo']['text'])
            if r.get('podo'):r['podo']['notice']=tr(r['podo']['notice'])
            r['ref'][4]=tr(r['ref'][4])
    hist,refs=fr.history_data()
    for story in hist.values():story['texte']=tr(story['texte'])
    fr.fonts();objects={n:fr.score(n,legacy,grid) for n,legacy,(grid,_) in groups}
    fr.BUILD=EN/'documents';fr.BUILD.mkdir(parents=True,exist_ok=True)
    fr.SITE+='index.en.html';fr.NAMES=tuple(map(tr,fr.NAMES));fr.FOOT_KEY=tr(fr.FOOT_KEY)
    text,para=fr.text,fr.paragraph
    fr.text=lambda c,x,y,s,*args:text(c,x,y,wording(s),*args)
    fr.paragraph=lambda c,x,y,s,*args:para(c,x,y,wording(s),*args)
    for poster in (False,True):
        for chant in (False,True):
            p=fr.generate(groups,objects,poster,chant)
            with pymupdf.open(p) as pdf:
                assert len(pdf)==(1 if poster else 80)
                for i,page in enumerate(pdf):
                    if not poster:
                        assert 'Historical note' in page.get_text()
                        assert refs[hist[f'{i+1:02}']['source']]['url'] in [l.get('uri') for l in page.get_links()]
                if poster and chant:pdf[0].get_pixmap(dpi=300).save(fr.BUILD/'Atlas-rythmique-24x36-300ppp.png')
if __name__=='__main__':main()
