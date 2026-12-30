"""Publish matched French and English film players with shared edit points."""
import re
from pathlib import Path
from bs4 import BeautifulSoup
from english_media import ROOT,tr

def publish(kind):
    dest=ROOT/'video'/kind
    pilot=kind=='pilote'
    frname='Pilote-02-03.mp4' if pilot else 'Atlas-rythmique-80.mp4'
    enname='Pilot-02-03.en.mp4' if pilot else 'Rhythm-Atlas-80.en.mp4'
    french=dest/'index.html'
    original=BeautifulSoup(french.read_text(encoding='utf8'),'html.parser')
    for tag in original.select('[data-language-control]'):
        if tag.name=='a' and isinstance(tag.previous_sibling,str) and tag.previous_sibling.strip()=='·':
            tag.previous_sibling.extract()
        tag.decompose()
    home=original.main.find('a')
    if isinstance(home.next_sibling,str) and home.next_sibling.strip(' ·\n')=='':
        home.next_sibling.extract()
    chapters='reperes.tsv' if pilot else 'chapitres.tsv'
    raw=(dest/chapters).read_text(encoding='utf-8-sig').splitlines()
    rows=[line.split('\t') for line in raw[1:]]
    for i,row in enumerate(rows):
        if pilot:row[0]=['Opening','02 · The shared grid','03 · Ti-galop de reel','120 BPM challenge','Review and sources'][i]
        else:row[1]='Reading the Rhythm Atlas' if i==0 else tr(row[1])
    (dest/'chapters.en.tsv').write_text(('Chapter\tStart frame (24 fps)\tEnd frame (exclusive)' if pilot else 'Pattern\tName\tStart (s)\tEnd (exclusive, s)')+'\n'+''.join('\t'.join(row)+'\n' for row in rows),encoding='utf8')
    for english in (False,True):
        d=BeautifulSoup(str(original),'html.parser')
        d.html['lang']='en-CA' if english else 'fr-CA'
        v=d.video
        for t in v.select('track'):t.decompose()
        for code,file,label in [('fr-CA','Pilote-02-03.fr_CA.vtt' if pilot else 'fr_CA.vtt','Français (Québec)'),('en-CA','en_CA.vtt','English')]:
            t=d.new_tag('track',kind='captions',src=file+('?v=voice2' if code=='en-CA' else ''),srclang=code,label=label);v.append(t)
        a=d.new_tag('a',href='index.html' if english else 'index.en.html',hreflang='fr-CA' if english else 'en-CA')
        a['data-language-control']='';a.string='Français' if english else 'English';d.main.find('a').insert_after(a);a.insert_before(' · ')
        if english:
            for text in list(d.find_all(string=True)):
                if not text.strip() or text.parent.name in ('script','style','i','small','option') or text.parent.has_attr('data-language-control'):continue
                if not text.parent.find_parent('small'):text.replace_with(str(text).replace(text.strip(),tr(text.strip())))
            title='One grid, two ways to play it' if pilot else '80 rhythms in motion'
            d.title.string=title+' · Rhythm Atlas';d.h1.string=title
            d.main.find('a')['href']='../../index.en.html';d.main.find('a').string='← Rhythm Atlas'
            d.main.find('p').string=('Patterns 02 and 03. Listen to the four eighth notes, then try the Québec ti-galop de reel with your feet.' if pilot else 'A narrated tour of all 80 patterns. Start with the circle, the score and the syllables. Each chapter gives a brief history, followed by percussion at 60 BPM and konnakol at 120 BPM. In the five Québec examples, watch where each foot lands.')
            v.source['src']=enname+'?v=voice2';v['poster']='preview.en.jpg';v['aria-label']='English narrated pilot' if pilot else 'English narrated rhythm atlas'
            d.footer.string='English narration synthesized with Chatterbox. Percussion, scores and konnakol from the Rhythm Atlas.'
            for a in d.find_all('a',href=True):
                href=a['href']
                if frname in href:a['href']=enname+'?v=voice2';a.string='Download video (MP4)'
                elif href.endswith(('.srt','.vtt')):a['href']='en_CA.srt' if pilot else 'en_CA.vtt';a.string='Download English captions'
                elif href==chapters:a['href']='chapters.en.tsv';a.string='Download chapter times (TSV)'
                elif href.startswith('../../?'):a['href']=href.replace('../../?','../../index.en.html?')
            if pilot:
                d.find(id='chapitres')['aria-label']='Chapters'
                d.find_all('nav')[-1]['aria-label']='Files and pattern cards'
            else:
                d.find('label',attrs={'for':'chap'}).string='Jump to chapter'
                d.find(id='fiche')['href']='../../index.en.html'
                d.find(id='fiche').string='Open the atlas'
                for o,r in zip(d.select('option'),rows,strict=True):
                    o.string=('Introduction' if r[0]=='Intro' else r[0])+' · '+r[1]+' '+re.search(r'\([\d:]+\)$',o.text)[0]
                for a in d.select('small a'):
                    if 'http' in a.get('href',''):a.string='Historical source'
                d.summary.string='Transcript of the introduction and all 80 patterns'
            for script in d.find_all('script'):
                s=script.string
                if s:script.string=s.replace('reperes.tsv','chapters.en.tsv').replace('../../?fiche=','../../index.en.html?fiche=').replace("'../../'","'../../index.en.html'").replace('Fiche et références','Pattern and references').replace('Ouvrir l’atlas','Open the atlas')
        helper=d.new_tag('script');helper['data-language-control']=''
        helper.string="""const movie=document.querySelector('video'),language=document.querySelector('a[data-language-control]');
language.addEventListener('click',()=>{const url=new URL(language.href);url.searchParams.set('t',Math.floor(movie.currentTime));language.href=url.href;});
const arrival=Number(new URLSearchParams(location.search).get('t'));if(arrival>0){const restore=()=>{movie.currentTime=Math.min(arrival,movie.duration);};if(movie.readyState>=1)restore();else movie.addEventListener('loadedmetadata',restore,{once:true});}"""
        d.main.append(helper)
        (dest/('index.en.html' if english else 'index.html')).write_text(str(d),encoding='utf8')
if __name__=='__main__':
    for kind in ('film','pilote'):publish(kind)
