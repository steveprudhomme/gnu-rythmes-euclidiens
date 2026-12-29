"""Build the offline atlas manifest from the actual downloadable files."""
import json
from gestes import positions
from exports import export_catalogue
from pathlib import Path
from generer import ROOT, DOC, TEMPOS, CELLS, catalogue, display_order, folder, spacing
from verifier import midi_hits

def manifest():
    film = ROOT / "video" / "film"
    stories = json.loads((film / "histoire.json").read_text(encoding="utf8"))
    sources = json.loads((film / "references-histoire.json").read_text(encoding="utf8"))
    motifs = []
    for number,legacy,(grid,rows) in display_order(catalogue()):
        directory = folder(legacy,grid)
        readings = [{"name": r["Nom"], "other": r["Autres noms ou graphies"],
                     "region": r["Tradition ou région documentée"], "source": r["Source"],
                     "reference": r["Référence bibliographique"]} for r in rows]
        tempo = {}
        for bpm in TEMPOS:
            path = directory if bpm==120 else directory/"60-bpm"
            starts,end,division = midi_hits(path/"rythme.mid",bpm)
            tempo[bpm] = {"path": path.relative_to(ROOT).as_posix(),
                         "ly": (path/"partition.ly").read_text(encoding="utf8"),
                         "hits": [tick*60/(division*bpm) for tick in starts],
                         "duration": end*60/(division*bpm)}
            for filename in ("rythme-clic.mid","rythme-clic.wav","rythme-clic-4x.mp4","partition.png","rythme.wav","konnakol.wav","rythme-4x.mp4","konnakol-4x.mp4"):
                assert (path/filename).is_file()
        story = stories[f"{number:02}"]
        history = {"texte": story["texte"], **sources[story["source"]]}
        motifs.append({"hand":positions(grid),"history": history,"id": number,"legacy":legacy,"grid": grid,"rows":readings,**({"podo":rows[0]["podo"]} if "podo" in rows[0] else {}),"tempo":tempo,
                       "chant":" / ".join(CELLS[n] for n in spacing(grid))})
    docs=[]
    names={"Affiche-rythmes-euclidiens-24x36.pdf":"Affiche des rythmes",
           "Affiche-konnakol-24x36.pdf":"Affiche konnakol",
           "Atlas-rythmique-24x36-300ppp.png":"Atlas à 300 ppp",
           "Cahier-rythmes-euclidiens.pdf":"Cahier des rythmes",
           "Cahier-konnakol.pdf":"Cahier konnakol",
           "Catalogue-rythmes-euclidiens.csv":"Tableau du catalogue",
           "Rythmes-euclidiens.ly":"Partitions de l’atlas"}
    for path in sorted(DOC.iterdir()):
        docs.append({"path":path.relative_to(ROOT).as_posix(),"label":names[path.name]})
    for lang,name in (("fr","Manuel français"),("en","English handbook")):
        docs.append({"path":f"docs/manual/{lang}/manuel.pdf","label":name})
    for doc in docs:
        if Path(doc["path"]).suffix in (".ly",".csv"):
            doc["text"]=(ROOT/doc["path"]).read_text(encoding="utf-8-sig")
    return {"motifs":motifs,"docs":docs}

if __name__=="__main__":
    export_catalogue()
    data=json.dumps(manifest(),ensure_ascii=False,separators=(",",":"))
    (ROOT/"web"/"catalogue.js").write_text("const ATLAS = "+data+";\n",encoding="utf8")
