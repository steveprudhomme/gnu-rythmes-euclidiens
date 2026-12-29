"use strict";
const $ = id => document.getElementById(id);
const paths = {
  download:"M12 3v12m-5-5 5 5 5-5M4 16v5h16v-5", play:"m7 4 13 8-13 8z",
  audio:"M3 10v4m4-8v12m5-16v20m5-16v12m4-8v4", image:"M3 4h18v16H3z M4 17l5-6 5 5 3-3 4 4",
  text:"M5 2h10l4 4v16H5z M8 11h8m-8 4h8", video:"M3 5h13v14H3z M16 10l5-3v10l-5-3",
  midi:"M4 3h16v18H4z M8 4v9m4-9v17m4-17v9"
};
function icon(name) {
  return '<svg class="ico" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="'+(paths[name]||paths.text)+'"/></svg>';
}
function el(tag,text) { const e=document.createElement(tag); if(text!==undefined)e.textContent=text; return e; }
function art(grid,hero=false) {
  const points=[...grid].map((b,i)=>{const a=2*Math.PI*i/grid.length;return [100+78*Math.sin(a),100-78*Math.cos(a)];});
  const stroke=hero?"#ecc777":"#245b47", bg=hero?"#133b34":"#e9ecdf";
  const line=points.filter((_,i)=>grid[i]==="1").map(p=>p.join(",")).join(" ");
  const rings=hero?[30,54,78,95].map(r=>'<circle cx="100" cy="100" r="'+r+'" stroke="#57746a" stroke-dasharray="2 3" fill="none"/>').join(""):"";
  return '<svg viewBox="0 0 200 200" role="img" aria-label="Grille '+grid+', dans le sens horaire">'+rings+'<circle cx="100" cy="100" r="78" fill="none" stroke="'+stroke+'" stroke-width="1.4"/><polygon fill="none" stroke="'+stroke+'" stroke-width="2" points="'+line+'"/>'+points.map(([x,y],i)=>'<circle cx="'+x+'" cy="'+y+'" r="'+(grid[i]==="1"?5.5:3.8)+'" fill="'+(grid[i]==="1"?stroke:bg)+'" stroke="'+stroke+'" stroke-width="1.5"/>').join("")+(hero?"":'<text x="100" y="104" text-anchor="middle" font-family="Georgia,serif" font-size="20" fill="#244438">'+(grid.split("1").length-1)+" / "+grid.length+'</text>')+'</svg>';
}
const motifs=ATLAS.motifs;
const params=new URLSearchParams(location.search);
let current=motifs.find(m=>m.id===Number(params.get("motif")))||motifs[0];
let bpm=params.get("bpm")==="120"?120:60;
let displayRow=current.rows[0];
let synth=null;
const normalize=s=>s.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLocaleLowerCase();
const hits=m=>[...m.grid].flatMap((b,i)=>b==="1"?[i+1]:[]);
function selectionURL(){
  const url=new URL(location.href);url.searchParams.set("motif",current.id);url.searchParams.set("bpm",bpm);
  if (location.protocol!=="file:") history.replaceState(null,"",url);
}
function list(){
  const search=normalize($("search").value.trim());
  const filtered=motifs.filter(m=>normalize([String(m.id).padStart(2,"0"),"E("+hits(m).length+", "+m.grid.length+")",m.grid,...m.rows.flatMap(r=>[r.name,r.other,r.region])].join(" ")).includes(search));
  $("count").textContent=filtered.length;$("matches").textContent=filtered.length+" motifs trouvés";$("list").replaceChildren();
  for(const m of filtered){
    const row=(search && m.rows.find(r=>normalize([r.name,r.other,r.region].join(" ")).includes(search)))||m.rows[0];
    const button=el("button");button.className="entry";button.setAttribute("aria-current",String(m===current));
    const body=el("span");body.append(el("strong",row.name),el("em",row.region+" · E("+hits(m).length+", "+m.grid.length+")"));
    button.append(el("small",String(m.id).padStart(2,"0")),body);
    button.onclick=()=>{current=m;displayRow=row;render();selectionURL();if(matchMedia("(max-width:690px)").matches)$("motif").focus();};
    $("list").append(button);
  }
  if(!filtered.length){const p=el("p","Aucun motif trouvé.");p.className="empty";$("list").append(p);}
}
const defs=[
  ["Source LilyPond","partition.ly","text"],["Fichier MIDI","rythme.mid","midi"],["Partition","partition.png","image"],
  ["Graphique vectoriel","graphique.svg","image"],["Graphique matriciel","graphique.png","image"],
  ["Percussion","rythme.wav","audio"],["Konnakol","konnakol.wav","audio"],
  ["Animation · percussion","rythme-4x.mp4","video"],["Animation · konnakol","konnakol-4x.mp4","video"]
];
function resource([label,file,type]){
  const timed=current.tempo[bpm], shared=file.startsWith("graphique");
  const path=(shared?current.tempo[120].path:timed.path)+"/"+file;
  return {label,path,type,text:file.endsWith(".ly")?timed.ly:undefined, midi:type==="midi"?timed:undefined,
    download:"motif-"+String(current.id).padStart(2,"0")+"-"+(shared?"":bpm+"bpm-")+file,
    context:displayRow.name+(shared?"":" · "+bpm+" BPM")};
}
function assetURL(r) {
  if(location.protocol !== "file:" && /\/konnakol(?:-4x)?\.(wav|mp4)$/.test(r.path)) return r.path+"?v=ka2";
  return r.path;
}
function tile(r){
  const card=el("div");card.className="file";
  const open=el("button");open.innerHTML=icon(r.type);open.setAttribute("aria-label","Ouvrir l’aperçu · "+r.label);
  const label=el("span",r.label);label.append(el("small",r.path.split(".").pop().toUpperCase()));open.append(label);
  open.onclick=()=>preview(r);const a=el("a");a.href=assetURL(r);a.download=r.download||r.path.split("/").pop();
  a.title="Télécharger "+r.label;a.setAttribute("aria-label",a.title);a.innerHTML=icon("download");card.append(open,a);return card;
}
function stopMidi(){if(synth){synth.close().catch(()=>{});synth=null;}}
function midiPlayer(data){
  const player=el("button","▶ Jouer le MIDI");player.className="btn";
  player.onclick=async()=>{
    if(synth){stopMidi();player.textContent="▶ Jouer le MIDI";return;}
    const ctx=new AudioContext();synth=ctx;await ctx.resume();if(synth!==ctx)return;
    player.textContent="■ Arrêter";const start=ctx.currentTime+0.04;
    for(const t of data.hits){const osc=ctx.createOscillator(),gain=ctx.createGain();osc.frequency.value=780;
      gain.gain.setValueAtTime(0.45,start+t);gain.gain.exponentialRampToValueAtTime(.001,start+t+.09);
      osc.connect(gain).connect(ctx.destination);osc.start(start+t);osc.stop(start+t+.1);}
    setTimeout(()=>{if(synth===ctx){stopMidi();player.textContent="▶ Jouer le MIDI";}},1000*(data.duration+.12));
  };return player;
}
function clearViewer(){stopMidi();$("viewer").querySelectorAll("audio,video").forEach(m=>m.pause());$("viewer").replaceChildren();}
function preview(r,play=false){
  clearViewer();$("preview-title").textContent=r.label;$("preview-context").textContent=r.context||"Documents de l’atlas";
  const save=$("save");save.href=assetURL(r);save.download=r.download||r.path.split("/").pop();let media;
  if(r.type==="audio"||r.type==="video"){media=el(r.type);media.controls=true;media.preload="metadata";media.src=assetURL(r);}
  else if(r.type==="image"){media=el("img");media.alt=r.label+" · "+(r.context||"Atlas");media.src=assetURL(r);}
  else if(r.type==="pdf"){media=el("iframe");media.title=r.label;media.src=assetURL(r);}
  else if(r.type==="midi")media=midiPlayer(r.midi);
  else media=el("pre",r.text);
  $("viewer").append(media);$("preview").showModal();if(play && media.play)media.play().catch(()=>{});
}
function render(){
  const m=current,positions=hits(m);list();
  $("ordinal").textContent="Motif "+String(m.id).padStart(2,"0")+" / "+motifs.length;$("name").textContent=displayRow.name;
  $("aliases").textContent=[...new Set(m.rows.map(r=>r.region))].join(" · ");
  $("diagram").innerHTML=art(m.grid);$("ratio").textContent=positions.length+" frappes sur "+m.grid.length+" pas";
  $("steps").replaceChildren(...[...m.grid].map(b=>{const i=el("i");if(b==="1")i.className="on";return i;}));
  $("hit-label").textContent="Pas à frapper · "+positions.join(", ");$("chant").textContent=m.chant;
  $("files").replaceChildren(...defs.map(d=>tile(resource(d))));
  $("references").replaceChildren(...m.rows.map(r=>{const p=el("p",r.name+" · "+r.region+" — ");const a=el("a",r.reference);a.href=r.source;p.append(a);return p;}));
  $("origins").open=false;
}
$("listen").innerHTML=icon("play")+"Percussion";$("speak").innerHTML=icon("play")+"Konnakol";
$("listen").onclick=()=>preview(resource(defs[5]),true);$("speak").onclick=()=>preview(resource(defs[6]),true);
$("close").onclick=()=>$("preview").close();$("preview").addEventListener("close",clearViewer);
$("preview").onclick=e=>{if(e.target===$("preview")){const b=e.target.getBoundingClientRect();if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)e.target.close();}};
$("search").oninput=list;document.querySelectorAll('[name="tempo"]').forEach(r=>{r.checked=+r.value===bpm;r.onchange=()=>{bpm=+r.value;render();selectionURL();};});
$("docs").replaceChildren(...ATLAS.docs.map(d=>tile({...d,type:d.path.endsWith(".pdf")?"pdf":d.path.endsWith(".png")?"image":"text"})));
$("hero-art").innerHTML=art(motifs.find(m=>m.grid.length===16 && hits(m).length===7).grid,true);render();
