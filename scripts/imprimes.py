"""Build the two posters and two workbooks from the live catalogue."""
from gestes import hand, sequence, NAMES
from xml.sax.saxutils import escape
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
import io
import json
import math
import os
import subprocess
from functools import lru_cache
from pathlib import Path

import pymupdf
from pdfrw import PdfReader
from pdfrw.buildxobj import pagexobj
from pdfrw.toreportlab import makerl
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

from generer import ROOT, DOC, CELLS, catalogue, display_order, folder, spacing

BUILD = ROOT / "build" / "print"
SITE = "https://steveprudhomme.github.io/gnu-rythmes-euclidiens/"
INK, TEAL, MUTE, LINE, PAPER, ORANGE = "#15323b","#006c66","#49616a","#aac1bc","#faf8f1","#ac4722"
FOOT_KEY = "D = pied droit entier   ·   Dp = pointe droite   ·   Dt = talon droit   ·   G = pied gauche   ·   – = silence"

def fonts():
    for directory, regular, bold in (
        (Path(os.environ.get("WINDIR","C:/Windows"))/"Fonts","segoeui.ttf","segoeuib.ttf"),
        (Path("/usr/share/fonts/truetype/dejavu"),"DejaVuSans.ttf","DejaVuSans-Bold.ttf")):
        if (directory/regular).exists():
            for name,file in (("Atlas",regular),("AtlasBold",bold)):
                pdfmetrics.registerFont(TTFont(name,str(directory/file)))
            return
    raise RuntimeError("Installer Segoe UI ou DejaVu Sans.")

def text(c,x,y,s,size=10,bold=False,color=INK):
    c.setFillColor(HexColor(color));c.setFont("AtlasBold" if bold else "Atlas",size)
    c.drawString(x,y,s)

def lines(s,width,size,bold=False):
    result=[]
    for word in s.split():
        candidate=(result[-1]+" "+word) if result else word
        if result and pdfmetrics.stringWidth(candidate,"AtlasBold" if bold else "Atlas",size)<=width:
            result[-1]=candidate
        else:
            result.append(word)
    return result

def paragraph(c,x,y,s,width,size,leading,bold=False,color=INK):
    for line in lines(s,width,size,bold):
        text(c,x,y,line,size,bold,color);y-=leading
    return y

def rule(c,x,y,w):
    c.setStrokeColor(HexColor(LINE));c.setLineWidth(.6);c.line(x,y,x+w,y)

def circle(c,g,x,y,r,numbered=False):
    pts=[(x+r*math.sin(i*2*math.pi/len(g)),y+r*math.cos(i*2*math.pi/len(g))) for i in range(len(g))]
    c.setStrokeColor(HexColor(LINE));c.setLineWidth(.8);c.circle(x,y,r)
    hits=[pt for pt,b in zip(pts,g) if b=="1"]
    c.setStrokeColor(HexColor(TEAL));p=c.beginPath();p.moveTo(*hits[0])
    for pt in hits[1:]:p.lineTo(*pt)
    p.close();c.drawPath(p)
    for i,((a,b),bit) in enumerate(zip(pts,g)):
        c.setFillColor(HexColor(ORANGE if i==0 else TEAL if bit=="1" else PAPER))
        c.setStrokeColor(HexColor(TEAL if bit=="1" else LINE))
        c.circle(a,b,2.4 if r<40 else 3.0,stroke=1,fill=1)
        if i==0 or (numbered and (len(g)<=16 or i%2==0)):
            c.setFillColor(HexColor(MUTE));c.setFont("Atlas",6 if r<40 else 7)
            c.drawCentredString(x+(a-x)*(1+8/r),y+(b-y)*(1+8/r)-2,str(i+1))

def score(number,legacy,grid):
    stem=BUILD/f"{number:02}"
    staff=(folder(legacy,grid)/"partition.ly").read_text(encoding="utf8").split("\\score {")[1]
    src='\\version "2.26.0"\n\\header { tagline = ##f }\n\\paper {indent=0 ragged-right=##t}\n\\score {'+staff
    ly=stem.with_suffix(".ly");pdf=stem.with_suffix(".cropped.pdf")
    if not pdf.exists() or not ly.exists() or ly.read_text(encoding="utf8")!=src:
        ly.write_text(src,encoding="utf8")
        subprocess.run(["lilypond","--pdf","-dcrop","-o",stem.name,ly.name],cwd=BUILD,check=True)
    return pagexobj(PdfReader(str(pdf)).pages[0])

