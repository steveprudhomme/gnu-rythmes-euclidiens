# GNU Rythmes Euclidiens

Écoute, lis et joue les 75 motifs euclidiens et les cinq fiches de podorythmie québécoise. L’index relie 146 entrées à leurs partitions, graphiques et pistes de pratique. Le générateur est libre et gratuit sous [GPL-3.0-or-later](LICENSE).

[Ouvrir l’atlas interactif](https://steveprudhomme.github.io/gnu-rythmes-euclidiens/) · [English atlas](https://steveprudhomme.github.io/gnu-rythmes-euclidiens/index.en.html) · [English](README.en.md) · [Chercher un rythme](INDEX.md) · [Manuel français (PDF)](docs/manual/fr/manuel.pdf)

La [vue affiche](https://steveprudhomme.github.io/gnu-rythmes-euclidiens/?vue=affiche) réunit les 80 fiches, leurs partitions et les fichiers de pratique. Choisis une vitesse et ouvre un lecteur. La case **Lecture en boucle** commande la répétition des WAV et MP4. Les démonstrations filmées précisent le geste à observer. Chaque fiche réunit les sources de ses appellations et de ses vidéos sous **Noms, traditions et références**, au format APA-UQAM.

Les fiches suivent le classement du catalogue, de 01 à 80. L’[index](INDEX.md) donne le numéro actuel et son ancien numéro. Par exemple, le ti-galop porte le nº 03 (ancien nº 76). Les liens historiques et les chemins de téléchargement restent valides.

Les deux affiches de 36 × 24 pouces et les deux cahiers de 80 pages suivent le même ordre. Pour les reconstruire, installe Node.js et les dépendances de mise en page avec `python -m pip install reportlab pdfrw pymupdf`, puis lance `python scripts/imprimes.py`. La commande actualise aussi l’affiche PNG à 300 ppp.

Sur le site, les 80 versions numérotées se répartissent sur 79 grilles. Les versions 02 et 03 partagent la grille `1011`. Leur carte permet de choisir la version à écouter ou à télécharger. Les gestes et les accents des cinq pas québécois figurent sous **Informations supplémentaires**.

La [visite filmée des 80 motifs](https://steveprudhomme.github.io/gnu-rythmes-euclidiens/video/film/) réunit les percussions, le konnakol, la podorythmie animée et une narration en français québécois. Le lecteur permet de choisir un chapitre et de télécharger le film complet.

Les [tutoriels de production](docs/manual/fr/manuel.md) expliquent comment refaire les pistes avec métronome, les gestes, les partitions, les cahiers, le site et le film. Chaque page des cahiers présente la capsule historique et sa référence.

[Écouter un extrait de 19 secondes de la narration anglaise](video/pilote/English-narration-preview.mp3).

## Joue ton premier rythme

1. Ouvre la [vidéo du motif 01 avec percussion](rythmes/01-E2-3/rythme-4x.mp4).
2. Compte trois pas et frappe sur **un** et **trois**.
3. Lance la [version parlée du motif 01](rythmes/01-E2-3/konnakol-4x.mp4). Dis **TA ka / TA** sur le même cycle.

![Motif 01. Deux points pleins aux pas 1 et 3, un point vide au pas 2.](rythmes/01-E2-3/graphique.png)

## Explore les ressources

Le [tableau CSV](documents/Catalogue-rythmes-euclidiens.csv) précise les variantes et les sources. Les [cahiers, affiches 24 × 36 pouces et atlas à 300 ppp](documents/) accompagnent les exercices. Le site propose douze fichiers pour chaque motif, à 60 et à 120 BPM. Les noms qui partagent la même grille renvoient au même dossier.

## Reconstruis les fichiers

La lecture demande seulement un lecteur multimédia. Pour produire les fichiers, installe Python 3.11 ou ultérieur, LilyPond 2.26.0 et FFmpeg avec libx264 et AAC. Rends les commandes accessibles dans le PATH. Les syllabes de synthèse sont incluses.

```sh
python -m pip install -r requirements.txt
python scripts/generer.py --fiche 1
python scripts/generer.py
python scripts/site.py
```

Le premier rendu écrit les deux versions dans `rythmes/01-E2-3`. La dernière commande reconstruit tout l’atlas. Pour les contrôles, ajoute ffprobe au PATH et lance `python scripts/verifier.py`. Pour les manuels, installe pdfLaTeX avec Latin Modern et lance `python scripts/manuel.py`.

## Contribue au projet

Version 0.2.0. Choisis 60 ou 120 à la noire. La récitation utilise une voix de synthèse tamoule du sud de l’Inde. Hors ligne, exécute `python -m http.server 8000 --bind 127.0.0.1` depuis le dépôt et ouvre http://127.0.0.1:8000 pour utiliser les téléchargements en un clic. Clique sur un format pour son aperçu, ou sur sa flèche pour le télécharger. Les documents historiques sont en français. Consulte le [manuel de pratique](docs/manual/fr/manuel.md), la [charte de rédaction](docs/redaction.md), les [sources](docs/sources.md), les [consignes de contribution](CONTRIBUTING.md), le [code de conduite](CODE_OF_CONDUCT.md), les [notes de version](CHANGELOG.md) et le [suivi des demandes](https://github.com/steveprudhomme/gnu-rythmes-euclidiens/issues).

Le [guide de production bilingue](docs/english-edition.md) explique comment refaire le doublage et publier les deux lecteurs.
