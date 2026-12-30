"""Publish the English atlas alongside the French originals. Run from the repository root."""
import csv,json,re,shutil
from pathlib import Path
from bs4 import BeautifulSoup,Comment,Doctype
from english_media import ROOT,EN,terms,tr,lily
from html import escape

def save(p,s):
    p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf8')
def spaced(s):
    return s[:len(s)-len(s.lstrip())]+tr(s.strip())+s[len(s.rstrip()):] if s.strip() else s
def quoted_js(s,lookup):
    def sub(m):
        value=json.loads(m[0]);other=lookup(value)
        return json.dumps(other,ensure_ascii=False) if other!=value else m[0]
    return re.sub(r'"(?:[^"\\\n]|\\.)*"',sub,s)
def words(s):
    if '*' in s or '://' in s:return s
    return spaced(s)
def docs():
    dest=EN/'documents'
    dest.mkdir(parents=True,exist_ok=True)
    p=ROOT/'documents/Catalogue-rythmes-euclidiens.csv'
    with p.open(encoding='utf-8-sig',newline='') as src,(dest/p.name).open('w',encoding='utf-8-sig',newline='') as out:
        rows=csv.reader(src,delimiter=';');w=csv.writer(out,delimiter=';',quoting=csv.QUOTE_ALL)
        next(rows)
        w.writerow(['Pattern','Former number','Name','Other names or spellings','Documented tradition or region','Strokes','Steps','Strike positions (1-based)','Cyclic spacing','Grid (1 = stroke)','Interpretation','Source','Other entries with the same placement','Bibliographic reference','Notated metre','Gestures (one eighth note per step)','Accents (1-based)'])
        for row in rows:
            for i in (2,3,4,10,12,15):row[i]=tr(row[i])
            w.writerow(row)
    p=ROOT/'documents/Rythmes-euclidiens.ly';s=lily(p.read_text(encoding='utf8'))
    for name in names:s=s.replace(name,tr(name))
    save(dest/p.name,s)
def atlas():
    p=ROOT/'web/catalogue.js';s=p.read_text(encoding='utf8');a=json.loads(s.split('=',1)[1].strip().rstrip(';'))
    for m in a['motifs']:
        for r in m['rows']:
            for k in ('name','other','region'):r[k]=tr(r[k])
        m['history']['texte']=tr(m['history']['texte'])
        if 'podo' in m:m['podo']['notice']=tr(m['podo']['notice'])
        for tempo in m['tempo'].values():tempo['ly']=lily(tempo['ly'])
    for doc in a['docs']:
        if doc['path'].startswith('documents/'):
            doc['path']='en/'+doc['path']
            if 'text' in doc:doc['text']=(ROOT/doc['path']).read_text(encoding='utf-8-sig')
        doc['label']=tr(doc['label'])
    save(ROOT/'web/catalogue.en.js','const ATLAS = '+json.dumps(a,ensure_ascii=False,separators=(',',':'))+';\n')
    p=ROOT/'web/reperes.js'
    def region(v):
        if not v.strip() or '/' in v or '*' in v or len(v)<3 or v.isascii() and re.fullmatch(r'[a-z0-9_-]+',v):return v
        return words(v)
    save(ROOT/'web/reperes.en.js',quoted_js(p.read_text(encoding='utf8'),region))
    p=ROOT/'web/atlas.js'
    def ui(v):
        if v.strip() in names:return spaced(v)
        if v.strip() in ui_words:return spaced(v)
        if v.startswith('Main droite,'):return tr(v)
        return v
    js=quoted_js(p.read_text(encoding='utf8'),ui)
    js=js.replace("Grille '+grid+', dans le sens horaire","Grid '+grid+', clockwise")
    js=js.replace('const path=(shared?', 'const local=["text","image","video"].includes(type);\n  const path=(local?"en/":"")+(shared || file==="partition.png"?')
    js=js.replace('a.href=m.tempo[120].path+"/gestes.svg"','a.href="en/"+m.tempo[120].path+"/gestes.svg"').replace('path:m.tempo[120].path+"/partition.png"','path:"en/"+m.tempo[120].path+"/partition.png"')
    save(ROOT/'web/atlas.en.js',js)
