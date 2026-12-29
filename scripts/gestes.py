"""Repères de main : exercice de subdivision inspiré du début du laghu à quatre temps."""
from PIL import Image, ImageDraw

NAMES = ("Paume", "Auriculaire", "Annulaire", "Majeur")
CODES = "PARM"

def positions(grid):
    result = []
    for bit in grid:
        result.append(0 if bit == "1" else result[-1]+1)
    return result

def sequence(grid):
    return " / ".join(CODES[:len(group)+1] for group in grid[1:].split("1"))

def hand(active):
    im=Image.new("RGBA",(108,112))
    d=ImageDraw.Draw(im)
    ink="#254e46"; neutral="#dacfb6"; gold="#f1ac49"
    for i,(x,y) in enumerate([(29,20),(46,8),(63,15),(80,35)]):
        selected=active==4-i and i>0
        d.rounded_rectangle((x,y,x+15,75),7,fill=gold if selected else neutral,outline=ink,width=2)
        if selected:d.ellipse((x+4,y+6,x+11,y+13),fill=ink)
    d.polygon([(29,62),(13,47),(7,46),(4,53),(15,77),(31,98),(39,105),(78,105),(90,91),(96,62)],fill=gold if active==0 else neutral,outline=ink,width=2)
    if active==0:d.ellipse((51,76,61,86),fill=ink)
    return im


def lily_legend(grid):
    return 'subtitle = "Main : '+sequence(grid)+'" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur"'

def export_diagram(directory, grid):
    import base64
    from io import BytesIO
    parts=['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 960 305"><title>Compter les croches avec la main droite</title><desc>Paume face à soi, pouce à gauche. Le point désigne la zone active.</desc><rect width="960" height="305" fill="#fbf8ef"/><g font-family="sans-serif" fill="#254e46">']
    parts.append('<text x="28" y="36" font-size="24">Main droite · exercice adapté, une position par croche</text>')
    for i,name in enumerate(NAMES):
        buf=BytesIO();hand(i).save(buf,format="PNG")
        data=base64.b64encode(buf.getvalue()).decode("ascii");x=42+i*220
        parts.append(f'<image x="{x}" y="52" width="108" height="112" xlink:href="data:image/png;base64,{data}"/><text x="{x}" y="188" font-size="19">{CODES[i]} · {name}</text>')
    parts.append(f'<text x="28" y="234" font-size="18">{sequence(grid)}</text><text x="28" y="279" font-size="16">Repartir à la paume sur chaque TA. La barre oblique sépare deux groupes.</text></g></svg>')
    (directory/"gestes.svg").write_text("".join(parts),encoding="utf8")

def export_icons(root):
    directory=root/"web"/"mains"
    directory.mkdir(exist_ok=True)
    for i in range(4):hand(i).save(directory/f"{i}.png")
