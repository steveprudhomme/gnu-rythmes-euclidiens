# GNU Rythmes Euclidiens

Écoute, lis et joue les 75 motifs de l’atlas. L’index relie 141 entrées à leurs partitions, graphiques et pistes de pratique. Le générateur est libre et gratuit sous [GPL-3.0-or-later](LICENSE).

[English](README.en.md) · [Chercher un rythme](INDEX.md) · [Manuel français (PDF)](docs/manual/fr/manuel.pdf)

## Joue ton premier rythme

1. Ouvre la [vidéo du motif 01 avec percussion](rythmes/01-E2-3/rythme-4x.mp4).
2. Compte trois pas et frappe sur **un** et **trois**.
3. Lance la [version parlée du motif 01](rythmes/01-E2-3/konnakol-4x.mp4). Dis **TA ka / TA** sur le même cycle.

![Motif 01. Deux points pleins aux pas 1 et 3, un point vide au pas 2.](rythmes/01-E2-3/graphique.png)

## Explore les ressources

Le [tableau CSV](documents/Catalogue-rythmes-euclidiens.csv) précise les variantes et les sources. Les [cahiers, affiches 24 × 36 pouces et atlas à 300 ppp](documents/) accompagnent les exercices. Chaque dossier numéroté contient neuf fichiers. Les noms qui partagent la même grille renvoient au même dossier.

## Reconstruis les fichiers

La lecture demande seulement un lecteur multimédia. Pour produire les fichiers, installe Python 3.11 ou ultérieur, LilyPond 2.26.0 et FFmpeg avec libx264 et AAC. Rends les commandes accessibles dans le PATH. Les syllabes de synthèse sont incluses.

```sh
python -m pip install -r requirements.txt
python scripts/generer.py --motif 1
python scripts/generer.py
```

Le premier rendu écrit neuf fichiers dans `rythmes/01-E2-3`. La dernière commande reconstruit tout l’atlas. Pour les contrôles, ajoute ffprobe au PATH et lance `python scripts/verifier.py`. Pour les manuels, installe pdfLaTeX avec Latin Modern et lance `python scripts/manuel.py`.

## Contribue au projet

Version 0.1.0. Le tempo est fixé à 120 à la noire. La voix est synthétique. Les documents historiques sont en français. Consulte le [manuel de pratique](docs/manual/fr/manuel.md), la [charte de rédaction](docs/redaction.md), les [sources](docs/sources.md), les [consignes de contribution](CONTRIBUTING.md), le [code de conduite](CODE_OF_CONDUCT.md), les [notes de version](CHANGELOG.md) et le [suivi des demandes](https://github.com/steveprudhomme/gnu-rythmes-euclidiens/issues).
