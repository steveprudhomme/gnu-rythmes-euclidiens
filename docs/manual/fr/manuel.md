# Manuel des rythmes euclidiens

## Jouer son premier cycle

Ouvre le dossier 01-E2-3 dans rythmes. Lance rythme-4x.mp4. Compte « un, deux, trois » quatre fois.

Frappe sur un et trois. Garde la main en l’air sur deux. À la jonction des cycles, trois et un donnent deux frappes de suite.

Lance konnakol-4x.mp4. Dis « TA ka / TA ». La barre sépare les groupes. Chaque syllabe occupe un pas.

## Pratiquer un motif du catalogue

Cherche son nom dans INDEX.md. Suis le numéro pour ouvrir son dossier. Une même grille peut porter plusieurs noms.

Ouvre graphique.png. Pars du point 1 en haut. Avance dans le sens des aiguilles d’une montre. Frappe sur chaque point plein.

Importe rythme.mid dans une piste de batterie. Choisis le canal de percussion General MIDI 10. Pour superposer le WAV, règle la noire au tempo choisi, 60 ou 120 et aligne le début des deux fichiers.

Dans l’atlas Web, cherche un nom, choisis 60 ou 120 BPM et ouvre un aperçu. La flèche télécharge le fichier. La voix tamoule accentue TA au début du groupe.

## Lire la notation et les fichiers

E(k, n) indique k frappes sur n pas. Un pas vaut une croche de 0,5 seconde à 60 BPM et de 0,25 seconde à 120 BPM. Le numéro du cahier distingue les grilles de mêmes dimensions.

Dans partition.ly, chaque note va de sa frappe à la suivante. Le PNG montre la partition gravée par LilyPond. Le fichier MIDI joue les attaques au wood-block.

Le WAV de percussion couvre un cycle. Sous le konnakol, le métronome bat à la noire. Pour un nombre impair de croches, le WAV vocal enchaîne deux cycles afin que le clic reste régulier à la reprise. Les WAV sont en PCM mono à 24 kHz. Chaque MP4 comprend quatre cycles. Le SVG reste net quand on agrandit le graphique.

Un groupe d’un pas se dit TA. Deux pas donnent TA ka, trois donnent TA ki ta et quatre donnent TA ka di mi. La majuscule marque la frappe.

## Comprendre la grille

Les 1 indiquent les frappes et les 0 indiquent les pas sans frappe. La grille 101 place deux frappes sur trois pas.

Décaler le début d’un motif change les positions numérotées. Le projet conserve la rotation et les noms du catalogue. La récitation synthétique sert à travailler les espacements.

Le tableau donne la tradition, l’interprétation et les sources pour chaque entrée. Ces exercices isolent une cellule rythmique.

## Essayer la main sur le calypso

Ouvre le motif 02. Choisis 60 BPM. À cette vitesse, le clic revient chaque seconde.

1. Ouvre Gestes de la main.
2. Place ta main droite devant toi, paume tournée vers toi, pouce à gauche.
3. Ouvre le WAV Konnakol + métronome.
4. Marque le premier TA avec la paume.
5. Sur ka, touche le petit doigt avec le pouce.
6. Reviens à la paume sur chacun des deux TA suivants.
7. Ouvre le MIDI + métronome pour entendre la différence entre la frappe et le clic.

![Paume droite face à soi. Le point sur le petit doigt indique la deuxième croche.](../../../web/mains/1.png)

Vérifie le tour : paume, petit doigt, paume, paume. La percussion joue sur 1, 3 et 4. Le clic tombe sur 1 et 3. Dans un groupe plus long, continue avec l’annulaire, puis le majeur. Cet exercice reprend le début du comptage carnatique du laghu à quatre temps et l’adapte aux croches du motif. Un geste par croche, même quand la percussion se tait.

National Council of Educational Research and Training. (s. d.). Raga and Tala. Madhurima, chap. 8, Adi Tala. https://ncert.nic.in/textbook/pdf/iemr108.pdf#page=13

## Générer un motif et ses fichiers de pratique

Depuis la racine du dépôt, utilise Python 3.11 ou plus récent, LilyPond 2.26 et FFmpeg avec libx264 et AAC. Ajoute ffprobe au PATH pour les contrôles. Les échantillons de voix sont fournis.

1. Installe les dépendances audio.

   ```text
   python -m pip install -r requirements.txt
   ```

2. Génère les partitions, le MIDI, les pistes et les animations du motif 02.

   ```text
   python scripts/generer.py --fiche 2
   ```

3. Écoute rythme-clic.wav dans rythmes/02-E3-4/60-bpm.
4. Pour refaire seulement les pistes et les gestes de ce motif, lance la génération de pratique.

   ```text
   python scripts/pratique.py --fiche 2
   ```

5. Génère les 80 motifs en retirant le filtre.

   ```text
   python scripts/generer.py
   ```

6. Vérifie les médias des deux tempos.

   ```text
   python scripts/verifier.py
   ```


Résultat : le dossier du motif contient la version à 120 BPM. Le sous-dossier 60-bpm contient la version lente. rythme-clic.mid sépare la percussion et le clic en deux pistes. Les WAV avec clic couvrent deux tours quand le nombre de croches est impair. Le MP4 fait quatre tours.

## Refaire la syllabe ka

