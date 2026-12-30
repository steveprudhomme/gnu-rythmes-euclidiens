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
  \header { title = "01 · Al Táer" subtitle = "Hand: PA / P" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 3/8 \autoBeamOff c'4 c'8 \bar "|." }
  \layout { }
}
}

% 02 — Calypso, Chorée trochoïde, Cumbia, Khalif-e-saghil, Rumba — pas de danse
\book {
  \bookOutputSuffix "02"
  \header { title = "02 · Calypso" subtitle = "Hand: PA / P / P" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 4/8 \autoBeamOff c'4 c'8 c'8 \bar "|." }
  \layout { }
}
}

% 03 — Ti-galop de reel
\book {
  \bookOutputSuffix "03"
  \header { title = "03 · Ti-galop de reel" subtitle = "Hand: PA / P / P" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 2/4 \autoBeamOff c'4->^"D" c'8^"Dp" c'8^"G" \bar "|." }
  \layout { }
}
}

% 04 — Tic-et-tac
\book {
  \bookOutputSuffix "04"
  \header { title = "04 · Tic-et-tac" subtitle = "Hand: P / P / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 2/4 \autoBeamOff c'8^"Dp" c'8^"G" c'4->^"Dt" \bar "|." }
  \layout { }
}
}

% 05 — Double galop
\book {
  \bookOutputSuffix "05"
  \header { title = "05 · Double galop" subtitle = "Hand: P / P / P / P" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 2/4 \autoBeamOff c'8->^"D" c'8^"G" c'8^"Dp" c'8^"G" \bar "|." }
  \layout { }
}
}

% 06 — Khafif-e-ramal, Makedonka, Pajduško Horo, Rustemul, Tisra Rupaka
\book {
  \bookOutputSuffix "06"
  \header { title = "06 · Khafif-e-ramal" subtitle = "Hand: PA / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 5/8 \autoBeamOff c'4 c'4. \bar "|." }
  \layout { }
}
}

