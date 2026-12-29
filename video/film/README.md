# Production du film de l’atlas

Le montage réunit les 80 versions dans l’ordre du catalogue. Les cinq chapitres de podorythmie montrent les pieds du point de vue du musicien. Chaque présentation précède quatre cycles de percussion à 60 BPM et quatre cycles de konnakol à 120 BPM.

## Reconstruire sous Windows

Depuis la racine du dépôt, installer Node.js, Python, NumPy, Pillow, PyMuPDF, ReportLab, pdfrw, LilyPond et FFmpeg avec libx264. Les polices utilisées sont Georgia et Segoe UI. Exécuter successivement les commandes suivantes.

```powershell
python scripts/imprimes.py
python video/film/assembler.py
Copy-Item build/film/Atlas-rythmique-80.mp4 video/film/Atlas-rythmique-80.mp4
python video/film/lecteur.py
```

Le montage utilise les prises québécoises dans `narration.zip` et les pistes WAV des fiches. Le texte des prises figure dans `narration.json`. Les changements d’appui et de syllabe sont calés sur les croches. Le sommaire `chapitres.tsv` donne le début inclusif et la fin exclusive de chaque motif en secondes. Chaque début de chapitre correspond à une image clé. Le MP4 contient les chapitres et la piste de sous-titres français. Les lecteurs Web peuvent aussi charger `fr_CA.vtt`.

## Repères historiques

L’atlas donne priorité aux bannières documentées de l’époque. La bannière rouge à damier évoque un exemple ghaznévide parmi les enseignes de la Perse médiévale. Son dessin est schématique. Pour la Grèce antique, la chouette reproduit le motif monétaire de la cité d’Athènes. Les fiches concernées donnent la source de chaque emblème, distincte de la source musicale. Les lieux contemporains et les aires culturelles sans époque précisée conservent leurs repères géographiques légendés.
