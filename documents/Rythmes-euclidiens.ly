\version "2.26.0"
% Atlas rythmique · un pas correspond à une croche.
% Compiler avec : lilypond Rythmes-euclidiens.ly
% Chaque livre produit une partition portant le numéro actuel du catalogue.
% Podorythmie : D = pied droit entier, Dp = pointe droite, Dt = talon droit,
% G = pied gauche et -> = accent. Les notes durent jusqu’à la frappe suivante.
#(set-global-staff-size 16)
\header { tagline = ##f }
\paper { indent = 0\mm ragged-right = ##t print-page-number = ##f }

% 01 — Al Táer, Coros de clave, Cueca, Swing tumbao
\book {
  \bookOutputSuffix "01"
  \header { title = "01 · Al Táer" subtitle = "Main : PA / P" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 3/8 \autoBeamOff c'4 c'8 \bar "|." }
  \layout { }
}
}

% 02 — Calypso, Chorée trochoïde, Cumbia, Khalif-e-saghil, Rumba — pas de danse
\book {
  \bookOutputSuffix "02"
  \header { title = "02 · Calypso" subtitle = "Main : PA / P / P" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 4/8 \autoBeamOff c'4 c'8 c'8 \bar "|." }
  \layout { }
}
}

% 03 — Ti-galop de reel
\book {
  \bookOutputSuffix "03"
  \header { title = "03 · Ti-galop de reel" subtitle = "Main : PA / P / P" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 2/4 \autoBeamOff c'4->^"D" c'8^"Dp" c'8^"G" \bar "|." }
  \layout { }
}
}

% 04 — Tic-et-tac
\book {
  \bookOutputSuffix "04"
  \header { title = "04 · Tic-et-tac" subtitle = "Main : P / P / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 2/4 \autoBeamOff c'8^"Dp" c'8^"G" c'4->^"Dt" \bar "|." }
  \layout { }
}
}

% 05 — Double galop
\book {
  \bookOutputSuffix "05"
  \header { title = "05 · Double galop" subtitle = "Main : P / P / P / P" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 2/4 \autoBeamOff c'8->^"D" c'8^"G" c'8^"Dp" c'8^"G" \bar "|." }
  \layout { }
}
}

% 06 — Khafif-e-ramal, Makedonka, Pajduško Horo, Rustemul, Tisra Rupaka
\book {
  \bookOutputSuffix "06"
  \header { title = "06 · Khafif-e-ramal" subtitle = "Main : PA / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 5/8 \autoBeamOff c'4 c'4. \bar "|." }
  \layout { }
}
}

