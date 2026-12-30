const gestureNames=["Palm","Little finger","Ring finger","Middle finger"];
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
  return '<svg viewBox="0 0 200 200" role="img" aria-label="Grid '+grid+', clockwise">'+rings+'<circle cx="100" cy="100" r="78" fill="none" stroke="'+stroke+'" stroke-width="1.4"/><polygon fill="none" stroke="'+stroke+'" stroke-width="2" points="'+line+'"/>'+points.map(([x,y],i)=>'<circle cx="'+x+'" cy="'+y+'" r="'+(grid[i]==="1"?5.5:3.8)+'" fill="'+(grid[i]==="1"?stroke:bg)+'" stroke="'+stroke+'" stroke-width="1.5"/>').join("")+(hero?"":'<text x="100" y="104" text-anchor="middle" font-family="Georgia,serif" font-size="20" fill="#244438">'+(grid.split("1").length-1)+" / "+grid.length+'</text>')+'</svg>';
}
const motifs=ATLAS.motifs;
const byGrid=new Map();
for(const m of motifs){
  if(!byGrid.has(m.grid))byGrid.set(m.grid,[]);
  byGrid.get(m.grid).push(m);
}
const numberOf=m=>String(m.id).padStart(2,"0");
const gridNumbers=m=>byGrid.get(m.grid).map(numberOf).join(" / ");
function readings(m){return byGrid.get(m.grid).flatMap(v=>v.rows);}
function variants(m,onchange){
  const block=el("div"),group=byGrid.get(m.grid);
  if(group.length===1)return block;
  const label=el("label","Choose a version ");
  const select=el("select");
  for(const v of group){
    const option=el("option",numberOf(v)+" · "+v.rows[0].name);
    option.value=v.id;option.selected=v===m;select.append(option);
  }
  select.onchange=()=>onchange(group.find(v=>v.id===Number(select.value)));
  label.append(select);block.className="versions";block.append(label);return block;
}
const params=new URLSearchParams(location.search);
let current=motifs.find(m=>m.id===Number(params.get("fiche")))||motifs.find(m=>m.legacy===Number(params.get("motif")))||motifs[0];
let bpm=params.get("bpm")==="120"?120:60;
let posterMode=params.get("vue")==="affiche";
let displayRow=current.rows[0];
let synth=null;
const normalize=s=>s.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLocaleLowerCase();
const hits=m=>[...m.grid].flatMap((b,i)=>b==="1"?[i+1]:[]);
$("search").value=params.get("q") || "";
function footwork(p){
  const block=el("div");
  const labels={D:"right foot",Dp:"right toe",Dt:"right heel",G:"left foot"};
  block.append(el("h4","Footwork · "+p.mesure),el("p",p.pas.map((g,i)=>(i+1)+". "+(labels[g]||"silence")+(p.accents.includes(i+1)?" (accent)":"")).join(" · ")),el("p",p.notice));
  return block;
}
function supplement(m){
  const details=el("details");
  details.append(el("summary","Additional information"));
  for(const v of byGrid.get(m.grid)){
    if(v.podo){
      details.append(el("strong",v.rows[0].name+" · Québec"),footwork(v.podo));
    }
  }
  return details;
}
function selectVersion(m){
  current=m;displayRow=m.rows[0];render();selectionURL();
}
function selectionURL(){
  const url=new URL(location.href);url.searchParams.delete("motif");url.searchParams.set("fiche",current.id);url.searchParams.set("bpm",bpm);
  if($("search").value) url.searchParams.set("q",$("search").value); else url.searchParams.delete("q");
  if(posterMode) url.searchParams.set("vue","affiche"); else url.searchParams.delete("vue");
  if (location.protocol!=="file:") history.replaceState(null,"",url);
}
function list(){
  const search=normalize($("search").value.trim());
  const matching=motifs.filter(m=>normalize([String(m.id).padStart(2,"0"),"E("+hits(m).length+", "+m.grid.length+")",m.grid,...m.rows.flatMap(r=>[r.name,r.other,r.region,geographicInfo(r).text])].join(" ")).includes(search));
  const chosen=new Map();
  for(const m of matching){
    if(!chosen.has(m.grid)||m===current)chosen.set(m.grid,m);
  }
  const filtered=[...chosen.values()];
  $("count").textContent=filtered.length;$("matches").textContent=filtered.length+" patterns found";$("list").replaceChildren();
  for(const m of filtered){
    const row=(search && m.rows.find(r=>normalize([r.name,r.other,r.region,geographicInfo(r).text].join(" ")).includes(search)))||m.rows[0];
    const button=el("button");button.className="entry";button.setAttribute("aria-current",String(m.grid===current.grid));
    const body=el("span");const place=el("em");place.append(regionLabel(row),m.podo?" · "+m.podo.mesure:" · E("+hits(m).length+", "+m.grid.length+")");body.append(el("strong",byGrid.get(m.grid).length>1 && !search?byGrid.get(m.grid).map(v=>v.rows[0].name).join(" / "):row.name),place);
    button.append(el("small",gridNumbers(m)),body);
    button.onclick=()=>{current=m;displayRow=row;render();selectionURL();if(matchMedia("(max-width:690px)").matches)$("motif").focus();};
    $("list").append(button);
  }
  if(posterMode) drawPoster(filtered);
  if(!filtered.length){const p=el("p","No matching patterns.");p.className="empty";$("list").append(p);}
}
const defs=[
  ["LilyPond source","partition.ly","text"],["MIDI file","rythme.mid","midi"],["Score","partition.png","image"],
  ["Vector diagram","graphique.svg","image"],["Raster diagram","graphique.png","image"],
  ["Percussion","rythme.wav","audio"],["Konnakol + metronome","konnakol.wav","audio"],
  ["Animation · percussion","rythme-4x.mp4","video"],["Animation · konnakol + metronome","konnakol-4x.mp4","video"],
  ["MIDI + metronome","rythme-clic.mid","midi"],["Percussion + metronome","rythme-clic.wav","audio"],
  ["Animation · percussion + metronome","rythme-clic-4x.mp4","video"]
];
function resource([label,file,type],m=current,name=displayRow.name){
  const timed=m.tempo[bpm], shared=file.startsWith("graphique");
  const local=["text","image","video"].includes(type);
  const path=(local?"en/":"")+(shared || file==="partition.png"?m.tempo[120].path:timed.path)+"/"+file;
  return {label,path,type,motif:m,click:file.includes("-clic"),tempo:bpm,text:file.endsWith(".ly")?timed.ly:undefined, midi:type==="midi"?timed:undefined,
    download:"motif-"+String(m.id).padStart(2,"0")+"-"+(shared?"":bpm+"bpm-")+(file.startsWith("konnakol")?file.replace("konnakol","konnakol-clic"):file),
    context:name+(shared?"":" · "+bpm+" BPM")};
}
function assetURL(r) {
  if(location.protocol !== "file:" && /^documents\/.*\.(csv|ly)$/.test(r.path))return r.path+"?v=pratique1";
  if(location.protocol !== "file:" && /^documents\/(Affiche-|Cahier-|Atlas-)/.test(r.path))return r.path+"?v=pratique1";
  if(location.protocol !== "file:" && r.path.startsWith("rythmes/") && /\.(?:mp4|svg|png|ly|mid)$/.test(r.path)) return r.path+"?v=pratique1";
  if(location.protocol !== "file:" && /\/konnakol(?:-4x)?\.(wav|mp4)$/.test(r.path)) return r.path+"?v=pratique1";
  return r.path;
}
function tile(r){
  const card=el("div");card.className="file";
  const open=el("button");open.innerHTML=icon(r.type);open.setAttribute("aria-label","Open preview · "+r.label);
  const label=el("span",r.label);label.append(el("small",r.path.split(".").pop().toUpperCase()));open.append(label);
  open.onclick=()=>preview(r);const a=el("a");a.href=assetURL(r);a.download=r.download||r.path.split("/").pop();
  a.title="Download "+r.label;a.setAttribute("aria-label",a.title);a.innerHTML=icon("download");card.append(open,a);return card;
}
function stopMidi(){if(synth){synth.close().catch(()=>{});synth=null;}}
function midiPlayer(data,resource,update){
  const player=el("button","▶ Play MIDI");player.className="btn";
  player.onclick=async()=>{
    if(synth){stopMidi();player.textContent="▶ Play MIDI";return;}
    const ctx=new AudioContext();synth=ctx;await ctx.resume();if(synth!==ctx)return;
    player.textContent="■ Stop";const start=ctx.currentTime+0.04;
    const cycles=resource.click && resource.motif.grid.length%2?2:1;
    function tone(t,freq,amp){
      const osc=ctx.createOscillator(),gain=ctx.createGain();
      osc.frequency.value=freq;gain.gain.setValueAtTime(amp,start+t);
      gain.gain.exponentialRampToValueAtTime(.001,start+t+.06);
      osc.connect(gain).connect(ctx.destination);osc.start(start+t);osc.stop(start+t+.07);
    }
    for(let c=0;c<cycles;c++)for(const t of data.hits)tone(t+c*data.duration,780,.42);
    if(resource.click)for(let j=0;j<resource.motif.grid.length*cycles;j+=2)tone(j*30/resource.tempo,1680,.27);
    function follow(){if(synth===ctx){update(Math.max(0,ctx.currentTime-start));requestAnimationFrame(follow);}}
    follow();
    setTimeout(()=>{if(synth===ctx){stopMidi();player.textContent="▶ Play MIDI";}},1000*(data.duration*cycles+.12));
  };return player;
}

