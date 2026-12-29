# Contribuer / Contributing

Ouvre un ticket avec le numéro du motif, sa grille et une source pour toute attribution. Pour une correction sonore, précise le pas et le fichier. Vérifie le rendu avant de proposer une modification. Mets à jour les deux langues ensemble.

Open an issue with the pattern number, grid and a source for any attribution. For an audio correction, identify the step and file. Verify the render before submitting changes. Update both languages together.

Les sources du catalogue sont `sources/repertoire-euclidien.csv` et `sources/podorythmie.json`. La construction du site actualise les deux exports de `documents/` et leurs aperçus. / Edit the two catalogue sources in `sources/`. The site build refreshes the CSV and LilyPond downloads and their previews.

```sh
python scripts/generer.py
python scripts/site.py
python scripts/verifier.py
```

[Charte éditoriale / Editorial guidelines](docs/redaction.md)
