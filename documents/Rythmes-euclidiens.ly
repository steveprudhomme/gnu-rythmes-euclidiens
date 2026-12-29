\version "2.26.0"
% Atlas des rythmes euclidiens. Un pas = une croche.
% Chaque note commence sur une frappe et dure jusqu'à la suivante.
% Compiler avec : lilypond -dcrop Rythmes-euclidiens.ly
#(set-global-staff-size 16)
\header { tagline = ##f }
\paper {
  indent = 0\mm
  line-width = 260\mm
  ragged-right = ##t
  print-page-number = ##f
}
% 01 — Al Táer, Coros de clave, Cueca, Swing tumbao
\book { \bookOutputSuffix "01" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 3/8 c'4 c'8 \bar "|." } \layout { } } }
% 02 — Calypso, Chorée trochoïde, Cumbia, Khalif-e-saghil, Rumba — pas de danse
\book { \bookOutputSuffix "02" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 4/8 c'4 c'8 c'8 \bar "|." } \layout { } } }
% 03 — Khafif-e-ramal, Makedonka, Pajduško Horo, Rustemul, Tisra Rupaka
\book { \bookOutputSuffix "03" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 5/8 c'4 c'4. \bar "|." } \layout { } } }
% 04 — Danse populaire en cinq pas, Khafif-e-ramal
\book { \bookOutputSuffix "04" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 5/8 c'4 c'8 c'4 \bar "|." } \layout { } } }
% 05 — Zagorisio
\book { \bookOutputSuffix "05" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 5/8 c'8 c'8 c'8 c'4 \bar "|." } \layout { } } }
% 06 — Brâl pe Șase
\book { \bookOutputSuffix "06" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 6/8 c'4. c'4. \bar "|." } \layout { } } }
% 07 — Al Medēmi, York-Samai
\book { \bookOutputSuffix "07" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 6/8 c'8 c'8 c'8 c'8 c'4 \bar "|." } \layout { } } }
% 08 — Kostursko Oro
\book { \bookOutputSuffix "08" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 7/8 c'4. c'2 \bar "|." } \layout { } } }
% 09 — Baba Djurdja, Laz Bar, Mikri Eleni, Râčenica, Tik
\book { \bookOutputSuffix "09" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 7/8 c'4 c'4 c'4. \bar "|." } \layout { } } }
% 10 — Četvorno, Kalamatianos, Lesnoto Oro, Muzhka Ruchenitsa, Tisra Triputa
\book { \bookOutputSuffix "10" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 7/8 c'4. c'4 c'4 \bar "|." } \layout { } } }
% 11 — Eleno Mome, Memede
\book { \bookOutputSuffix "11" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 7/8 c'4 c'4 c'8 c'4 \bar "|." } \layout { } } }
% 12 — Karamfil
\book { \bookOutputSuffix "12" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 7/8 c'4 c'8 c'4 c'4 \bar "|." } \layout { } } }
% 13 — Râčenica
\book { \bookOutputSuffix "13" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 7/8 c'4 c'4 c'4 c'8 \bar "|." } \layout { } } }
% 14 — Al Noht, Nawakhāt
\book { \bookOutputSuffix "14" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 7/8 c'4 c'8 c'4 c'8 c'8 \bar "|." } \layout { } } }
% 15 — Póntakos
\book { \bookOutputSuffix "15" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 7/8 c'4 c'8 c'8 c'8 c'8 c'8 \bar "|." } \layout { } } }
% 16 — Beratis, Dospatsko Horo, Katerino Mome, Tisra Matya
\book { \bookOutputSuffix "16" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 8/8 c'4. c'4 c'4. \bar "|." } \layout { } } }
% 17 — Čoček, Malfouf, Sohu, Tresillo
\book { \bookOutputSuffix "17" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 8/8 c'4. c'4. c'4 \bar "|." } \layout { } } }
% 18 — Adzogbo, Al-saghil-al-sani, Maqsum, Tango espagnol, Timini
\book { \bookOutputSuffix "18" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 8/8 c'8 c'4 c'8 c'4 c'4 \bar "|." } \layout { } } }
% 19 — Cinquillo, Învîrtita, Nong P’yon
\book { \bookOutputSuffix "19" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 8/8 c'4 c'8 c'4 c'8 c'4 \bar "|." } \layout { } } }
% 20 — Kromanti
\book { \bookOutputSuffix "20" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 8/8 c'8 c'4 c'4 c'8 c'4 \bar "|." } \layout { } } }
% 21 — Müsemmen
\book { \bookOutputSuffix "21" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 8/8 c'4 c'8 c'4 c'4 c'8 \bar "|." } \layout { } } }
% 22 — Accompagnement touareg au bendir
\book { \bookOutputSuffix "22" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 8/8 c'4 c'8 c'8 c'8 c'8 c'8 c'8 \bar "|." } \layout { } } }
% 23 — Aksak, Dajčovo Horo, Devetorka, Karsilamas, Niška Banja
\book { \bookOutputSuffix "23" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 9/8 c'4 c'4 c'4 c'4. \bar "|." } \layout { } } }
% 24 — Čučuk
\book { \bookOutputSuffix "24" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 9/8 c'4. c'4 c'4 c'4 \bar "|." } \layout { } } }
% 25 — Devojče Devojče, Fatiše Kolo, Grûnčarsko
\book { \bookOutputSuffix "25" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 9/8 c'4 c'4. c'4 c'4 \bar "|." } \layout { } } }
% 26 — Acano Mlada Nevesto
\book { \bookOutputSuffix "26" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 9/8 c'4 c'8 c'4 c'4 c'4 \bar "|." } \layout { } } }
% 27 — Aqsaa-Samai, Dajčovo Horo
\book { \bookOutputSuffix "27" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 9/8 c'4 c'4 c'4 c'4 c'8 \bar "|." } \layout { } } }
% 28 — Danse populaire en neuf pas, Devetorka, Motif de tambour venda, Samai aktsak, Sigaktistos, Tamzara, Tetovsko Oro
\book { \bookOutputSuffix "28" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 9/8 c'4 c'4 c'4 c'8 c'4 \bar "|." } \layout { } } }
% 29 — Nawahhid
\book { \bookOutputSuffix "29" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 9/8 c'4 c'4 c'8 c'4 c'4 \bar "|." } \layout { } } }
% 30 — Bazaragana
\book { \bookOutputSuffix "30" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 9/8 c'4 c'8 c'8 c'4 c'8 c'8 c'8 \bar "|." } \layout { } } }
% 31 — Lenk fahte
\book { \bookOutputSuffix "31" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 10/8 c'4 c'8 c'4 c'8 c'4 c'8 c'8 \bar "|." } \layout { } } }
% 32 — Daasa al kbiri
\book { \bookOutputSuffix "32" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 11/8 c'4 c'4. c'4. c'4. \bar "|." } \layout { } } }
% 33 — Motif serbe en onze pas, Tisra Dhruva
\book { \bookOutputSuffix "33" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 11/8 c'4. c'4 c'4. c'4. \bar "|." } \layout { } } }
% 34 — Gankino Horo, Kaladzijisko Oro, Kopanitsa
\book { \bookOutputSuffix "34" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 11/8 c'4 c'4 c'4. c'4 c'4 \bar "|." } \layout { } } }
% 35 — Ovčepolsko Oro, Petrunino
\book { \bookOutputSuffix "35" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 11/8 c'4. c'4 c'4 c'4 c'4 \bar "|." } \layout { } } }
% 36 — Savārī tāla
\book { \bookOutputSuffix "36" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 11/8 c'4 c'4 c'4 c'4 c'4. \bar "|." } \layout { } } }
% 37 — Neda Voda Nalivala
\book { \bookOutputSuffix "37" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 11/8 c'4 c'4 c'4 c'4 c'8 c'4 \bar "|." } \layout { } } }
% 38 — Fandango
\book { \bookOutputSuffix "38" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 12/8 c'4. c'4. c'4. c'4. \bar "|." } \layout { } } }
% 39 — Al Kudám, Salve
\book { \bookOutputSuffix "39" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 12/8 c'4 c'4. c'4 c'4. c'4 \bar "|." } \layout { } } }
% 40 — Beranče, Ibraim Odža Oro, Kutsano, Levenditikos, Motif de cloche bemba, Pušteno
\book { \bookOutputSuffix "40" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 12/8 c'4. c'4 c'4 c'4. c'4 \bar "|." } \layout { } } }
% 41 — Chakacha, Columbia
\book { \bookOutputSuffix "41" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 12/8 c'4 c'4. c'4 c'4 c'4. \bar "|." } \layout { } } }
% 42 — Dolgoto Oro, Fume Fume
\book { \bookOutputSuffix "42" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 12/8 c'4 c'4 c'4. c'4 c'4. \bar "|." } \layout { } } }
% 43 — Frappement de mains venda, Motif aka en douze pas
\book { \bookOutputSuffix "43" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 12/8 c'4. c'4 c'4. c'4 c'4 \bar "|." } \layout { } } }
% 44 — Bembé, Mpre
\book { \bookOutputSuffix "44" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 12/8 c'4 c'8 c'4 c'4 c'8 c'4 c'4 \bar "|." } \layout { } } }
% 45 — Motif babenzélé, Motif de cloche yoruba, Motif mendé
\book { \bookOutputSuffix "45" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 12/8 c'4 c'4 c'8 c'4 c'4 c'8 c'4 \bar "|." } \layout { } } }
% 46 — Sōt sīlām
\book { \bookOutputSuffix "46" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 12/8 c'8 c'8 c'8 c'8 c'8 c'8 c'8 c'8 c'8 c'4 c'8 \bar "|." } \layout { } } }
% 47 — Motif macédonien en treize pas
\book { \bookOutputSuffix "47" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 13/8 c'4. c'4 c'4. c'4 c'4. \bar "|." } \layout { } } }
% 48 — Motif macédonien en treize pas
\book { \bookOutputSuffix "48" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 13/8 c'4 c'4. c'4. c'4 c'4. \bar "|." } \layout { } } }
% 49 — Elenino Horo
\book { \bookOutputSuffix "49" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 13/8 c'4. c'4 c'4 c'4 c'4 c'4 \bar "|." } \layout { } } }
% 50 — Krivo Plovdivsko Horo, Postupano Oro
\book { \bookOutputSuffix "50" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 13/8 c'4 c'4 c'4 c'4. c'4 c'4 \bar "|." } \layout { } } }
% 51 — Mama Cone pita, Petrunino
\book { \bookOutputSuffix "51" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 13/8 c'4 c'4 c'4 c'4 c'4 c'4. \bar "|." } \layout { } } }
% 52 — Tsofyan
\book { \bookOutputSuffix "52" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 14/8 c'8 c'4 c'8 c'4 c'8 c'4 c'8 c'4 c'4 \bar "|." } \layout { } } }
% 53 — Pañcam savārī tāl
\book { \bookOutputSuffix "53" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 15/8 c'2 c'2 c'2 c'4. \bar "|." } \layout { } } }
% 54 — Bučimiš
\book { \bookOutputSuffix "54" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 15/8 c'4 c'4 c'4 c'4 c'4. c'4 c'4 \bar "|." } \layout { } } }
% 55 — Canadian Barn Dance
\book { \bookOutputSuffix "55" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 16/8 c'2 c'2 c'2 c'2 \bar "|." } \layout { } } }
% 56 — Bossa nova
\book { \bookOutputSuffix "56" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 16/8 c'4. c'4. c'2 c'4. c'4. \bar "|." } \layout { } } }
% 57 — Bossa nova
\book { \bookOutputSuffix "57" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 16/8 c'4. c'4. c'4. c'2 c'4. \bar "|." } \layout { } } }
% 58 — Frappement de mains ghanéen
\book { \bookOutputSuffix "58" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 16/8 c'4 c'4 c'4 c'4. c'4 c'4 c'4. \bar "|." } \layout { } } }
% 59 — Motif à sept frappes en seize pas
\book { \bookOutputSuffix "59" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 16/8 c'4 c'4 c'4. c'4 c'4 c'4 c'4. \bar "|." } \layout { } } }
% 60 — Samba
\book { \bookOutputSuffix "60" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 16/8 c'4 c'4. c'4 c'4 c'4. c'4 c'4 \bar "|." } \layout { } } }
% 61 — Cloche luba
\book { \bookOutputSuffix "61" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 16/8 c'8 c'4 c'4 c'4 c'8 c'4 c'4 c'4 c'4 \bar "|." } \layout { } } }
% 62 — Cloche ngbaka-maibo
\book { \bookOutputSuffix "62" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 16/8 c'4 c'4 c'4 c'8 c'4 c'4 c'4 c'8 c'4 \bar "|." } \layout { } } }
% 63 — Samba
\book { \bookOutputSuffix "63" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 16/8 c'4 c'4 c'8 c'4 c'4 c'4 c'4 c'8 c'4 \bar "|." } \layout { } } }
% 64 — Motif macédonien en dix-sept pas
\book { \bookOutputSuffix "64" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 17/8 c'4 c'4. c'4 c'4. c'4 c'4 c'4. \bar "|." } \layout { } } }
% 65 — Motif bulgare en dix-sept pas
\book { \bookOutputSuffix "65" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 17/8 c'4 c'4 c'4 c'4 c'4 c'4 c'4 c'4. \bar "|." } \layout { } } }
% 66 — Motif bulgare en dix-sept pas
\book { \bookOutputSuffix "66" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 17/8 c'4 c'4 c'4 c'4. c'4 c'4 c'4 c'4 \bar "|." } \layout { } } }
% 67 — Motif bulgare en dix-huit pas
\book { \bookOutputSuffix "67" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 18/8 c'4. c'4 c'4. c'4 c'4. c'4 c'4. \bar "|." } \layout { } } }
% 68 — Motif bulgare en dix-neuf pas
\book { \bookOutputSuffix "68" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 19/8 c'4 c'4 c'4. c'4 c'4 c'4. c'4 c'4. \bar "|." } \layout { } } }
% 69 — Motif bulgare en vingt-deux pas
\book { \bookOutputSuffix "69" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 22/8 c'4 c'4. c'4 c'4. c'4 c'4. c'4 c'4 c'4. \bar "|." } \layout { } } }
% 70 — Motif bulgare en vingt-trois pas
\book { \bookOutputSuffix "70" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 23/8 c'4. c'4 c'4. c'4 c'4. c'4 c'4. c'4 c'4. \bar "|." } \layout { } } }
% 71 — Motif aka à onze frappes
\book { \bookOutputSuffix "71" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 24/8 c'4 c'4 c'4 c'4 c'4 c'4. c'4 c'4 c'4 c'4 c'4. \bar "|." } \layout { } } }
% 72 — Motif bulgare en vingt-quatre pas
\book { \bookOutputSuffix "72" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 24/8 c'4 c'4 c'4 c'4 c'4. c'4 c'4 c'4 c'4 c'4 c'4. \bar "|." } \layout { } } }
% 73 — Bobangi
\book { \bookOutputSuffix "73" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 24/8 c'4 c'4 c'4 c'8 c'4 c'4 c'4 c'4 c'4 c'8 c'4 c'4 c'4 \bar "|." } \layout { } } }
% 74 — Motif aka à treize frappes
\book { \bookOutputSuffix "74" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 24/8 c'4 c'4 c'4 c'4 c'8 c'4 c'4 c'4 c'4 c'4 c'4 c'8 c'4 \bar "|." } \layout { } } }
% 75 — Motif bulgare en trente-quatre pas
\book { \bookOutputSuffix "75" \score { \new RhythmicStaff \with { \omit TimeSignature \omit Clef } { \autoBeamOff \time 34/8 c'4 c'4 c'4. c'4 c'4 c'4 c'4. c'4 c'4 c'4 c'4. c'4 c'4 c'4 c'4. \bar "|." } \layout { } } }