% 07 — Danse populaire en cinq pas, Khafif-e-ramal
\book {
  \bookOutputSuffix "07"
  \header { title = "07 · Danse populaire en cinq pas" subtitle = "Main : PA / P / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 5/8 \autoBeamOff c'4 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 08 — Zagorisio
\book {
  \bookOutputSuffix "08"
  \header { title = "08 · Zagorisio" subtitle = "Main : P / P / P / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 5/8 \autoBeamOff c'8 c'8 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 09 — Brâl pe Șase
\book {
  \bookOutputSuffix "09"
  \header { title = "09 · Brâl pe Șase" subtitle = "Main : PAR / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 6/8 \autoBeamOff c'4. c'4. \bar "|." }
  \layout { }
}
}

% 10 — Pas ternaire en 6/8
\book {
  \bookOutputSuffix "10"
  \header { title = "10 · Pas ternaire en 6/8" subtitle = "Main : PA / P / PA / P" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 6/8 \autoBeamOff c'4->^"D" c'8^"G" c'4->^"D" c'8^"G" \bar "|." }
  \layout { }
}
}

% 11 — Pas de valse en 3/4
\book {
  \bookOutputSuffix "11"
  \header { title = "11 · Pas de valse en 3/4" subtitle = "Main : PA / PA / P / P" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 3/4 \autoBeamOff c'4->^"D" c'4^"D" c'8^"D" c'8^"G" \bar "|." }
  \layout { }
}
}

% 12 — Al Medēmi, York-Samai
\book {
  \bookOutputSuffix "12"
  \header { title = "12 · Al Medēmi" subtitle = "Main : P / P / P / P / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 6/8 \autoBeamOff c'8 c'8 c'8 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 13 — Kostursko Oro
\book {
  \bookOutputSuffix "13"
  \header { title = "13 · Kostursko Oro" subtitle = "Main : PAR / PARM" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 7/8 \autoBeamOff c'4. c'2 \bar "|." }
  \layout { }
}
}

% 14 — Baba Djurdja, Laz Bar, Mikri Eleni, Râčenica, Tik
\book {
  \bookOutputSuffix "14"
  \header { title = "14 · Baba Djurdja" subtitle = "Main : PA / PA / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 7/8 \autoBeamOff c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 15 — Četvorno, Kalamatianos, Lesnoto Oro, Muzhka Ruchenitsa, Tisra Triputa
\book {
  \bookOutputSuffix "15"
  \header { title = "15 · Četvorno" subtitle = "Main : PAR / PA / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 7/8 \autoBeamOff c'4. c'4 c'4 \bar "|." }
  \layout { }
}
}

% 16 — Eleno Mome, Memede
\book {
  \bookOutputSuffix "16"
  \header { title = "16 · Eleno Mome" subtitle = "Main : PA / PA / P / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 7/8 \autoBeamOff c'4 c'4 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 17 — Karamfil
\book {
  \bookOutputSuffix "17"
  \header { title = "17 · Karamfil" subtitle = "Main : PA / P / PA / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 7/8 \autoBeamOff c'4 c'8 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 18 — Râčenica
\book {
  \bookOutputSuffix "18"
  \header { title = "18 · Râčenica" subtitle = "Main : PA / PA / PA / P" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 7/8 \autoBeamOff c'4 c'4 c'4 c'8 \bar "|." }
  \layout { }
}
}

% 19 — Al Noht, Nawakhāt
\book {
  \bookOutputSuffix "19"
  \header { title = "19 · Al Noht" subtitle = "Main : PA / P / PA / P / P" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 7/8 \autoBeamOff c'4 c'8 c'4 c'8 c'8 \bar "|." }
  \layout { }
}
}

% 20 — Póntakos
\book {
  \bookOutputSuffix "20"
  \header { title = "20 · Póntakos" subtitle = "Main : PA / P / P / P / P / P" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 7/8 \autoBeamOff c'4 c'8 c'8 c'8 c'8 c'8 \bar "|." }
  \layout { }
}
}

% 21 — Beratis, Dospatsko Horo, Katerino Mome, Tisra Matya
\book {
  \bookOutputSuffix "21"
  \header { title = "21 · Beratis" subtitle = "Main : PAR / PA / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 8/8 \autoBeamOff c'4. c'4 c'4. \bar "|." }
  \layout { }
}
}

% 22 — Čoček, Malfouf, Sohu, Tresillo
\book {
  \bookOutputSuffix "22"
  \header { title = "22 · Čoček" subtitle = "Main : PAR / PAR / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 8/8 \autoBeamOff c'4. c'4. c'4 \bar "|." }
  \layout { }
}
}

% 23 — Adzogbo, Al-saghil-al-sani, Maqsum, Tango espagnol, Timini
\book {
  \bookOutputSuffix "23"
  \header { title = "23 · Adzogbo" subtitle = "Main : P / PA / P / PA / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 8/8 \autoBeamOff c'8 c'4 c'8 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 24 — Cinquillo, Învîrtita, Nong P’yon
\book {
  \bookOutputSuffix "24"
  \header { title = "24 · Cinquillo" subtitle = "Main : PA / P / PA / P / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 8/8 \autoBeamOff c'4 c'8 c'4 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 25 — Kromanti
\book {
  \bookOutputSuffix "25"
  \header { title = "25 · Kromanti" subtitle = "Main : P / PA / PA / P / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 8/8 \autoBeamOff c'8 c'4 c'4 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 26 — Müsemmen
\book {
  \bookOutputSuffix "26"
  \header { title = "26 · Müsemmen" subtitle = "Main : PA / P / PA / PA / P" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 8/8 \autoBeamOff c'4 c'8 c'4 c'4 c'8 \bar "|." }
  \layout { }
}
}

% 27 — Accompagnement touareg au bendir
\book {
  \bookOutputSuffix "27"
  \header { title = "27 · Accompagnement touareg au bendir" subtitle = "Main : PA / P / P / P / P / P / P" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 8/8 \autoBeamOff c'4 c'8 c'8 c'8 c'8 c'8 c'8 \bar "|." }
  \layout { }
}
}

% 28 — Aksak, Dajčovo Horo, Devetorka, Karsilamas, Niška Banja
\book {
  \bookOutputSuffix "28"
  \header { title = "28 · Aksak" subtitle = "Main : PA / PA / PA / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 9/8 \autoBeamOff c'4 c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 29 — Čučuk
\book {
  \bookOutputSuffix "29"
  \header { title = "29 · Čučuk" subtitle = "Main : PAR / PA / PA / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 9/8 \autoBeamOff c'4. c'4 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 30 — Devojče Devojče, Fatiše Kolo, Grûnčarsko
\book {
  \bookOutputSuffix "30"
  \header { title = "30 · Devojče Devojče" subtitle = "Main : PA / PAR / PA / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 9/8 \autoBeamOff c'4 c'4. c'4 c'4 \bar "|." }
  \layout { }
}
}

% 31 — Acano Mlada Nevesto
\book {
  \bookOutputSuffix "31"
  \header { title = "31 · Acano Mlada Nevesto" subtitle = "Main : PA / P / PA / PA / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 9/8 \autoBeamOff c'4 c'8 c'4 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 32 — Aqsaa-Samai, Dajčovo Horo
\book {
  \bookOutputSuffix "32"
  \header { title = "32 · Aqsaa-Samai" subtitle = "Main : PA / PA / PA / PA / P" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 9/8 \autoBeamOff c'4 c'4 c'4 c'4 c'8 \bar "|." }
  \layout { }
}
}

% 33 — Danse populaire en neuf pas, Devetorka, Motif de tambour venda, Samai aktsak, Sigaktistos, Tamzara, Tetovsko Oro
\book {
  \bookOutputSuffix "33"
  \header { title = "33 · Danse populaire en neuf pas" subtitle = "Main : PA / PA / PA / P / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 9/8 \autoBeamOff c'4 c'4 c'4 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 34 — Nawahhid
\book {
  \bookOutputSuffix "34"
  \header { title = "34 · Nawahhid" subtitle = "Main : PA / PA / P / PA / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 9/8 \autoBeamOff c'4 c'4 c'8 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 35 — Bazaragana
\book {
  \bookOutputSuffix "35"
  \header { title = "35 · Bazaragana" subtitle = "Main : PA / P / P / PA / P / P / P" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 9/8 \autoBeamOff c'4 c'8 c'8 c'4 c'8 c'8 c'8 \bar "|." }
  \layout { }
}
}

% 36 — Lenk fahte
\book {
  \bookOutputSuffix "36"
  \header { title = "36 · Lenk fahte" subtitle = "Main : PA / P / PA / P / PA / P / P" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 10/8 \autoBeamOff c'4 c'8 c'4 c'8 c'4 c'8 c'8 \bar "|." }
  \layout { }
}
}

% 37 — Daasa al kbiri
\book {
  \bookOutputSuffix "37"
  \header { title = "37 · Daasa al kbiri" subtitle = "Main : PA / PAR / PAR / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 11/8 \autoBeamOff c'4 c'4. c'4. c'4. \bar "|." }
  \layout { }
}
}

% 38 — Motif serbe en onze pas, Tisra Dhruva
\book {
  \bookOutputSuffix "38"
  \header { title = "38 · Motif serbe en onze pas" subtitle = "Main : PAR / PA / PAR / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 11/8 \autoBeamOff c'4. c'4 c'4. c'4. \bar "|." }
  \layout { }
}
}

% 39 — Gankino Horo, Kaladzijisko Oro, Kopanitsa
\book {
  \bookOutputSuffix "39"
  \header { title = "39 · Gankino Horo" subtitle = "Main : PA / PA / PAR / PA / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 11/8 \autoBeamOff c'4 c'4 c'4. c'4 c'4 \bar "|." }
  \layout { }
}
}

% 40 — Ovčepolsko Oro, Petrunino
\book {
  \bookOutputSuffix "40"
  \header { title = "40 · Ovčepolsko Oro" subtitle = "Main : PAR / PA / PA / PA / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 11/8 \autoBeamOff c'4. c'4 c'4 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 41 — Savārī tāla
\book {
  \bookOutputSuffix "41"
  \header { title = "41 · Savārī tāla" subtitle = "Main : PA / PA / PA / PA / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 11/8 \autoBeamOff c'4 c'4 c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 42 — Neda Voda Nalivala
\book {
  \bookOutputSuffix "42"
  \header { title = "42 · Neda Voda Nalivala" subtitle = "Main : PA / PA / PA / PA / P / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 11/8 \autoBeamOff c'4 c'4 c'4 c'4 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 43 — Fandango
\book {
  \bookOutputSuffix "43"
  \header { title = "43 · Fandango" subtitle = "Main : PAR / PAR / PAR / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 12/8 \autoBeamOff c'4. c'4. c'4. c'4. \bar "|." }
  \layout { }
}
}

% 44 — Al Kudám, Salve
\book {
  \bookOutputSuffix "44"
  \header { title = "44 · Al Kudám" subtitle = "Main : PA / PAR / PA / PAR / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 12/8 \autoBeamOff c'4 c'4. c'4 c'4. c'4 \bar "|." }
  \layout { }
}
}

% 45 — Beranče, Ibraim Odža Oro, Kutsano, Levenditikos, Motif de cloche bemba, Pušteno
\book {
  \bookOutputSuffix "45"
  \header { title = "45 · Beranče" subtitle = "Main : PAR / PA / PA / PAR / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 12/8 \autoBeamOff c'4. c'4 c'4 c'4. c'4 \bar "|." }
  \layout { }
}
}

% 46 — Chakacha, Columbia
\book {
  \bookOutputSuffix "46"
  \header { title = "46 · Chakacha" subtitle = "Main : PA / PAR / PA / PA / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 12/8 \autoBeamOff c'4 c'4. c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 47 — Dolgoto Oro, Fume Fume
\book {
  \bookOutputSuffix "47"
  \header { title = "47 · Dolgoto Oro" subtitle = "Main : PA / PA / PAR / PA / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 12/8 \autoBeamOff c'4 c'4 c'4. c'4 c'4. \bar "|." }
  \layout { }
}
}

% 48 — Frappement de mains venda, Motif aka en douze pas
\book {
  \bookOutputSuffix "48"
  \header { title = "48 · Frappement de mains venda" subtitle = "Main : PAR / PA / PAR / PA / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 12/8 \autoBeamOff c'4. c'4 c'4. c'4 c'4 \bar "|." }
  \layout { }
}
}

% 49 — Bembé, Mpre
\book {
  \bookOutputSuffix "49"
  \header { title = "49 · Bembé" subtitle = "Main : PA / P / PA / PA / P / PA / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 12/8 \autoBeamOff c'4 c'8 c'4 c'4 c'8 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 50 — Motif babenzélé, Motif de cloche yoruba, Motif mendé
\book {
  \bookOutputSuffix "50"
  \header { title = "50 · Motif babenzélé" subtitle = "Main : PA / PA / P / PA / PA / P / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 12/8 \autoBeamOff c'4 c'4 c'8 c'4 c'4 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 51 — Sōt sīlām
\book {
  \bookOutputSuffix "51"
  \header { title = "51 · Sōt sīlām" subtitle = "Main : P / P / P / P / P / P / P / P / P / PA / P" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 12/8 \autoBeamOff c'8 c'8 c'8 c'8 c'8 c'8 c'8 c'8 c'8 c'4 c'8 \bar "|." }
  \layout { }
}
}

% 52 — Motif macédonien en treize pas
\book {
  \bookOutputSuffix "52"
  \header { title = "52 · Motif macédonien en treize pas" subtitle = "Main : PAR / PA / PAR / PA / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 13/8 \autoBeamOff c'4. c'4 c'4. c'4 c'4. \bar "|." }
  \layout { }
}
}

% 53 — Motif macédonien en treize pas
\book {
  \bookOutputSuffix "53"
  \header { title = "53 · Motif macédonien en treize pas" subtitle = "Main : PA / PAR / PAR / PA / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 13/8 \autoBeamOff c'4 c'4. c'4. c'4 c'4. \bar "|." }
  \layout { }
}
}

% 54 — Elenino Horo
\book {
  \bookOutputSuffix "54"
  \header { title = "54 · Elenino Horo" subtitle = "Main : PAR / PA / PA / PA / PA / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 13/8 \autoBeamOff c'4. c'4 c'4 c'4 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 55 — Krivo Plovdivsko Horo, Postupano Oro
\book {
  \bookOutputSuffix "55"
  \header { title = "55 · Krivo Plovdivsko Horo" subtitle = "Main : PA / PA / PA / PAR / PA / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 13/8 \autoBeamOff c'4 c'4 c'4 c'4. c'4 c'4 \bar "|." }
  \layout { }
}
}

% 56 — Mama Cone pita, Petrunino
\book {
  \bookOutputSuffix "56"
  \header { title = "56 · Mama Cone pita" subtitle = "Main : PA / PA / PA / PA / PA / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 13/8 \autoBeamOff c'4 c'4 c'4 c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 57 — Tsofyan
\book {
  \bookOutputSuffix "57"
  \header { title = "57 · Tsofyan" subtitle = "Main : P / PA / P / PA / P / PA / P / PA / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 14/8 \autoBeamOff c'8 c'4 c'8 c'4 c'8 c'4 c'8 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 58 — Pañcam savārī tāl
\book {
  \bookOutputSuffix "58"
  \header { title = "58 · Pañcam savārī tāl" subtitle = "Main : PARM / PARM / PARM / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 15/8 \autoBeamOff c'2 c'2 c'2 c'4. \bar "|." }
  \layout { }
}
}

% 59 — Bučimiš
\book {
  \bookOutputSuffix "59"
  \header { title = "59 · Bučimiš" subtitle = "Main : PA / PA / PA / PA / PAR / PA / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 15/8 \autoBeamOff c'4 c'4 c'4 c'4 c'4. c'4 c'4 \bar "|." }
  \layout { }
}
}

% 60 — Canadian Barn Dance
\book {
  \bookOutputSuffix "60"
  \header { title = "60 · Canadian Barn Dance" subtitle = "Main : PARM / PARM / PARM / PARM" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 16/8 \autoBeamOff c'2 c'2 c'2 c'2 \bar "|." }
  \layout { }
}
}

% 61 — Bossa nova
\book {
  \bookOutputSuffix "61"
  \header { title = "61 · Bossa nova" subtitle = "Main : PAR / PAR / PARM / PAR / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 16/8 \autoBeamOff c'4. c'4. c'2 c'4. c'4. \bar "|." }
  \layout { }
}
}

% 62 — Bossa nova
\book {
  \bookOutputSuffix "62"
  \header { title = "62 · Bossa nova" subtitle = "Main : PAR / PAR / PAR / PARM / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 16/8 \autoBeamOff c'4. c'4. c'4. c'2 c'4. \bar "|." }
  \layout { }
}
}

% 63 — Frappement de mains ghanéen
\book {
  \bookOutputSuffix "63"
  \header { title = "63 · Frappement de mains ghanéen" subtitle = "Main : PA / PA / PA / PAR / PA / PA / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 16/8 \autoBeamOff c'4 c'4 c'4 c'4. c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 64 — Motif à sept frappes en seize pas
\book {
  \bookOutputSuffix "64"
  \header { title = "64 · Motif à sept frappes en seize pas" subtitle = "Main : PA / PA / PAR / PA / PA / PA / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 16/8 \autoBeamOff c'4 c'4 c'4. c'4 c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 65 — Samba
\book {
  \bookOutputSuffix "65"
  \header { title = "65 · Samba" subtitle = "Main : PA / PAR / PA / PA / PAR / PA / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 16/8 \autoBeamOff c'4 c'4. c'4 c'4 c'4. c'4 c'4 \bar "|." }
  \layout { }
}
}

% 66 — Cloche luba
\book {
  \bookOutputSuffix "66"
  \header { title = "66 · Cloche luba" subtitle = "Main : P / PA / PA / PA / P / PA / PA / PA / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 16/8 \autoBeamOff c'8 c'4 c'4 c'4 c'8 c'4 c'4 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 67 — Cloche ngbaka-maibo
\book {
  \bookOutputSuffix "67"
  \header { title = "67 · Cloche ngbaka-maibo" subtitle = "Main : PA / PA / PA / P / PA / PA / PA / P / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 16/8 \autoBeamOff c'4 c'4 c'4 c'8 c'4 c'4 c'4 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 68 — Samba
\book {
  \bookOutputSuffix "68"
  \header { title = "68 · Samba" subtitle = "Main : PA / PA / P / PA / PA / PA / PA / P / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 16/8 \autoBeamOff c'4 c'4 c'8 c'4 c'4 c'4 c'4 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 69 — Motif macédonien en dix-sept pas
\book {
  \bookOutputSuffix "69"
  \header { title = "69 · Motif macédonien en dix-sept pas" subtitle = "Main : PA / PAR / PA / PAR / PA / PA / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 17/8 \autoBeamOff c'4 c'4. c'4 c'4. c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 70 — Motif bulgare en dix-sept pas
\book {
  \bookOutputSuffix "70"
  \header { title = "70 · Motif bulgare en dix-sept pas" subtitle = "Main : PA / PA / PA / PA / PA / PA / PA / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 17/8 \autoBeamOff c'4 c'4 c'4 c'4 c'4 c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 71 — Motif bulgare en dix-sept pas
\book {
  \bookOutputSuffix "71"
  \header { title = "71 · Motif bulgare en dix-sept pas" subtitle = "Main : PA / PA / PA / PAR / PA / PA / PA / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 17/8 \autoBeamOff c'4 c'4 c'4 c'4. c'4 c'4 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 72 — Motif bulgare en dix-huit pas
\book {
  \bookOutputSuffix "72"
  \header { title = "72 · Motif bulgare en dix-huit pas" subtitle = "Main : PAR / PA / PAR / PA / PAR / PA / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 18/8 \autoBeamOff c'4. c'4 c'4. c'4 c'4. c'4 c'4. \bar "|." }
  \layout { }
}
}

% 73 — Motif bulgare en dix-neuf pas
\book {
  \bookOutputSuffix "73"
  \header { title = "73 · Motif bulgare en dix-neuf pas" subtitle = "Main : PA / PA / PAR / PA / PA / PAR / PA / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 19/8 \autoBeamOff c'4 c'4 c'4. c'4 c'4 c'4. c'4 c'4. \bar "|." }
  \layout { }
}
}

% 74 — Motif bulgare en vingt-deux pas
\book {
  \bookOutputSuffix "74"
  \header { title = "74 · Motif bulgare en vingt-deux pas" subtitle = "Main : PA / PAR / PA / PAR / PA / PAR / PA / PA / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 22/8 \autoBeamOff c'4 c'4. c'4 c'4. c'4 c'4. c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 75 — Motif bulgare en vingt-trois pas
\book {
  \bookOutputSuffix "75"
  \header { title = "75 · Motif bulgare en vingt-trois pas" subtitle = "Main : PAR / PA / PAR / PA / PAR / PA / PAR / PA / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 23/8 \autoBeamOff c'4. c'4 c'4. c'4 c'4. c'4 c'4. c'4 c'4. \bar "|." }
  \layout { }
}
}

% 76 — Motif aka à onze frappes
\book {
  \bookOutputSuffix "76"
  \header { title = "76 · Motif aka à onze frappes" subtitle = "Main : PA / PA / PA / PA / PA / PAR / PA / PA / PA / PA / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 24/8 \autoBeamOff c'4 c'4 c'4 c'4 c'4 c'4. c'4 c'4 c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 77 — Motif bulgare en vingt-quatre pas
\book {
  \bookOutputSuffix "77"
  \header { title = "77 · Motif bulgare en vingt-quatre pas" subtitle = "Main : PA / PA / PA / PA / PAR / PA / PA / PA / PA / PA / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 24/8 \autoBeamOff c'4 c'4 c'4 c'4 c'4. c'4 c'4 c'4 c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 78 — Bobangi
\book {
  \bookOutputSuffix "78"
  \header { title = "78 · Bobangi" subtitle = "Main : PA / PA / PA / P / PA / PA / PA / PA / PA / P / PA / PA / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 24/8 \autoBeamOff c'4 c'4 c'4 c'8 c'4 c'4 c'4 c'4 c'4 c'8 c'4 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 79 — Motif aka à treize frappes
\book {
  \bookOutputSuffix "79"
  \header { title = "79 · Motif aka à treize frappes" subtitle = "Main : PA / PA / PA / PA / P / PA / PA / PA / PA / PA / PA / P / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 24/8 \autoBeamOff c'4 c'4 c'4 c'4 c'8 c'4 c'4 c'4 c'4 c'4 c'4 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 80 — Motif bulgare en trente-quatre pas
\book {
  \bookOutputSuffix "80"
  \header { title = "80 · Motif bulgare en trente-quatre pas" subtitle = "Main : PA / PA / PAR / PA / PA / PA / PAR / PA / PA / PA / PAR / PA / PA / PA / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 34/8 \autoBeamOff c'4 c'4 c'4. c'4 c'4 c'4 c'4. c'4 c'4 c'4 c'4. c'4 c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}