def page(p,alternate):
    s=p.read_text(encoding='utf8');doc=BeautifulSoup(s,'html.parser')
    for a in doc.select('[data-atlas-language]'):a.decompose()
    nav=doc.find('nav');link=doc.new_tag('a',href='index.en.html' if p.name=='index.html' else alternate);link['data-atlas-language']='';link['hreflang']='en';link.string='English';nav.append(link)
    # Preserve original markup and whitespace for the normal French generation.
    french=re.sub(r'<a[^>]*data-atlas-language[^>]*>.*?</a>','',s,count=1)
    save(p,french.replace('</nav>','<a href="index.en.html" hreflang="en" data-atlas-language>English</a></nav>',1))
    link['href']='index.html';link['hreflang']='fr-CA';link.string='Français'
    doc.html['lang']='en-CA'
    for el in doc.find_all(string=True):
        if isinstance(el,(Comment,Doctype)) or el.parent.name in ('script','style','i') or el.parent.has_attr('data-atlas-language'):continue
        v=str(el)
        if not v.strip():continue
        el.replace_with(spaced(v))
    for el in doc.find_all(True):
        for k in ('title','placeholder','aria-label','alt'):
            if el.has_attr(k):el[k]=spaced(el[k])
    for el in doc.find_all('script',src=True):el['src']=el['src'].replace('.js?', '.en.js?')
    for a in doc.find_all('a',href=True):
        url=a['href']
        if url in ('video/film/','video/pilote/'):a['href']=url+'index.en.html'
        if url.startswith('../../'):a['href']=url.replace('../../','../../index.en.html',1)
        if url.startswith('?'):a['href']='index.en.html'+url
    target=p.with_name('index.en.html');save(target,str(doc))
    return target
footer='''<script>document.querySelector('[data-atlas-language]').addEventListener('click',function(e){const u=new URL(this.href,location.href);u.search=location.search;u.hash=location.hash;this.href=u.href;});</script>'''
def switch(p):
    s=p.read_text(encoding='utf8')
    if footer not in s:save(p,s.replace('</body>',footer+'</body>'))
catalogue=json.loads((ROOT/'web/catalogue.js').read_text(encoding='utf8').split('=',1)[1].strip().rstrip(';'))
names=sorted({r['name'] for m in catalogue['motifs'] for r in m['rows']},key=len,reverse=True)
ui_words=set("""Paume|Auriculaire|Annulaire|Majeur|Version à lire et à écouter|pied droit|pointe droite|talon droit|pied gauche|Jeu des pieds ·|Informations supplémentaires|motifs trouvés|Aucun motif trouvé.|Source LilyPond|Fichier MIDI|Partition|Graphique vectoriel|Graphique matriciel|Konnakol + métronome|Animation · percussion|Animation · konnakol + métronome|MIDI + métronome|Percussion + métronome|Animation · percussion + métronome|Ouvrir l’aperçu ·|Télécharger|▶ Jouer le MIDI|■ Arrêter|Gestes de la main|Télécharger le schéma de ce motif|Documents de l’atlas|Main droite|Motif|frappes sur|pas|Pas à frapper ·|Repère historique ·|Source de l’emblème|Source vidéo|Le rythme en pratique|Voir le geste ·|Démonstration sur YouTube|Ouvrir le chapitre sur YouTube ↗|Voir l’interprétation sur YouTube ↗|Partition du motif|· frappes aux pas|Fichiers|Noms, traditions et références""".split('|'))
if __name__=='__main__':
    docs();atlas();home=ROOT/'index.html';en=page(home,'index.html');switch(home);switch(en)