def notation(c,obj,x,y,w,h):
    left,bottom,right,top=map(float,obj.BBox)
    scale=min(w/(right-left),h/(top-bottom),1.45)
    c.saveState();c.translate(x,y+(h-(top-bottom)*scale)/2)
    c.scale(scale,scale);c.translate(-left,-bottom);c.doForm(makerl(c,obj));c.restoreState()

@lru_cache(None)
def flag(code):
    with pymupdf.open(ROOT/"web"/"flags"/(code+".svg")) as doc:
        page=doc[0];ratio=page.rect.width/page.rect.height
        pix=page.get_pixmap(matrix=pymupdf.Matrix(90/page.rect.width,90/page.rect.width),alpha=True)
        return ImageReader(io.BytesIO(pix.tobytes("png"))),ratio

def flags(c,codes,x,y,h):
    for code,_ in codes:
        img,ratio=flag(code);w=h*ratio
        c.drawImage(img,x,y-1,w,h,mask="auto");x+=w+2
    return x+2

def readings():
    # Reuse the exact region labels, flags and APA references maintained by the site.
    program=(ROOT/"web"/"reperes.js").read_text(encoding="utf8")+"""
const atlas=JSON.parse(require('fs').readFileSync(0,'utf8'));
process.stdout.write(JSON.stringify(atlas.map(row=>({
  geo:geographicInfo(row), emblem:emblemSources[row.region],
  ref:references.find(([key])=>row.source.includes(key)),
  videos:videos.filter(v=>row.name===v.name)
}))));
"""
    groups=display_order(catalogue())
    rows=[r for _,_,(_,rr) in groups for r in rr]
    payload=[dict(name=r["Nom"],region=r["Tradition ou région documentée"],source=r["Source"]) for r in rows]
    geo=json.loads(subprocess.check_output(["node","-e",program],input=json.dumps(payload).encode()))
    for row,info in zip(rows,geo,strict=True):
        if not info["ref"]:raise ValueError(row["Nom"])
        row.update(info)
    return groups

@lru_cache(None)
def history_data():
    folder=ROOT/'video/film'
    return tuple(json.loads((folder/name).read_text(encoding='utf8')) for name in ('histoire.json','references-histoire.json'))

def history_block(c,n,x,y,w):
    entries,refs=history_data()
    story=entries[f'{n:02}'];ref=refs[story['source']]
    y=paragraph(c,x,y,'Repère historique',w,12,16,True,TEAL)
    y=paragraph(c,x,y,story['texte'],w,11,15)-2
    citation=''.join('<i>'+escape(t)+'</i>' if j%2 else escape(t) for j,t in enumerate(ref['apa'].split('*')))
    style=ParagraphStyle('Source',fontName='Helvetica',fontSize=9.5,leading=12)
    url=escape(ref['url'],{'"':'&quot;'})
    source=Paragraph(citation+' <link href="'+url+'" color="#006357">'+url+'</link>',style)
    _,height=source.wrap(w,160)
    source.drawOn(c,x,y-height+8)
    return y-height-12

def book_body(c,rows,x,y,w,limit):
    blocks=[];sources={}
    for row in rows:
        ref=row["ref"];sources[ref[3]]=ref[2]
        if row.get("emblem"):
            citation,url=row["emblem"];sources[url]=citation
        label=row["Nom"]+" · "+row["geo"]["text"]
        other=row["Autres noms ou graphies"]
        note=row.get("Interprétation","")
        detail=" · ".join(s for s in [other,note,ref[1]+" ("+ref[4]+")"] if s)
        blocks.append((label,detail,row["geo"]["flags"],ref[3]))
        for v in row["videos"]:sources["https://www.youtube.com/watch?v="+v["id"]]=v["ref"]
    def layout(size,draw):
        yy=y
        for label,detail,codes,url in blocks:
            inset=sum(8*flag(code)[1]+2 for code,_ in codes)+5
            for i,line in enumerate(lines(label,w-inset,size+1,True)):
                if draw:
                    if i==0:flags(c,codes,x,yy,8)
                    text(c,x+inset,yy,line,size+1,True)
                yy-=size+2
            for line in lines(detail,w-7,size):
                if draw:text(c,x+5,yy,line,size,False,MUTE)
                yy-=size+2
            yy-=1
        yy-=3
        for url,citation in sources.items():
            for line in lines(citation.replace("*",""),w,size):
                if draw:
                    text(c,x,yy,line,size,False,TEAL)
                    c.linkURL(url,(x,yy-2,x+pdfmetrics.stringWidth(line,"Atlas",size),yy+size),relative=0)
                yy-=size+2
            yy-=2
        return yy
    size=9
    while layout(size,False)<limit and size>7:size-=.25
    if layout(size,False)<limit:raise ValueError(("Débordement du cahier",rows[0]["Nom"]))
    layout(size,True)

