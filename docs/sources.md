# Provenance / Sources

Les sept originaux du dossier documents proviennent de l’atlas de Steve Prud’Homme. Le CSV conserve les références bibliographiques, les URL, les noms et les traditions. Les pistes et les graphiques sont générés à partir de ses grilles binaires. Le générateur emploie les cellules du cahier konnakol. Les syllabes proviennent du modèle vocal tamoul indien ta_IN-google-medium (Piper, locutrice 0). Le script scripts/voix.py utilise des phonèmes isolés. TA accentué a sa propre prise.

The seven originals in documents come from Steve Prud’Homme’s atlas. The CSV preserves bibliographic references, URLs, names and traditions. Tracks and diagrams follow its binary grids. The generator uses the cells in the konnakol workbook. The syllables use the Indian Tamil ta_IN-google-medium Piper voice (speaker 0). The scripts/voix.py generator uses isolated phonemes and a separate accented TA.

Le code de ce dépôt est distribué sous GPL-3.0-or-later. Les références externes restent attribuées à leurs auteurs. / Repository code is licensed under GPL-3.0-or-later. External references retain their original attribution.

[Catalogue et références / Catalogue and references](../documents/Catalogue-rythmes-euclidiens.csv) · [Fiche du modèle / Model card](https://huggingface.co/rhasspy/piper-voices/blob/main/ta/ta_IN/google/medium/MODEL_CARD) · [Corpus tamoul OpenSLR 65 / Tamil speech corpus (CC BY-SA 4.0)](https://openslr.org/65/)

Les six échantillons synthétisés et les pistes vocales dérivées sont diffusés sous [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). / The six synthesized samples and derived vocal tracks are provided under CC BY-SA 4.0.

Reconstruction facultative de la voix / Optional voice-bank rebuild: installer NumPy et ONNX Runtime, puis exécuter / install NumPy and ONNX Runtime, then run `python scripts/voix.py ta_IN-google-medium.onnx`. Placer la configuration .onnx.json à côté du modèle / Keep the matching .onnx.json beside the model. SHA-256 du modèle / model SHA-256: `1a2c7e0e2aa79dc5992dd4c09a49e780d6604faa71b9e2219d0ea863c760f523`.

Drapeaux / Flags: [flag-icons 7.3.2](https://github.com/lipis/flag-icons), [licence MIT](../web/flags/LICENSE). Les régions historiques et transnationales conservent leur nom. / Historical and transnational regions retain their names.

[Guide bibliographique UQAM-APA](https://style-apa.uqam.ca/) · [Bibliographie de l’atlas](https://steveprudhomme.github.io/gnu-rythmes-euclidiens/#bibliographie)
