"""Publish the two DITA maps as Markdown, LaTeX, PDF and man pages."""
import subprocess
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
for lang in ("fr","en"):
    src = ROOT / "docs" / "dita" / lang
    dest = ROOT / "docs" / "manual" / lang
    dest.mkdir(parents=True, exist_ok=True)
    book = ET.parse(src/"atlas.ditamap").getroot()
    title = book.findtext("title")
    md = [f"# {title}"]
    tex = [r"\documentclass[11pt,letterpaper]{article}",r"\usepackage[T1]{fontenc}",
           r"\usepackage[margin=25mm]{geometry}",r"\usepackage{lmodern}",
           r"\usepackage[hidelinks]{hyperref}",r"\begin{document}",
           r"\section*{"+title+"}",r"\textit{GNU Rythmes Euclidiens \quad 0.2.0}"]
    man = ['.TH GNU-RYTHMES-EUCLIDIENS 7', '.SH NAME', title]
    for link in book.findall("topicref"):
        topic = ET.parse(src/link.get("href")).getroot()
        heading = topic.findtext("title")
        md.append("## "+heading)
        tex.append(r"\section*{"+heading+"}")
        man.append('.SH "'+heading+'"')
        for p in topic.findall("./body/p"):
            md.append(p.text)
            tex.append(p.text.replace("--",r"-{}-")+r"\par\medskip")
            man.extend([".PP",p.text.replace("-",r"\-")])
    (dest/"manuel.md").write_text("\n\n".join(md)+"\n",encoding="utf8")
    (dest/"manuel.tex").write_text("\n".join(tex+[r"\end{document}"])+"\n",encoding="utf8")
    (dest/"gnu-rythmes-euclidiens.7").write_text("\n".join(man)+"\n",encoding="utf8")
    build=ROOT/"build"/("manual-"+lang)
    build.mkdir(parents=True,exist_ok=True)
    subprocess.run(["pdflatex","-halt-on-error","-interaction=batchmode","-output-directory",str(build),"manuel.tex"],cwd=dest,check=True)
    (dest/"manuel.pdf").write_bytes((build/"manuel.pdf").read_bytes())
