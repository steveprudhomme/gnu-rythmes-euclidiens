# GNU Rythmes Euclidiens

Listen to, read and play the atlas’s 80 practice cards. The index connects 146 entries to scores, diagrams and practice tracks. The generator is free software under [GPL-3.0-or-later](LICENSE).

[Open the interactive atlas](https://steveprudhomme.github.io/gnu-rythmes-euclidiens/index.en.html) · [Français](README.md) · [Find a rhythm](INDEX.md) · [English handbook (PDF)](docs/manual/en/manuel.pdf)

The [poster view](https://steveprudhomme.github.io/gnu-rythmes-euclidiens/index.en.html?vue=affiche) shows all 80 practice cards, scores and practice files on one page. Pick a tempo and open a player. The **Lecture en boucle** checkbox controls WAV and MP4 looping. Selected videos illustrate performance gestures. Each card lists the sources for its names, traditions and videos under **Noms, traditions et références** in UQAM-APA style.

Cards are numbered 01–80 in catalogue order. The [index](INDEX.md) pairs each current number with its previous catalogue number. For example, the ti-galop is now 03 (formerly 76). Historical links and download paths remain valid.

The two 36 × 24 inch posters and two 80-page workbooks follow the same order. To rebuild them, install Node.js and the layout dependencies with `python -m pip install reportlab pdfrw pymupdf`, then run `python scripts/imprimes.py`. This also updates the 300 dpi poster PNG.

The website groups the 80 numbered versions into 79 grids. Versions 02 and 03 share the `1011` grid. Choose a version on their shared card to listen or download. Open **Informations supplémentaires** for Québec footwork and accents.

[Watch the complete film](https://steveprudhomme.github.io/gnu-rythmes-euclidiens/video/film/index.en.html). All 80 chapters include Québec French narration, a score, animated rhythmic exercises and regional or historical symbols.

The [production tutorials](docs/manual/en/manuel.md) cover the practice tracks, hand gestures, scores, workbooks, website and film. Each workbook page includes the historical note and its source.

[Listen to a 19-second English narration sample](video/pilote/English-narration-preview.mp3).

## Play your first rhythm

1. Open the [percussion video for pattern 01](rythmes/01-E2-3/rythme-4x.mp4).
2. Count three steps and clap on **one** and **three**.
3. Play the [spoken version of pattern 01](rythmes/01-E2-3/konnakol-4x.mp4). Say **TA ka / TA** over the same cycle.

![Pattern 01. Filled dots at steps 1 and 3, an open dot at step 2.](rythmes/01-E2-3/graphique.png)

## Explore the resources

The [CSV catalogue](en/documents/Catalogue-rythmes-euclidiens.csv) lists variants and sources. The [workbooks, 24 × 36 inch posters and 300 dpi atlas](en/documents/) accompany the exercises. The website offers twelve files for each pattern at 60 and 120 BPM. Names sharing one grid link to the same folder.

## Rebuild the files

Playback requires a media player. To build, install Python 3.11 or later, LilyPond 2.26.0 and FFmpeg with libx264 and AAC. Put their commands on your PATH. The synthetic syllables are included.

```sh
python -m pip install -r requirements.txt
python scripts/generer.py --fiche 1
python scripts/generer.py
python scripts/site.py
```

The first render writes both versions in `rythmes/01-E2-3`. The final command rebuilds the whole atlas. For checks, add ffprobe to PATH and run `python scripts/verifier.py`. For the handbooks, install pdfLaTeX with Latin Modern and run `python scripts/manuel.py`.

## Contribute

Version 0.2.0 offers 60 and 120 quarter notes per minute and a synthetic South Indian Tamil voice. For offline use with one-click downloads, run `python -m http.server 8000 --bind 127.0.0.1` in the repository and open http://127.0.0.1:8000. Select a format to preview it or its arrow to download it. The original workbooks are in French. See the [practice handbook](docs/manual/en/manuel.md), [editorial guidelines](docs/redaction.md), [sources](docs/sources.md), [contributing guide](CONTRIBUTING.md), [code of conduct](CODE_OF_CONDUCT.md), [changelog](CHANGELOG.md) and [issue tracker](https://github.com/steveprudhomme/gnu-rythmes-euclidiens/issues).

## Rebuilding the English edition

Follow the [English production guide](docs/english-edition.md) to rebuild the print files, practice media, narration, captions and players.