def card(c,item,obj,x,top,w,h,poster,chant):
    n,_,(grid,rows)=item;pod=rows[0].get("podo")
    steps=[str(i) for i,b in enumerate(grid,1) if b=="1"]
    groups=spacing(grid);voice=" / ".join(CELLS[d] for d in groups)
    heading=pod["mesure"]+" · podorythmie" if pod else f"E({len(steps)}, {len(grid)})"
    rule(c,x,top,w)
    text(c,x,top-18,f"{n:02}",15,True,TEAL)
    text(c,x+32,top-18,heading,13,True)
    c.linkURL(SITE+f"?fiche={n}#motif",(x,top-23,x+w,top-2),relative=0)
    if poster:
        circle(c,grid,x+32,top-64,26)
        y=top-34
        for row in rows:
            codes=row["geo"]["flags"];start=flags(c,codes,x+66,y,6.5)
            label=row["Nom"]+("" if codes else " · "+row["Tradition ou région documentée"])
            y=paragraph(c,start,y,label,w-(start-x),9.3,10.3,True)
        if pod:
            y=paragraph(c,x+66,y-2,"Pieds   "+"   ".join(pod["pas"]),w-66,9.5,12,False,TEAL)
        note_y=min(top-90,y-1)
        notation(c,obj,x,note_y-27,w,26)
        y=paragraph(c,x,note_y-39,"Pas   "+" · ".join(steps),w,9.0,10.5)
        if chant:y=paragraph(c,x,y-1,voice,w,9.7,11.3,True,TEAL)
        if y<top-h-1:raise ValueError(("Débordement de l’affiche",n,y,top-h))
        return
    circle(c,grid,x+52,top-66,32,True)
    notation(c,obj,x+110,top-71,w-110,48)
    text(c,x+110,top-83,"Pas à activer   "+", ".join(steps),9.6)
    text(c,x+110,top-97,"Espacements   "+" + ".join(map(str,groups)),9.5)
    y=top-116
    if chant:y=paragraph(c,x,y,voice,w,11.2,14,True,TEAL)-3
    if pod:
        text(c,x,y,"Pieds   "+"   ".join(pod["pas"])+"      Appuis   "+", ".join(map(str,pod["accents"])),10.3,True,TEAL);y-=14
        y=paragraph(c,x,y,FOOT_KEY,w,8.5,11)-2
        y=paragraph(c,x,y,pod["notice"],w,9.5,12)-4
    y=history_block(c,n,x,y-3,w)
    y=paragraph(c,x,y,"Main droite · exercice adapté, une position par croche",w,11,14,True,TEAL)
    for i,label in enumerate(NAMES):
        xx=x+i*w/4
        c.drawImage(ImageReader(hand(i)),xx,y-40,39,40,mask='auto')
        text(c,xx+41,y-24,label,9)
    y=paragraph(c,x,y-55,sequence(grid),w,10,14)-7
    book_body(c,rows,x,y,w,top-h+4)

