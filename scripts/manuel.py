"""Publish the project's bilingual DITA maps as Markdown, TeX, PDF and man pages."""
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
VERSION=(ROOT/'VERSION').read_text().strip()
def latex(s):
    chars={'\\':r'\textbackslash{}','_':r'\_','&':r'\&','%':r'\%','#':r'\#','$':r'\$','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}
    return ''.join(chars.get(c,c) for c in s)
for lang in ('fr','en'):
    src=ROOT/'docs/dita'/lang;dest=ROOT/'docs/manual'/lang
    dest.mkdir(parents=True,exist_ok=True)
    book=ET.parse(src/'atlas.ditamap').getroot();title=book.findtext('title')
    md=['# '+title]
    tex=[r'\documentclass[11pt,letterpaper]{article}',r'\usepackage[T1]{fontenc}',r'\usepackage[margin=25mm]{geometry}',r'\usepackage{lmodern,graphicx}',r'\usepackage[hidelinks]{hyperref}',r'\begin{document}',r'\section*{'+latex(title)+'}',r'\textit{GNU Rythmes Euclidiens \quad '+VERSION+'}']
    man=['.TH GNU-RYTHMES-EUCLIDIENS 7','.SH NAME',title]
    for link in book.findall('topicref'):
        topic=ET.parse(src/link.get('href')).getroot();heading=topic.findtext('title')
        md.append('## '+heading);tex.append(r'\section*{'+latex(heading)+'}');man.extend(['.SH "'+heading+'"'])
        for block in topic.find('body'):
            if block.tag=='p':
                s=block.text;md.append(s);tex.append(latex(s)+r'\par\medskip');man.extend(['.PP',s])
            elif block.tag=='ol':
                steps=[];tex.append(r'\begin{enumerate}')
                for n,li in enumerate(block.findall('li'),1):
                    s=li.findtext('p');cmd=li.findtext('codeblock')
                    steps.append(f'{n}. {s}');tex.append(r'\item '+latex(s));man.extend([f'.IP "{n}." 4',s])
                    if cmd:
                        steps.append('\n   ```text\n   '+cmd+'\n   ```\n')
                        tex.extend([r'\begin{verbatim}',cmd,r'\end{verbatim}']);man.extend(['.nf',cmd,'.fi'])
                md.append('\n'.join(steps));tex.append(r'\end{enumerate}')
            elif block.tag=='image':
                href=block.get('href');alt=block.findtext('alt')
                md.append(f'![{alt}]({href})');tex.extend([r'\includegraphics[width=16mm]{'+href+'}',r'\quad '+latex(alt)+r'\par']);man.extend(['.PP',alt])
            else:raise ValueError(block.tag)
    (dest/'manuel.md').write_text('\n\n'.join(md)+'\n',encoding='utf8')
    (dest/'manuel.tex').write_text('\n'.join(tex+[r'\end{document}'])+'\n',encoding='utf8')
    (dest/'gnu-rythmes-euclidiens.7').write_text('\n'.join(man)+'\n',encoding='utf8')
    build=ROOT/'build'/('manual-'+lang);build.mkdir(parents=True,exist_ok=True)
    subprocess.run(['pdflatex','-halt-on-error','-interaction=batchmode','-output-directory',str(build),'manuel.tex'],cwd=dest,check=True)
    (dest/'manuel.pdf').write_bytes((build/'manuel.pdf').read_bytes())