% 07 — Popular dance in five steps, Khafif-e-ramal
\book {
  \bookOutputSuffix "07"
  \header { title = "07 · Popular dance in five steps" subtitle = "Hand: PA / P / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 5/8 \autoBeamOff c'4 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 08 — Zagorisio
\book {
  \bookOutputSuffix "08"
  \header { title = "08 · Zagorisio" subtitle = "Hand: P / P / P / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 5/8 \autoBeamOff c'8 c'8 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 09 — Brâl pe Șase
\book {
  \bookOutputSuffix "09"
  \header { title = "09 · Brâl pe Șase" subtitle = "Hand: PAR / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 6/8 \autoBeamOff c'4. c'4. \bar "|." }
  \layout { }
}
}

% 10 — Compound-time step in 6/8
\book {
  \bookOutputSuffix "10"
  \header { title = "10 · Compound-time step in 6/8" subtitle = "Hand: PA / P / PA / P" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 6/8 \autoBeamOff c'4->^"D" c'8^"G" c'4->^"D" c'8^"G" \bar "|." }
  \layout { }
}
}

% 11 — Waltz step in 3/4
\book {
  \bookOutputSuffix "11"
  \header { title = "11 · Waltz step in 3/4" subtitle = "Hand: PA / PA / P / P" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 3/4 \autoBeamOff c'4->^"D" c'4^"D" c'8^"D" c'8^"G" \bar "|." }
  \layout { }
}
}

% 12 — Al Medēmi, York-Samai
\book {
  \bookOutputSuffix "12"
  \header { title = "12 · Al Medēmi" subtitle = "Hand: P / P / P / P / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 6/8 \autoBeamOff c'8 c'8 c'8 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 13 — Kostursko Oro
\book {
  \bookOutputSuffix "13"
  \header { title = "13 · Kostursko Oro" subtitle = "Hand: PAR / PARM" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 7/8 \autoBeamOff c'4. c'2 \bar "|." }
  \layout { }
}
}

% 14 — Baba Djurdja, Laz Bar, Mikri Eleni, Râčenica, Tik
\book {
  \bookOutputSuffix "14"
  \header { title = "14 · Baba Djurdja" subtitle = "Hand: PA / PA / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 7/8 \autoBeamOff c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 15 — Četvorno, Kalamatianos, Lesnoto Oro, Muzhka Ruchenitsa, Tisra Triputa
\book {
  \bookOutputSuffix "15"
  \header { title = "15 · Četvorno" subtitle = "Hand: PAR / PA / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 7/8 \autoBeamOff c'4. c'4 c'4 \bar "|." }
  \layout { }
}
}

% 16 — Eleno Mome, Memede
\book {
  \bookOutputSuffix "16"
  \header { title = "16 · Eleno Mome" subtitle = "Hand: PA / PA / P / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 7/8 \autoBeamOff c'4 c'4 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 17 — Karamfil
\book {
  \bookOutputSuffix "17"
  \header { title = "17 · Karamfil" subtitle = "Hand: PA / P / PA / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 7/8 \autoBeamOff c'4 c'8 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 18 — Râčenica
\book {
  \bookOutputSuffix "18"
  \header { title = "18 · Râčenica" subtitle = "Hand: PA / PA / PA / P" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 7/8 \autoBeamOff c'4 c'4 c'4 c'8 \bar "|." }
  \layout { }
}
}

% 19 — Al Noht, Nawakhāt
\book {
  \bookOutputSuffix "19"
  \header { title = "19 · Al Noht" subtitle = "Hand: PA / P / PA / P / P" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 7/8 \autoBeamOff c'4 c'8 c'4 c'8 c'8 \bar "|." }
  \layout { }
}
}

% 20 — Póntakos
\book {
  \bookOutputSuffix "20"
  \header { title = "20 · Póntakos" subtitle = "Hand: PA / P / P / P / P / P" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 7/8 \autoBeamOff c'4 c'8 c'8 c'8 c'8 c'8 \bar "|." }
  \layout { }
}
}

% 21 — Beratis, Dospatsko Horo, Katerino Mome, Tisra Matya
\book {
  \bookOutputSuffix "21"
  \header { title = "21 · Beratis" subtitle = "Hand: PAR / PA / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 8/8 \autoBeamOff c'4. c'4 c'4. \bar "|." }
  \layout { }
}
}

% 22 — Čoček, Malfouf, Sohu, Tresillo
\book {
  \bookOutputSuffix "22"
  \header { title = "22 · Čoček" subtitle = "Hand: PAR / PAR / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 8/8 \autoBeamOff c'4. c'4. c'4 \bar "|." }
  \layout { }
}
}

% 23 — Adzogbo, Al-saghil-al-sani, Maqsum, Tango espagnol, Timini
\book {
  \bookOutputSuffix "23"
  \header { title = "23 · Adzogbo" subtitle = "Hand: P / PA / P / PA / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 8/8 \autoBeamOff c'8 c'4 c'8 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 24 — Cinquillo, Învîrtita, Nong P’yon
\book {
  \bookOutputSuffix "24"
  \header { title = "24 · Cinquillo" subtitle = "Hand: PA / P / PA / P / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 8/8 \autoBeamOff c'4 c'8 c'4 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 25 — Kromanti
\book {
  \bookOutputSuffix "25"
  \header { title = "25 · Kromanti" subtitle = "Hand: P / PA / PA / P / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 8/8 \autoBeamOff c'8 c'4 c'4 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 26 — Müsemmen
\book {
  \bookOutputSuffix "26"
  \header { title = "26 · Müsemmen" subtitle = "Hand: PA / P / PA / PA / P" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 8/8 \autoBeamOff c'4 c'8 c'4 c'4 c'8 \bar "|." }
  \layout { }
}
}

% 27 — Tuareg accompany to bendir
\book {
  \bookOutputSuffix "27"
  \header { title = "27 · Tuareg accompany to bendir" subtitle = "Hand: PA / P / P / P / P / P / P" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 8/8 \autoBeamOff c'4 c'8 c'8 c'8 c'8 c'8 c'8 \bar "|." }
  \layout { }
}
}

% 28 — Aksak, Dajčovo Horo, Devetorka, Karsilamas, Niška Banja
\book {
  \bookOutputSuffix "28"
  \header { title = "28 · Aksak" subtitle = "Hand: PA / PA / PA / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 9/8 \autoBeamOff c'4 c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 29 — Čučuk
\book {
  \bookOutputSuffix "29"
  \header { title = "29 · Čučuk" subtitle = "Hand: PAR / PA / PA / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 9/8 \autoBeamOff c'4. c'4 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 30 — Devojče Devojče, Fatiše Kolo, Grûnčarsko
\book {
  \bookOutputSuffix "30"
  \header { title = "30 · Devojče Devojče" subtitle = "Hand: PA / PAR / PA / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 9/8 \autoBeamOff c'4 c'4. c'4 c'4 \bar "|." }
  \layout { }
}
}

% 31 — Acano Mlada Nevesto
\book {
  \bookOutputSuffix "31"
  \header { title = "31 · Acano Mlada Nevesto" subtitle = "Hand: PA / P / PA / PA / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 9/8 \autoBeamOff c'4 c'8 c'4 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 32 — Aqsaa-Samai, Dajčovo Horo
\book {
  \bookOutputSuffix "32"
  \header { title = "32 · Aqsaa-Samai" subtitle = "Hand: PA / PA / PA / PA / P" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 9/8 \autoBeamOff c'4 c'4 c'4 c'4 c'8 \bar "|." }
  \layout { }
}
}

% 33 — Popular dance in nine steps, Devetorka, Pattern of drum solda, Samai aktsak, Sigaktistos, Tamzara, Tetovsko Oro
\book {
  \bookOutputSuffix "33"
  \header { title = "33 · Popular dance in nine steps" subtitle = "Hand: PA / PA / PA / P / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 9/8 \autoBeamOff c'4 c'4 c'4 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 34 — Nawahhid
\book {
  \bookOutputSuffix "34"
  \header { title = "34 · Nawahhid" subtitle = "Hand: PA / PA / P / PA / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 9/8 \autoBeamOff c'4 c'4 c'8 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 35 — Bazaragana
\book {
  \bookOutputSuffix "35"
  \header { title = "35 · Bazaragana" subtitle = "Hand: PA / P / P / PA / P / P / P" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 9/8 \autoBeamOff c'4 c'8 c'8 c'4 c'8 c'8 c'8 \bar "|." }
  \layout { }
}
}

% 36 — Lenk fahte
\book {
  \bookOutputSuffix "36"
  \header { title = "36 · Lenk fahte" subtitle = "Hand: PA / P / PA / P / PA / P / P" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 10/8 \autoBeamOff c'4 c'8 c'4 c'8 c'4 c'8 c'8 \bar "|." }
  \layout { }
}
}

% 37 — Daasa al kbiri
\book {
  \bookOutputSuffix "37"
  \header { title = "37 · Daasa al kbiri" subtitle = "Hand: PA / PAR / PAR / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 11/8 \autoBeamOff c'4 c'4. c'4. c'4. \bar "|." }
  \layout { }
}
}

% 38 — Serbian motive in eleven steps, Tisra Dhruva
\book {
  \bookOutputSuffix "38"
  \header { title = "38 · Serbian motive in eleven steps" subtitle = "Hand: PAR / PA / PAR / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 11/8 \autoBeamOff c'4. c'4 c'4. c'4. \bar "|." }
  \layout { }
}
}

% 39 — Gankino Horo, Kaladzijisko Oro, Kopanitsa
\book {
  \bookOutputSuffix "39"
  \header { title = "39 · Gankino Horo" subtitle = "Hand: PA / PA / PAR / PA / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 11/8 \autoBeamOff c'4 c'4 c'4. c'4 c'4 \bar "|." }
  \layout { }
}
}

% 40 — Ovčepolsko Oro, Petrunino
\book {
  \bookOutputSuffix "40"
  \header { title = "40 · Ovčepolsko Oro" subtitle = "Hand: PAR / PA / PA / PA / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 11/8 \autoBeamOff c'4. c'4 c'4 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 41 — Savārī tāla
\book {
  \bookOutputSuffix "41"
  \header { title = "41 · Savārī tāla" subtitle = "Hand: PA / PA / PA / PA / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 11/8 \autoBeamOff c'4 c'4 c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 42 — Neda Voda Nalivala
\book {
  \bookOutputSuffix "42"
  \header { title = "42 · Neda Voda Nalivala" subtitle = "Hand: PA / PA / PA / PA / P / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 11/8 \autoBeamOff c'4 c'4 c'4 c'4 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 43 — Fandango
\book {
  \bookOutputSuffix "43"
  \header { title = "43 · Fandango" subtitle = "Hand: PAR / PAR / PAR / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 12/8 \autoBeamOff c'4. c'4. c'4. c'4. \bar "|." }
  \layout { }
}
}

% 44 — Al Kudám, Salve
\book {
  \bookOutputSuffix "44"
  \header { title = "44 · Al Kudám" subtitle = "Hand: PA / PAR / PA / PAR / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 12/8 \autoBeamOff c'4 c'4. c'4 c'4. c'4 \bar "|." }
  \layout { }
}
}

% 45 — Beranče, Ibraim Odža Oro, Kutsano, Levenditikos, Bemba bell pattern, Pušteno
\book {
  \bookOutputSuffix "45"
  \header { title = "45 · Beranče" subtitle = "Hand: PAR / PA / PA / PAR / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 12/8 \autoBeamOff c'4. c'4 c'4 c'4. c'4 \bar "|." }
  \layout { }
}
}

% 46 — Chakacha, Columbia
\book {
  \bookOutputSuffix "46"
  \header { title = "46 · Chakacha" subtitle = "Hand: PA / PAR / PA / PA / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 12/8 \autoBeamOff c'4 c'4. c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 47 — Dolgoto Oro, Fume Fume
\book {
  \bookOutputSuffix "47"
  \header { title = "47 · Dolgoto Oro" subtitle = "Hand: PA / PA / PAR / PA / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 12/8 \autoBeamOff c'4 c'4 c'4. c'4 c'4. \bar "|." }
  \layout { }
}
}

% 48 — Venda handclapping, Pattern aka in twelve steps
\book {
  \bookOutputSuffix "48"
  \header { title = "48 · Venda handclapping" subtitle = "Hand: PAR / PA / PAR / PA / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 12/8 \autoBeamOff c'4. c'4 c'4. c'4 c'4 \bar "|." }
  \layout { }
}
}

% 49 — Bembé, Mpre
\book {
  \bookOutputSuffix "49"
  \header { title = "49 · Bembé" subtitle = "Hand: PA / P / PA / PA / P / PA / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 12/8 \autoBeamOff c'4 c'8 c'4 c'4 c'8 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 50 — Babenzele pattern, Yoruba bell pattern, Motif mended
\book {
  \bookOutputSuffix "50"
  \header { title = "50 · Babenzele pattern" subtitle = "Hand: PA / PA / P / PA / PA / P / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 12/8 \autoBeamOff c'4 c'4 c'8 c'4 c'4 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 51 — Sōt sīlām
\book {
  \bookOutputSuffix "51"
  \header { title = "51 · Sōt sīlām" subtitle = "Hand: P / P / P / P / P / P / P / P / P / PA / P" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 12/8 \autoBeamOff c'8 c'8 c'8 c'8 c'8 c'8 c'8 c'8 c'8 c'4 c'8 \bar "|." }
  \layout { }
}
}

% 52 — Macedonian motive in thirteen steps
\book {
  \bookOutputSuffix "52"
  \header { title = "52 · Macedonian motive in thirteen steps" subtitle = "Hand: PAR / PA / PAR / PA / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 13/8 \autoBeamOff c'4. c'4 c'4. c'4 c'4. \bar "|." }
  \layout { }
}
}

% 53 — Macedonian motive in thirteen steps
\book {
  \bookOutputSuffix "53"
  \header { title = "53 · Macedonian motive in thirteen steps" subtitle = "Hand: PA / PAR / PAR / PA / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 13/8 \autoBeamOff c'4 c'4. c'4. c'4 c'4. \bar "|." }
  \layout { }
}
}

% 54 — Elenino Horo
\book {
  \bookOutputSuffix "54"
  \header { title = "54 · Elenino Horo" subtitle = "Hand: PAR / PA / PA / PA / PA / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 13/8 \autoBeamOff c'4. c'4 c'4 c'4 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 55 — Krivo Plovdivsko Horo, Postupano Oro
\book {
  \bookOutputSuffix "55"
  \header { title = "55 · Krivo Plovdivsko Horo" subtitle = "Hand: PA / PA / PA / PAR / PA / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 13/8 \autoBeamOff c'4 c'4 c'4 c'4. c'4 c'4 \bar "|." }
  \layout { }
}
}

% 56 — Mama Cone pita, Petrunino
\book {
  \bookOutputSuffix "56"
  \header { title = "56 · Mama Cone pita" subtitle = "Hand: PA / PA / PA / PA / PA / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 13/8 \autoBeamOff c'4 c'4 c'4 c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 57 — Tsofyan
\book {
  \bookOutputSuffix "57"
  \header { title = "57 · Tsofyan" subtitle = "Hand: P / PA / P / PA / P / PA / P / PA / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 14/8 \autoBeamOff c'8 c'4 c'8 c'4 c'8 c'4 c'8 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 58 — Pañcam savārī tāl
\book {
  \bookOutputSuffix "58"
  \header { title = "58 · Pañcam savārī tāl" subtitle = "Hand: PARM / PARM / PARM / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 15/8 \autoBeamOff c'2 c'2 c'2 c'4. \bar "|." }
  \layout { }
}
}

% 59 — Bučimiš
\book {
  \bookOutputSuffix "59"
  \header { title = "59 · Bučimiš" subtitle = "Hand: PA / PA / PA / PA / PAR / PA / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 15/8 \autoBeamOff c'4 c'4 c'4 c'4 c'4. c'4 c'4 \bar "|." }
  \layout { }
}
}

% 60 — Canadian Barn Dance
\book {
  \bookOutputSuffix "60"
  \header { title = "60 · Canadian Barn Dance" subtitle = "Hand: PARM / PARM / PARM / PARM" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 16/8 \autoBeamOff c'2 c'2 c'2 c'2 \bar "|." }
  \layout { }
}
}

% 61 — Bossa nova
\book {
  \bookOutputSuffix "61"
  \header { title = "61 · Bossa nova" subtitle = "Hand: PAR / PAR / PARM / PAR / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 16/8 \autoBeamOff c'4. c'4. c'2 c'4. c'4. \bar "|." }
  \layout { }
}
}

% 62 — Bossa nova
\book {
  \bookOutputSuffix "62"
  \header { title = "62 · Bossa nova" subtitle = "Hand: PAR / PAR / PAR / PARM / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 16/8 \autoBeamOff c'4. c'4. c'4. c'2 c'4. \bar "|." }
  \layout { }
}
}

% 63 — Ghanaian handclapping
\book {
  \bookOutputSuffix "63"
  \header { title = "63 · Ghanaian handclapping" subtitle = "Hand: PA / PA / PA / PAR / PA / PA / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 16/8 \autoBeamOff c'4 c'4 c'4 c'4. c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 64 — Seven-strike pattern in 16 steps
\book {
  \bookOutputSuffix "64"
  \header { title = "64 · Seven-strike pattern in 16 steps" subtitle = "Hand: PA / PA / PAR / PA / PA / PA / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 16/8 \autoBeamOff c'4 c'4 c'4. c'4 c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 65 — Samba
\book {
  \bookOutputSuffix "65"
  \header { title = "65 · Samba" subtitle = "Hand: PA / PAR / PA / PA / PAR / PA / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 16/8 \autoBeamOff c'4 c'4. c'4 c'4 c'4. c'4 c'4 \bar "|." }
  \layout { }
}
}

% 66 — Luba Bell
\book {
  \bookOutputSuffix "66"
  \header { title = "66 · Luba Bell" subtitle = "Hand: P / PA / PA / PA / P / PA / PA / PA / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 16/8 \autoBeamOff c'8 c'4 c'4 c'4 c'8 c'4 c'4 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 67 — Ngbaka-maibo Bell
\book {
  \bookOutputSuffix "67"
  \header { title = "67 · Ngbaka-maibo Bell" subtitle = "Hand: PA / PA / PA / P / PA / PA / PA / P / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 16/8 \autoBeamOff c'4 c'4 c'4 c'8 c'4 c'4 c'4 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 68 — Samba
\book {
  \bookOutputSuffix "68"
  \header { title = "68 · Samba" subtitle = "Hand: PA / PA / P / PA / PA / PA / PA / P / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 16/8 \autoBeamOff c'4 c'4 c'8 c'4 c'4 c'4 c'4 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 69 — Macedonian motive in seventeen steps
\book {
  \bookOutputSuffix "69"
  \header { title = "69 · Macedonian motive in seventeen steps" subtitle = "Hand: PA / PAR / PA / PAR / PA / PA / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 17/8 \autoBeamOff c'4 c'4. c'4 c'4. c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 70 — Bulgarian motive in seventeen steps
\book {
  \bookOutputSuffix "70"
  \header { title = "70 · Bulgarian motive in seventeen steps" subtitle = "Hand: PA / PA / PA / PA / PA / PA / PA / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 17/8 \autoBeamOff c'4 c'4 c'4 c'4 c'4 c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 71 — Bulgarian motive in seventeen steps
\book {
  \bookOutputSuffix "71"
  \header { title = "71 · Bulgarian motive in seventeen steps" subtitle = "Hand: PA / PA / PA / PAR / PA / PA / PA / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 17/8 \autoBeamOff c'4 c'4 c'4 c'4. c'4 c'4 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 72 — Bulgarian motive in 18 steps
\book {
  \bookOutputSuffix "72"
  \header { title = "72 · Bulgarian motive in 18 steps" subtitle = "Hand: PAR / PA / PAR / PA / PAR / PA / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 18/8 \autoBeamOff c'4. c'4 c'4. c'4 c'4. c'4 c'4. \bar "|." }
  \layout { }
}
}

% 73 — Bulgarian motive in nineteen steps
\book {
  \bookOutputSuffix "73"
  \header { title = "73 · Bulgarian motive in nineteen steps" subtitle = "Hand: PA / PA / PAR / PA / PA / PAR / PA / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 19/8 \autoBeamOff c'4 c'4 c'4. c'4 c'4 c'4. c'4 c'4. \bar "|." }
  \layout { }
}
}

% 74 — Bulgarian motive in twenty-two steps
\book {
  \bookOutputSuffix "74"
  \header { title = "74 · Bulgarian motive in twenty-two steps" subtitle = "Hand: PA / PAR / PA / PAR / PA / PAR / PA / PA / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 22/8 \autoBeamOff c'4 c'4. c'4 c'4. c'4 c'4. c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 75 — Bulgarian motive in 23 steps
\book {
  \bookOutputSuffix "75"
  \header { title = "75 · Bulgarian motive in 23 steps" subtitle = "Hand: PAR / PA / PAR / PA / PAR / PA / PAR / PA / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 23/8 \autoBeamOff c'4. c'4 c'4. c'4 c'4. c'4 c'4. c'4 c'4. \bar "|." }
  \layout { }
}
}

% 76 — 11-strike aka pattern
\book {
  \bookOutputSuffix "76"
  \header { title = "76 · 11-strike aka pattern" subtitle = "Hand: PA / PA / PA / PA / PA / PAR / PA / PA / PA / PA / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 24/8 \autoBeamOff c'4 c'4 c'4 c'4 c'4 c'4. c'4 c'4 c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 77 — Bulgarian motive in twenty-four steps
\book {
  \bookOutputSuffix "77"
  \header { title = "77 · Bulgarian motive in twenty-four steps" subtitle = "Hand: PA / PA / PA / PA / PAR / PA / PA / PA / PA / PA / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 24/8 \autoBeamOff c'4 c'4 c'4 c'4 c'4. c'4 c'4 c'4 c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}

% 78 — Bobangi
\book {
  \bookOutputSuffix "78"
  \header { title = "78 · Bobangi" subtitle = "Hand: PA / PA / PA / P / PA / PA / PA / PA / PA / P / PA / PA / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 24/8 \autoBeamOff c'4 c'4 c'4 c'8 c'4 c'4 c'4 c'4 c'4 c'8 c'4 c'4 c'4 \bar "|." }
  \layout { }
}
}

% 79 — Aka pattern with thirteen strikes
\book {
  \bookOutputSuffix "79"
  \header { title = "79 · Aka pattern with thirteen strikes" subtitle = "Hand: PA / PA / PA / PA / P / PA / PA / PA / PA / PA / PA / P / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 24/8 \autoBeamOff c'4 c'4 c'4 c'4 c'8 c'4 c'4 c'4 c'4 c'4 c'4 c'8 c'4 \bar "|." }
  \layout { }
}
}

% 80 — Bulgarian pattern in thirty-four steps
\book {
  \bookOutputSuffix "80"
  \header { title = "80 · Bulgarian pattern in thirty-four steps" subtitle = "Hand: PA / PA / PAR / PA / PA / PA / PAR / PA / PA / PA / PAR / PA / PA / PA / PAR" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" }
  \score {
  \new RhythmicStaff { \omit Staff.Clef \time 34/8 \autoBeamOff c'4 c'4 c'4. c'4 c'4 c'4 c'4. c'4 c'4 c'4 c'4. c'4 c'4 c'4 c'4. \bar "|." }
  \layout { }
}
}