function handKey(m){
  const block=el("details");block.append(el("summary","Hand gestures"));
  const strip=el("div");
  gestureNames.forEach((name,i)=>{
    const img=el("img");img.src="web/mains/"+i+".png";img.alt=name;img.width=45;img.height=47;
    strip.append(img,document.createTextNode(" "+name+" "));
  });
  block.append(strip,el("p","Right hand, palm facing you. Mark TA with palm, then count the group's eighth notes from the atrial. Go back to the palm at the next TA. Adapted exercise of carnatic counting."),
    el("p",m.hand.map((j,i)=>(i && !j?" / ":"")+"PARM"[j]).join("")));
  const a=el("a","Download this pattern’s hand diagram");a.href="en/"+m.tempo[120].path+"/gestes.svg";a.download="motif-"+m.id+"-gestes.svg";block.append(a);
  return block;
}
function clearViewer(){stopMidi();$("viewer").querySelectorAll("audio,video").forEach(m=>m.pause());$("viewer").replaceChildren();}
function preview(r,play=false){
  $("loop-wrap").hidden=!(r.type==="audio"||r.type==="video");
  $("save").hidden=false;
  clearViewer();$("preview-title").textContent=r.label;$("preview-context").textContent=r.context||"Atlas documents";
  const save=$("save");save.href=assetURL(r);save.download=r.download||r.path.split("/").pop();let media;
  let panel,update=()=>{};
  if(r.motif && ["audio","midi","video"].includes(r.type)){
    panel=el("div");const img=el("img"),name=el("strong");
    img.width=65;img.height=67;panel.append(img,name,handKey(r.motif));
    let last=-1;update=t=>{const j=Math.floor(t*r.tempo/30)%r.motif.hand.length,i=r.motif.hand[j];if(i===last)return;last=i;
      img.src="web/mains/"+i+".png";img.alt="Right hand";name.textContent=gestureNames[i];};update(0);
  }
  if(r.type==="audio"||r.type==="video"){media=el(r.type);media.controls=true;media.loop=$("loop").checked;media.preload="metadata";media.src=assetURL(r);}
  else if(r.type==="image"){media=el("img");media.alt=r.label+" · "+(r.context||"Atlas");media.src=assetURL(r);}
  else if(r.type==="pdf"){media=el("iframe");media.title=r.label;media.src=assetURL(r);}
  else if(r.type==="midi")media=midiPlayer(r.midi,r,update);
  else media=el("pre",r.text);
  if(panel && (r.type==="audio"||r.type==="video")){
    const sync=()=>update(media.currentTime);
    media.addEventListener("seeked",sync);
    media.addEventListener("play",()=>{function frame(){if(media.isConnected&&!media.paused){sync();requestAnimationFrame(frame);}}frame();});
  }
  $("viewer").append(media);if(panel)$("viewer").append(panel);$("preview").showModal();if(play && media.play)media.play().catch(()=>{});
}
function render(){
  const m=current,positions=hits(m);list();
  $("ordinal").textContent="Pattern "+String(m.id).padStart(2,"0");$("name").textContent=displayRow.name;
  $("aliases").replaceChildren(...readings(m).filter((row,i,all)=>all.findIndex(other=>geographicInfo(other).text===geographicInfo(row).text)===i).map(regionLabel));
  $("diagram").innerHTML=art(m.grid);$("ratio").textContent=positions.length+" strokes in "+m.grid.length+" steps";
  $("steps").replaceChildren(...[...m.grid].map(b=>{const i=el("i");if(b==="1")i.className="on";return i;}));
  $("hit-label").textContent="Strike on steps · "+positions.join(", ");$("chant").textContent=m.chant;
  $("versions").replaceChildren(variants(m,selectVersion),handKey(m));
  $("footwork").replaceChildren(...(byGrid.get(m.grid).some(v=>v.podo)?[supplement(m)]:[]));
  $("files").replaceChildren(...defs.map(d=>tile(resource(d))));
  fillReferences($("references"),m,"fiche");
  showVideos($("video-detail"),m);
  $("origins").open=false;
}
$("listen").innerHTML=icon("play")+"Percussion";$("speak").innerHTML=icon("play")+"Konnakol";
$("listen").onclick=()=>preview(resource(defs[5]),true);$("speak").onclick=()=>preview(resource(defs[6]),true);
$("close").onclick=()=>$("preview").close();$("preview").addEventListener("close",clearViewer);
$("preview").onclick=e=>{if(e.target===$("preview")){const b=e.target.getBoundingClientRect();if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)e.target.close();}};
$("search").oninput=()=>{list();selectionURL();};document.querySelectorAll('[name="tempo"]').forEach(r=>{r.checked=+r.value===bpm;r.onchange=()=>{bpm=+r.value;render();selectionURL();};});
$("docs").replaceChildren(...ATLAS.docs.map(d=>tile({...d,type:d.path.endsWith(".pdf")?"pdf":d.path.endsWith(".png")?"image":"text"})));
$("hero-art").innerHTML=art(motifs.find(m=>m.grid.length===16 && hits(m).length===7).grid,true);render();
function regionLabel(row){
  const {text,flags}=geographicInfo(row);
  const wrap=el("span");wrap.className="region";
  for(const [code,label] of flags){
    const flag=el("img");flag.src="web/flags/"+code+".svg";flag.alt=label;flag.title=label;
    flag.width=20;flag.height=15;wrap.append(flag);
  }
  wrap.append(text);return wrap;
}
function fillReferences(container,m,view){
  container.replaceChildren();
  const cited=new Map();
  function addSource(citation,url){
    if(!cited.has(url))cited.set(url,{citation,url,id:view+"-"+m.id+"-source-"+(cited.size+1)});
    return cited.get(url);
  }
  const history=m.history;
  const source=addSource(history.apa,history.url);
  const paragraph=el("p"),citation=el("a",history.court);
  citation.href="#"+source.id;
  paragraph.append(el("strong","Historical note · "+m.rows[0].name)," — ",history.texte," ",citation);
  container.append(paragraph);
  for(const row of readings(m)){
    const ref=references.find(([key])=>row.source.includes(key));
    const line=el("p");line.append(el("strong",row.name)," · ",regionLabel(row));
    const source=addSource(ref?ref[2]:row.reference,ref?ref[3]:row.source);
    const link=el("a",ref?ref[1]+" ("+ref[4]+")":row.reference);
    link.href="#"+source.id;line.append(" · ",link);
    const emblemRef=emblemSources[row.region];
    if(emblemRef){
      const ref=addSource(...emblemRef);const a=el("a","Emblem source");
      a.href="#"+ref.id;line.append(" · ",a);
    }
    for(const v of videos.filter(v=>v.name===row.name)){
      const video=addSource(v.ref,videoURL(v));const link=el("a","Video source");
      link.href="#"+video.id;line.append(" · ",link);
    }
    container.append(line);
  }
  for(const source of [...cited.values()].sort((a,b)=>a.citation.localeCompare(b.citation,"fr"))){
    const p=bibEntry(source.citation,source.url);p.id=source.id;container.append(p);
  }
}
function bibEntry(citation,url){
  const p=el("p");p.className="citation";
  citation.split("*").forEach((part,i)=>p.append(i%2?el("i",part):document.createTextNode(part)));
  const link=el("a",url);link.href=url;p.append(" ",link);return p;
}
function videoURL(v){return "https://www.youtube.com/watch?v="+v.id;}
function chapterTime(seconds){return Math.floor(seconds/60)+":"+String(seconds%60).padStart(2,"0");}
function showVideos(container,m){
  const relevant=videos.filter(v=>m.rows.some(r=>r.name===v.name));
  container.replaceChildren();container.hidden=!relevant.length;
  if(!relevant.length)return;
  container.append(el("h3","The rhythm in performance"));
  for(const v of relevant){
    const box=el("div");box.className="example";
    box.append(el("strong",v.label),el("p",v.note));
    if(v.end){
      const button=el("button","Watch the movement · "+chapterTime(v.start)+"–"+chapterTime(v.end));button.className="btn";
      button.onclick=()=>{
        clearViewer();
        $("preview-title").textContent=v.label;$("preview-context").textContent="YouTube demonstration";
        $("loop-wrap").hidden=true;$("save").hidden=true;
        const player=el("iframe");player.title=v.label;player.allowFullscreen=true;
        player.referrerPolicy="strict-origin-when-cross-origin";
        player.src="https://www.youtube-nocookie.com/embed/"+v.id+"?start="+v.start+"&end="+v.end+"&rel=0";
        const fallback=el("a","Open this chapter on YouTube ↗");fallback.href=videoURL(v)+"&t="+v.start+"s";fallback.target="_blank";fallback.rel="noopener";
        $("viewer").append(player,fallback);$("preview").showModal();
      };
      box.append(button);
    }else{const a=el("a","Watch the performance on YouTube ↗");a.href=videoURL(v);a.target="_blank";a.rel="noopener";box.append(a);}

    container.append(box);
  }
}
function drawPoster(filtered){
  const cards=filtered.map(m=>posterCard(m));
  $("poster-grid").replaceChildren(...cards);
  if(!cards.length)$("poster-grid").append(el("p","No matching patterns."));
}
function posterCard(m){
    const card=el("article");card.className="poster-card";const head=el("div");head.className="poster-head";
    const chart=el("div");chart.innerHTML=art(m.grid);const title=el("div");
    title.append(el("small","Pattern "+gridNumbers(m)),el("h3",m.rows[0].name));
    head.append(chart,title);card.append(head);
    const partition=el("img");partition.className="poster-score";partition.loading="lazy";partition.alt="Score for pattern "+m.id+" · strike on steps "+hits(m).join(", ");
    partition.src=assetURL({path:"en/"+m.tempo[120].path+"/partition.png"});card.append(partition);

    card.append(el("p",m.chant),handKey(m));
    const places=el("div");places.className="poster-names";
    for(const row of readings(m)){const line=el("div");line.append(el("b",row.name)," · ",regionLabel(row));places.append(line);}
    card.append(places);
    const listen=el("div");listen.className="plays";
    for(const [idx,title] of [[5,"Percussion"],[6,"Konnakol"]]){
      const b=el("button",title);b.onclick=()=>preview(resource(defs[idx],m,m.rows[0].name),true);listen.append(b);
    }
    if(byGrid.get(m.grid).length>1){
      card.append(variants(m,v=>{
        current=v;displayRow=v.rows[0];selectionURL();
        const next=posterCard(v);card.replaceWith(next);next.querySelector("select").focus();
        // Refresh the detail view when the reader leaves the poster.
      }));
    }
    card.append(listen);
    const detail=el("details");detail.append(el("summary","Files"));
    const group=el("div");group.className="poster-files";
    group.append(...defs.map(d=>tile(resource(d,m,m.rows[0].name))));
    detail.append(group);
    const sources=el("details");sources.append(el("summary","Names, traditions and references"));
    const refs=el("div");fillReferences(refs,m,"affiche");sources.append(refs);
    card.append(detail,sources);
    if(byGrid.get(m.grid).some(v=>v.podo))card.append(supplement(m));
    const example=el("div");showVideos(example,m);card.append(example);
    return card;
}
function switchView(next,update=true){
  posterMode=next;
  $("detail-view").hidden=next;$("poster").hidden=!next;
  $("mode-affiche").setAttribute("aria-pressed",String(next));$("mode-fiche").setAttribute("aria-pressed",String(!next));
  document.querySelector(".skip").href=next?"#poster":"#motif";
  if(next)list();else render();
  if(update)selectionURL();
}
$("mode-affiche").onclick=()=>switchView(true);
$("mode-fiche").onclick=()=>switchView(false);
$("loop").onchange=()=>{const player=$("viewer").querySelector("audio,video");if(player)player.loop=$("loop").checked;};
switchView(posterMode,false);
if(!posterMode && ["#origins","#bibliographie"].includes(location.hash)){
  $("origins").open=true;$("origins").scrollIntoView();
}

