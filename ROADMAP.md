# Feuille de route / Roadmap

**État au 1ᵉʳ janvier 2027 · Status on January 1, 2027** — version **0.6.1**. Cette feuille suit les livrables et leurs essais. Le [journal des versions](CHANGELOG.md) conserve l’historique. / This roadmap tracks deliverables and their checks. The [changelog](CHANGELOG.md) records release history.

**Responsable / Owner** — Steve Prud’Homme assure le suivi des jalons et accepte les résultats. Pour les essais pédagogiques, la personne qui essaie l’exercice consigne son résultat avec lui. / Steve Prud’Homme tracks each milestone and accepts the results. For learning trials, the learner and the maintainer record the outcome together. [Responsabilités / Responsibilities](MAINTAINERS.md)

## Livré et vérifié / Delivered and checked

- [x] **Catalogue.** Les 80 motifs comprennent cinq exercices de podorythmie québécoise, classés selon leurs caractéristiques. Le calypso (02) et le ti-galop de reel (03) partagent une grille et conservent leurs interprétations. Les anciens liens fonctionnent. / The 80 patterns include five Québec foot-percussion exercises in catalogue order. Calypso (02) and ti-galop de reel (03) share a grid and retain their own interpretations. Legacy links work. [Index](INDEX.md)
- [x] **Atlas Web.** La fiche et la vue affiche donnent accès aux aperçus, aux boucles et aux téléchargements. Les traditions ont leurs références et leurs repères géographiques ou historiques. Des vidéos illustrent le geste lorsqu’un exemple a été sélectionné. / The card and poster views offer previews, loops and downloads. Traditions have their own references and geographical or historical markers. Selected performance videos demonstrate the movements. [Français](index.html) · [English](index.en.html)
- [x] **Imprimés et sources / Print and source files.** Deux cahiers de 80 pages, deux affiches, le tableau CSV et la partition LilyPond complète suivent la numérotation du catalogue dans les deux langues. Chaque page de cahier présente la capsule historique et sa référence APA-UQAM. / Two 80-page workbooks, two posters, the CSV and the complete LilyPond score follow catalogue numbering in both languages. Each workbook page includes its historical note and APA-UQAM reference. [Français](documents/) · [English](en/documents/)
- [x] **Pratique à 60 et 120 BPM / Practice at 60 and 120 BPM.** Les 80 motifs ont leurs partitions, graphiques, MIDI, WAV et animations de quatre cycles. Le clic à la noire est renforcé dans le konnakol. Les versions avec clic conservent la pulsation à la reprise des cycles impairs. / All 80 patterns have scores, diagrams, MIDI, WAV and four-cycle animations. The konnakol mix has a stronger quarter-note click. Click tracks preserve the pulse when an odd cycle repeats. [Contrôle des médias / Media checks](scripts/verifier.py)
- [x] **Gestes / Gestures.** Le schéma et la légende indiquent le doigt actif. Les animations montrent le geste à chaque croche. Le manuel explique l’adaptation du comptage carnatique. / The diagram and key identify the active finger. The animations show the gesture on each eighth note. The handbook explains the adaptation of Carnatic counting. [Motif 02](rythmes/02-E3-4/gestes.svg) · [Sources](docs/sources.md)
- [x] **Pilote et film / Pilot and feature.** Le pilote 02–03 et le film continu présentent le cercle, la portée, les syllabes et les pieds. Le film comprend une introduction et 80 chapitres, avec métronome pendant les exercices. Les deux narrations et les sous-titres sont livrés. La voix anglaise du pilote a reçu un retour favorable, puis a été appliquée au film complet. / The 02–03 pilot and the continuous feature connect the circle, staff, syllables and footwork. The feature has an introduction and 80 chapters, with a click during practice. Both narrations and caption languages are available. The English pilot voice received positive feedback and was used throughout the feature. [Pilote / Pilot](video/pilote/) · [Film](video/film/) · [Points de montage / Edit points](video/film/chapitres.tsv)
- [x] **Tutoriels / Tutorials.** Les deux cartes DITA alimentent les manuels Markdown et PDF. Ils couvrent la pratique, la génération des fichiers, les imprimés, le site, le montage et le doublage. / Both DITA maps feed the Markdown and PDF handbooks. They cover practice, file generation, print editions, the site, editing and dubbing. [Français](docs/manual/fr/manuel.md) · [English](docs/manual/en/manuel.md)
- [x] **Publication Web / Web publication.** GitHub Pages a déployé la version 0.6.1. Les deux pages d’accueil et le lecteur anglais répondaient lors de la revue. / GitHub Pages deployed version 0.6.1. Both home pages and the English player responded during review. [Déploiement vérifié / Verified deployment](https://github.com/steveprudhomme/gnu-rythmes-euclidiens/actions/runs/52843045702)

## Prochains jalons, par priorité / Next milestones, in priority order

### 1. Corriger l’affichage mobile / Fix the mobile layout

- [ ] Reproduire le débordement de la fiche à **375 × 800 px**, repérer l’élément trop large, corriger la mise en page et relancer le test dans les deux langues. **Livrable et recette** — une correction accompagnée d’une exécution réussie de `python tests/test_site.py`. La page tient dans la largeur de l’écran et les commandes restent accessibles. Le dernier contrôle de la 0.6.1 a réussi pour les médias et la reconstruction du catalogue, puis a échoué au contrôle de largeur.

  Reproduce the card overflow at **375 × 800 px**, identify the oversized element, fix the layout and run the test in both languages. **Deliverable and acceptance** — a layout fix and a passing `python tests/test_site.py` run. The page fits the screen and the controls remain accessible. The 0.6.1 run passed the media and catalogue rebuild checks, then failed the width check. [Test](tests/test_site.py) · [Résultat / Run](https://github.com/steveprudhomme/gnu-rythmes-euclidiens/actions/runs/52843046875)

### 2. Valider le mix à l’écoute / Test the mix by ear

- [ ] Écouter le motif 02, puis le motif 01 (cycle impair), à **60 et 120 BPM**, au casque et sur haut-parleurs. Comparer percussion et konnakol. Écouter aussi un motif contenant *ki* et *mi*. **Livrable et recette** — consigner motif, tempo, appareil et résultat. On distingue les syllabes et les frappes tout en suivant le clic à travers la reprise. Documenter et réessayer toute correction.

  Listen to pattern 02, then pattern 01 (odd cycle), at **60 and 120 BPM** on headphones and speakers. Compare percussion and konnakol. Also listen to a pattern containing *ki* and *mi*. **Deliverable and acceptance** — record the pattern, tempo, device and outcome. The listener can distinguish syllables and strokes while following the click across the loop boundary. Record and retest any correction. [Motif 01 / Pattern 01](rythmes/01-E2-3/)

### 3. Essayer le tutoriel avec une personne débutante / Observe a first-time learner

- [ ] Faire essayer le motif 02 à **60 BPM** avec le tutoriel. Demander à la personne de repérer la paume et l’auriculaire, de frapper sur **1, 3 et 4**, puis de passer à la version 03. **Livrable et recette** — noter la langue, les étapes réussies sans aide et les hésitations. Corriger les consignes difficiles et les faire réessayer. Documenter les essais réalisés dans chaque langue.

  Have a first-time learner use the tutorial with pattern 02 at **60 BPM**. Ask them to identify the palm and little finger, strike on **1, 3 and 4**, then switch to version 03. **Deliverable and acceptance** — record the language, steps completed independently and sticking points. Revise unclear instructions and try them again. Document the trials conducted in each language. [FR](docs/dita/fr/main.dita) · [EN](docs/dita/en/main.dita)

### 4. Compléter la documentation de diffusion / Complete the release documentation

- [ ] Ajouter l’édition HTML des manuels depuis les mêmes cartes DITA et un glossaire bilingue. **Recette** — depuis une copie propre, `python scripts/manuel.py` produit les éditions HTML et PDF. Retrouver l’exercice 02 avec les mêmes commandes et résultats en français et en anglais.

  Add HTML handbooks from the same DITA maps and a bilingual glossary. **Acceptance** — from a clean checkout, `python scripts/manuel.py` builds the HTML and PDF editions. Find exercise 02 with matching commands and results in French and English. [Générateur / Builder](scripts/manuel.py) · [Charte / Editorial guidelines](docs/redaction.md)
- [ ] Rassembler les crédits et les conditions d’utilisation des voix, polices, images et données. Vérifier les prérequis d’installation sur Windows 11 et préparer une publication GitHub étiquetée. **Recette** — relier les avis d’attribution, la procédure testée, les PDF et l’archive au même numéro dans `VERSION` et le journal des versions.

  Collect credits and use terms for voices, fonts, images and data. Verify installation prerequisites on Windows 11 and prepare a tagged GitHub release. **Acceptance** — link attribution notices, tested instructions, PDFs and archive to the same version in `VERSION` and the changelog. [Sources](docs/sources.md) · [Version](VERSION)

## Après ces jalons / After these milestones

- [ ] **Extraits par chapitre / Individual chapter clips.** Si une édition séparée est demandée, utiliser le sommaire horodaté pour exporter d’abord le motif 03. Vérifier son début, sa fin, sa voix et ses sous-titres avant une exportation en série. / If separate clips are requested, use the chapter times to export pattern 03 first. Check its start, end, narration and captions before a batch export. [Repères / Chapter times](video/film/chapitres.tsv)

Pour proposer une autre tradition, fournir son appellation, la grille, le point de départ du cycle et une source propre à cette interprétation. / To propose another tradition, provide its name, grid, cycle starting point and a source for that interpretation. [Contribution / Contributing](CONTRIBUTING.md)
