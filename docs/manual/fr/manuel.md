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

## Résoudre un problème

Si le lecteur coupe le début à chaque reprise, utilise le MP4. Les quatre cycles y sont déjà enchaînés.

Si le MIDI joue du piano, assigne la piste à une batterie General MIDI. Compare les attaques avec rythme.wav.

Pour régénérer le motif 01, installe les outils indiqués dans le README et lance python scripts/generer.py --motif 1 depuis la racine. Vérifie les fichiers dans 01-E2-3 et son sous-dossier 60-bpm.
