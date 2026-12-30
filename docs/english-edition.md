# Refaire l’édition anglaise / Rebuild the English edition

## Français

Depuis la racine du dépôt, prépare les dépendances du manuel de production, ainsi que Beautiful Soup 4. Termine les montages français du film et du pilote. Leurs dossiers de travail dans `build/film` et `build/pilote` contiennent les points de montage et les pistes de pratique nécessaires au doublage. Il faut Python, FFmpeg, ffprobe, LilyPond et Node.js. Sous Windows, utilise les polices décrites dans le manuel.

1. Mets à jour les traductions dans `sources/english.json`. Garde le nom original de la danse quand il sert à identifier une tradition.
2. Exécute les commandes ci-dessous dans l’ordre. Pour la narration, utilise un environnement Python avec Chatterbox Multilingual v3. Le premier lancement télécharge le modèle.
3. Ouvre le lecteur français du film, sélectionne le motif 03 et passe à **English**. Vérifie que la lecture reprend au même endroit. Écoute la narration, puis les quatre tours de percussion et la réponse en konnakol.
4. Essaie les sous-titres français et anglais sur le pilote. Le menu de téléchargement permet aussi de conserver le film et les sous-titres.

## English

Start at the repository root with the production handbook dependencies and Beautiful Soup 4. Build the French feature and pilot first. Keep the edit lists, segments and audio masters in `build/film` and `build/pilote`. Use Python, FFmpeg, ffprobe, LilyPond and Node.js. On Windows, install the fonts listed in the handbook.

1. Update the translations in `sources/english.json`. Preserve traditional dance names where they identify the practice.
2. Run the following commands in order. Run the narration step in a Python environment with Chatterbox Multilingual v3. The first run downloads the model.
3. Open pattern 03 in the French film player and select **English**. Check the playhead position, the narration and the four-cycle practice sections.
4. Select both caption languages in the pilot. Try downloading the English film and captions.

```powershell
python -m pip install beautifulsoup4
python scripts/english_media.py
python scripts/english_print.py
python scripts/english_site.py
python scripts/english_film.py prepare
python scripts/natural_voice.py --device cuda
python scripts/english_film.py film
python scripts/english_film.py pilote
python scripts/align_english.py pilote
python scripts/align_english.py film
python scripts/english_players.py
```

Si ffprobe est installé hors du PATH, passe son chemin avec `--ffprobe` aux commandes de montage. Pour changer une image ou une légende, efface le segment anglais correspondant dans le dossier de travail avant de le reconstruire.

If ffprobe is outside your PATH, pass its path with `--ffprobe` to the film builder. After changing a visual or label, remove its cached English segment from the working directory before rebuilding.

Voix anglaise / English voice — [Chatterbox Multilingual](https://github.com/resemble-ai/chatterbox). Le konnakol conserve ses syllabes dans les deux langues. Both editions use the same konnakol syllables.
