"""Construire le lecteur et sa transcription à partir des points de montage."""
from pathlib import Path
from html import escape
import json
P=Path(__file__).resolve().parent
chapters=[line.split('\t') for line in (P/'chapitres.tsv').read_text(encoding='utf8').splitlines()[1:]]
nar=dict(json.loads((P/'narration.json').read_text(encoding='utf8')))
def clock(s):
    s=int(float(s));return f'{s//3600}:{s//60%60:02}:{s%60:02}' if s>=3600 else f'{s//60}:{s%60:02}'
assert len(chapters)==80
options=[];transcript=[]
for key,name,start,end in chapters:
    options.append(f'<option value="{start}" data-id="{int(key)}">{key} · {escape(name)} ({clock(start)})</option>')
    transcript.append(f'<p><a href="#motif-{key}" data-time="{start}">{clock(start)} · {key}</a> <strong>{escape(name)}</strong> — {escape(nar[key])}</p>')
html="""<!doctype html><html lang="fr-CA"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Les 80 motifs en mouvement · Atlas rythmique</title>
<style>*{box-sizing:border-box}body{margin:0;background:#f7f3e8;color:#153b38;font:1rem/1.55 system-ui,sans-serif;border-top:.5rem solid #006a59}main{max-width:68rem;margin:auto;padding:clamp(1rem,3vw,2.6rem)}a{color:#00614e;text-underline-offset:.16em}h1{font:clamp(2.2rem,6vw,4.5rem)/1.05 Georgia,serif;letter-spacing:-.04em;margin:.35em 0}video{display:block;width:100%;aspect-ratio:16/9;background:#102e2c;border-radius:.5rem}nav,.chap{display:flex;align-items:center;gap:.8rem 1.4rem;flex-wrap:wrap;margin:1rem 0}select{font:inherit;max-width:100%;padding:.45rem;color:inherit}details{border-top:1px solid #adc1b4;padding-top:1rem}summary{cursor:pointer;font-weight:bold}footer{margin-top:2rem;color:#586960}</style>
<main><a href="../../">← Atlas rythmique</a><h1>Les 80 motifs en mouvement</h1><p>Une visite de DURATION en français québécois. Essaie chaque motif à 60 BPM, puis suis le konnakol à 120 BPM. Pour les cinq pas québécois, observe les appuis sur la planche.</p>
<video controls playsinline preload="metadata" poster="apercu.jpg"><source src="Atlas-rythmique-80.mp4" type="video/mp4"><track kind="captions" src="fr_CA.vtt" srclang="fr-CA" label="Français (Québec)"></video>
<div class="chap"><label for="chap">Aller au motif</label><select id="chap">OPTIONS</select><a id="fiche" href="../../?fiche=1#origins">Fiche et références</a></div>
<nav><a href="Atlas-rythmique-80.mp4" download>Télécharger le film (MP4)</a><a href="fr_CA.vtt" download>Sous-titres</a><a href="chapitres.tsv" download>Repères de montage (TSV)</a></nav>
<details><summary>Transcription horodatée des 80 chapitres</summary>TRANSCRIPT</details><footer>Voix de narration synthétique · Percussions, partitions et konnakol de l’atlas.</footer></main>
<script>const v=document.querySelector('video'),s=document.querySelector('select'),f=document.querySelector('#fiche');const opts=Array.from(s.options);
function seek(t){v.currentTime=t;v.play().catch(()=>{});}
s.onchange=()=>seek(Number(s.value));
v.ontimeupdate=()=>{let o=opts.findLast(o=>Number(o.value)<=v.currentTime)||opts[0];s.value=o.value;f.href='../../?fiche='+o.dataset.id+'#origins';};
document.querySelectorAll('[data-time]').forEach(a=>a.onclick=e=>{e.preventDefault();seek(Number(a.dataset.time));v.scrollIntoView({block:'center'});});
</script></html>"""
(P/'index.html').write_text(html.replace('DURATION',clock(chapters[-1][-1])).replace('OPTIONS',''.join(options)).replace('TRANSCRIPT',''.join(transcript)),encoding='utf8')