Cette procédure remplace sources/voix/ka.wav. Depuis la racine du dépôt, place le modèle Piper ta_IN-google-medium.onnx et son fichier ta_IN-google-medium.onnx.json dans build/voix.

1. Installe le moteur vocal.

   ```text
   python -m pip install onnxruntime
   ```

2. Rends uniquement la syllabe ka.

   ```text
   python scripts/voix.py build/voix/ta_IN-google-medium.onnx --syllable ka
   ```

3. Écoute sources/voix/ka.wav.
4. Remixe le motif 02 aux deux tempos.

   ```text
   python scripts/pratique.py --fiche 2
   ```


Écoute la deuxième croche du calypso à 60 BPM. Tu dois entendre ka entre le premier TA et le suivant. Si le modèle ne charge pas, vérifie que le fichier JSON porte le nom complet du modèle suivi de .json. Pour appliquer le timbre aux 80 motifs, relance scripts/pratique.py sans filtre, puis reconstruis le film.

## Produire les cahiers, les affiches et le site

Utilise les motifs générés, Node.js et LilyPond. Les capsules et leurs références se trouvent dans video/film/histoire.json et video/film/references-histoire.json.

1. Installe les outils de mise en page.

   ```text
   python -m pip install reportlab pdfrw pymupdf
   ```

2. Produis les deux cahiers, les deux affiches et l’affiche PNG.

   ```text
   python scripts/imprimes.py
   ```

3. Reconstruis le catalogue Web, le CSV et le fichier LilyPond complet.

   ```text
   python scripts/site.py
   ```

4. Démarre le serveur local.

   ```text
   python -m http.server 8000 --bind 127.0.0.1
   ```

5. Ouvre http://127.0.0.1:8000 dans ton navigateur.

Résultat : dans chaque cahier, la page 2 présente le calypso avec sa capsule, la référence historique cliquable et sa séquence de main. La page 3 présente le ti-galop. Sur la carte commune 02 / 03 du site, change de version pour comparer les fichiers.

## Monter le film et publier les manuels

Sous Windows, prépare le catalogue et les cahiers avant le film. Installe les polices Georgia et Segoe UI. Le montage utilise les prises de narration déjà archivées dans video/film. Installe pdfLaTeX avec Latin Modern pour produire les manuels.

1. Assemble le film continu.

   ```text
   python video/film/assembler.py
   ```

2. Copie le MP4 dans le dossier du lecteur avec PowerShell.

   ```text
   Copy-Item build/film/Atlas-rythmique-80.mp4 video/film/ -Force
   ```

3. Génère le lecteur et sa transcription.

   ```text
   python video/film/lecteur.py
   ```

4. Ouvre le film sur le serveur local et sélectionne le motif 03.
5. Génère les manuels à partir des cartes DITA.

   ```text
   python scripts/manuel.py
   ```


Résultat : dans le film, le clic accompagne les pieds à 60 BPM, puis la voix à 120 BPM. Le doigt actif suit chaque croche. Dans docs/manual/fr et docs/manual/en, ouvre manuel.pdf puis retrouve le même tutoriel dans manuel.md.

## Doubler le film et le pilote en anglais

Depuis la racine du dépôt, prépare les films français et conserve leurs dossiers de montage dans build/film et build/pilote. Installe Beautiful Soup 4 et les outils de production du chapitre précédent. Installe Chatterbox Multilingual avec le modèle v3 dans un environnement Python dédié. Le moteur utilise sa voix intégrée et récite ensemble les phrases d’une même intervention.

1. Prépare les sous-titres et la liste des répliques anglaises.

   ```text
   python scripts/english_film.py prepare
   ```

2. Dans l’environnement Chatterbox, génère les prises. Pour utiliser le processeur, remplace cuda par cpu.

   ```text
   python scripts/natural_voice.py --device cuda
   ```

3. Assemble le film anglais.

   ```text
   python scripts/english_film.py film
   ```

4. Assemble le pilote anglais.

   ```text
   python scripts/english_film.py pilote
   ```

5. Recalibre les sous-titres du pilote avec faster-whisper.

   ```text
   python scripts/align_english.py pilote
   ```

6. Recalibre les sous-titres du film.

   ```text
   python scripts/align_english.py film
   ```

7. Reconstruis les lecteurs dans les deux langues.

   ```text
   python scripts/english_players.py
   ```


Vérifie le résultat en ouvrant le motif 03 dans le film français. Choisis English. Le lecteur anglais reprend au même endroit et propose les sous-titres anglais et français. Si ffprobe est absent du PATH, indique son chemin avec --ffprobe à la commande de montage.

## Résoudre un problème

Si le lecteur coupe le début à chaque reprise, utilise le MP4. Les quatre cycles y sont déjà enchaînés.

Si le MIDI joue du piano, assigne la piste à une batterie General MIDI. Compare les attaques avec rythme.wav.

Pour régénérer le motif 01, installe les outils indiqués dans le README et lance python scripts/generer.py --motif 1 depuis la racine. Vérifie les fichiers dans 01-E2-3 et son sous-dossier 60-bpm.

Si tu entends seulement la percussion, ouvre rythme-clic.wav. À 60 BPM, compte une seconde entre deux clics. Pour une grille impaire, laisse jouer les deux tours du WAV avant de recommencer.
