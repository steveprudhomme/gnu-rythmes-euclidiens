# Une grille, deux façons de la jouer

Le [lecteur du pilote](https://steveprudhomme.github.io/gnu-rythmes-euclidiens/video/pilote/) présente les versions 02 et 03 dans un même montage. Le film intégral prévu suivra les 80 versions sans interruption. Le pilote sert à évaluer la voix québécoise, le rythme de la visite et la lisibilité des gestes avant de poursuivre.

## Montage

Le fichier maître est `Pilote-02-03.mp4` (H.264, 1280 × 720, 24 images/s, audio AAC). Le lecteur propose les sous-titres français et la navigation par chapitre. Les repères sont aussi inscrits dans le MP4. Dans `reperes.tsv`, le début est inclus et la fin est exclusive, en images à 24 images/s. Pour isoler un passage dans un logiciel de montage, placer les points d’entrée et de sortie à ces numéros d’image. Les séquences commencent sur des images clés. Le motif 03 comprend aussi le défi et la conclusion.

`monter.py` assemble les prises de narration et les exercices dans l’ordre de `PROGRAMME`. Le mouvement et le son partagent une horloge de 24 000 échantillons/s, soit 1 000 échantillons par image. À 60 BPM, une croche occupe 12 images. À 120 BPM, elle en occupe 6. Chaque exercice contient quatre cycles. Les sous-titres de narration sont synchronisés par passage, avec une répartition approximative entre les phrases du même passage.

Sous Windows, installer Python, FFmpeg, NumPy, Pillow et PyMuPDF. Depuis la racine du dépôt, exécuter `python video/pilote/monter.py`. La piste de voix Émile est synthétisée en français québécois avec Chatterbox Multilingual, selon le réglage utilisé pour les visites d’exposition. Les prises retenues se trouvent dans `sources/prises-narration.zip`. Les illustrations utilisent les drapeaux, l’affiche et les enregistrements du projet. La récitation en konnakol provient de la banque vocale tamoule de l’atlas.

## Références

Ministère de la Culture et des Communications. (s. d.). *Podorythmie*. Répertoire du patrimoine culturel du Québec. [Notice sur les gestes et l’accent](https://www.patrimoine-culturel.gouv.qc.ca/rpcq/detail.do?id=83&methode=consulter&type=imma)

Oakes, D. (1987). *International folk dance rhythms*. The Society of Folk Dance Historians. [Tableaux de danses](https://www.sfdh.us/encyclopedia/international_folk_dance_rhythms_oakes.html)

Toussaint, G. (2005). The Euclidean algorithm generates traditional musical rhythms. Dans R. Sarhangi et R. V. Moody (dir.), *Renaissance Banff: Mathematics, music, art, culture* (p. 47–56). Bridges Conference. [Article](https://archive.bridgesmathart.org/2005/bridges2005-47.html)

Les sources et licences des drapeaux et de la voix de konnakol sont détaillées dans les [crédits de l’atlas](../../docs/sources.md).
