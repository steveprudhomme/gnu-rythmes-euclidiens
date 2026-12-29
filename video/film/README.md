# Production du film de l’atlas

Le montage réunit les 80 versions dans l’ordre du catalogue. Les cinq chapitres de podorythmie montrent les pieds du point de vue du musicien. Chaque présentation précède quatre cycles de percussion à 60 BPM et quatre cycles de konnakol à 120 BPM.

## Repères historiques

Chaque chapitre s’ouvre sur une capsule narrée. Les textes figurent dans `histoire.json`, avec une clé vers leur référence dans `references-histoire.json`. La source courte apparaît dans le film. La référence complète accompagne la transcription du chapitre et la fiche correspondante sur le site. Les dates de collecte ou de publication indiquent quand une pratique est documentée. Les prises de voix se trouvent dans `histoire-voix.zip`.

## Ouverture guidée

Le chapitre **Introduction · Lire l’atlas rythmique** précède le motif 01. Il part de l’affiche et suit la grille du calypso jusque dans la partition. Les démonstrations font entendre les frappes, les syllabes et le métronome, puis montrent les appuis du ti-galop québécois. Le scénario se trouve dans `guide.json`, les prises dans `guide-voix.zip` et le dessin des écrans dans `guide.py`. Les repères du premier chapitre utilisent la clé `Intro`. Les motifs gardent leurs numéros de 01 à 80.

Pour le contexte du konnakol, voir Centre national des Arts. (s. d.). *South Indian Carnatic music with Autorickshaw*. Artsvivants. https://nac-cna.ca/en/artsalive/resource/autorickshaw/files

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