def generate(groups,objects,poster,chant):
    kind="Affiche" if poster else "Cahier"
    name=kind+("-konnakol" if chant else "-rythmes-euclidiens")+("-24x36" if poster else "")+".pdf"
    width,height=(2592,1728) if poster else (612,792)
    path=BUILD/name
    c=Canvas(str(path),pagesize=(width,height),pageCompression=1,invariant=1)
    title="Compter les rythmes en konnakol" if chant else "Lire les rythmes de l’atlas"
    c.setTitle(title);c.setAuthor("GNU Rythmes Euclidiens")
    per=80 if poster else 1
    for first in range(0,len(groups),per):
        c.setFillColor(HexColor(PAPER));c.rect(0,0,width,height,fill=1,stroke=0)
        x=24 if poster else 30
        text(c,x,height-24,"ATLAS RYTHMIQUE   /   "+("AFFICHE" if poster else "CAHIER DE LECTURE"),11,True,TEAL)
        text(c,x,height-(63 if poster else 52),title,34 if poster else 23,True)
        guide="Dis une syllabe par croche. Frappe sur TA et récite les autres syllabes à voix légère." if chant else "Lis le cercle dans le sens horaire. Le point orange marque le premier pas. Un point plein indique une frappe."
        text(c,x,height-(89 if poster else 72),guide,15 if poster else 9.7)
        if poster:
            entries=sum(len(item[2][1]) for item in groups)
            text(c,1770,height-48,f"{len(groups)} motifs   ·   {entries} entrées   ·   cycles de 3 à 34 pas",21,True,TEAL)
            text(c,1770,height-78,"Le numéro de chaque motif ouvre sa fiche dans l’atlas en ligne.",14)
            if chant:
                text(c,805,height-46,"1 pas   TA      ·      2 pas   TA ka      ·      3 pas   TA ki ta      ·      4 pas   TA ka di mi",16,True,TEAL)
                text(c,805,height-78,"La barre oblique sépare les groupes de syllabes.",14)
        if poster:
            for i,nom in enumerate(NAMES):
                xx=1340+101*i
                c.drawImage(ImageReader(hand(i)),xx,height-86,37,40,mask='auto')
                text(c,xx,height-102,nom,10)
            text(c,1340,height-39,"Main droite · une position par croche, reprise à chaque TA",12,True,TEAL)
        for j,item in enumerate(groups[first:first+per]):
            if poster:
                col,row=j%9,j//9;pitch=(width-48)/9;hp=(height-145)/9
                card(c,item,objects[item[0]],x+col*pitch,height-110-row*hp,pitch-12,hp,True,chant)
            else:
                card(c,item,objects[item[0]],x,height-87,width-60,671,False,chant)
        if poster:
            lx=x+8*pitch;ty=height-110-8*hp
            rule(c,lx,ty,pitch-12);text(c,lx,ty-23,"Jouer les pas québécois",15,True,TEAL)
            paragraph(c,lx,ty-44,"03 · Ti-galop    04 · Tic-et-tac    05 · Double galop    10 · Pas ternaire    11 · Valse",pitch-18,11.5,15)
            paragraph(c,lx,ty-95,FOOT_KEY,pitch-18,11,15)
        else:
            rule(c,x,23,width-60);text(c,x,9,"Atlas rythmique  ·  Les numéros ouvrent les fiches de pratique.",8,False,MUTE)
            text(c,width-66,9,f"{first+1} / {len(groups)}",8,True,TEAL)
        c.showPage()
    c.save()
    return path

if __name__=="__main__":
    BUILD.mkdir(exist_ok=True,parents=True);fonts()
    groups=readings()
    objects={n:score(n,l,g) for n,l,(g,_) in groups}
    paths=[generate(groups,objects,poster,chant) for poster in (True,False) for chant in (False,True)]
    for path in paths:
        poster=path.name.startswith("Affiche")
        with pymupdf.open(path) as pdf:
            assert len(pdf)==(1 if poster else len(groups))
            for i,page in enumerate(pdf):
                expected=groups if poster else groups[i:i+1]
                links=[link.get("uri","") for link in page.get_links()]
                assert [url for url in links if url.startswith(SITE)]==[SITE+f"?fiche={n}#motif" for n,_,_ in expected]
                page_text=" ".join(page.get_text().split())
                for _,_,(_,rows) in expected:
                    for row in rows:
                        assert row["Nom"] in page_text,(path,i,row["Nom"])
                if not poster:
                    hist,refs=history_data();story=hist[f"{expected[0][0]:02}"]
                    assert "Repère historique" in page_text and refs[story["source"]]["url"] in links
                if poster and "konnakol" in path.name:
                    page.get_pixmap(dpi=300).save(BUILD/"Atlas-rythmique-24x36-300ppp.png")
    for path in [*paths,BUILD/"Atlas-rythmique-24x36-300ppp.png"]:
        path.replace(DOC/path.name)
