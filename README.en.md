# GNU Rythmes Euclidiens

Listen to, read and play the atlas’s 75 patterns. The index connects 141 entries to scores, diagrams and practice tracks. The generator is free software under [GPL-3.0-or-later](LICENSE).

[Français](README.md) · [Find a rhythm](INDEX.md) · [English handbook (PDF)](docs/manual/en/manuel.pdf)

## Play your first rhythm

1. Open the [percussion video for pattern 01](rythmes/01-E2-3/rythme-4x.mp4).
2. Count three steps and clap on **one** and **three**.
3. Play the [spoken version of pattern 01](rythmes/01-E2-3/konnakol-4x.mp4). Say **TA ka / TA** over the same cycle.

![Pattern 01. Filled dots at steps 1 and 3, an open dot at step 2.](rythmes/01-E2-3/graphique.png)

## Explore the resources

The [CSV catalogue](documents/Catalogue-rythmes-euclidiens.csv) lists variants and sources. The [workbooks, 24 × 36 inch posters and 300 dpi atlas](documents/) accompany the exercises. Each numbered folder contains nine files. Names sharing one grid link to the same folder.

## Rebuild the files

Playback requires a media player. To build, install Python 3.11 or later, LilyPond 2.26.0 and FFmpeg with libx264 and AAC. Put their commands on your PATH. The synthetic syllables are included.

```sh
python -m pip install -r requirements.txt
python scripts/generer.py --motif 1
python scripts/generer.py
```

The first render writes nine files in `rythmes/01-E2-3`. The final command rebuilds the whole atlas. For checks, add ffprobe to PATH and run `python scripts/verifier.py`. For the handbooks, install pdfLaTeX with Latin Modern and run `python scripts/manuel.py`.

## Contribute

Version 0.1.0 uses a fixed tempo of 120 quarter notes per minute and synthetic speech. The original workbooks are in French. See the [practice handbook](docs/manual/en/manuel.md), [editorial guidelines](docs/redaction.md), [sources](docs/sources.md), [contributing guide](CONTRIBUTING.md), [code of conduct](CODE_OF_CONDUCT.md), [changelog](CHANGELOG.md) and [issue tracker](https://github.com/steveprudhomme/gnu-rythmes-euclidiens/issues).
