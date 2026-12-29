\version "2.26.0"
\header { title = "01   E(2, 3)" subtitle = "Main : PA / P" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" tagline = ##f }
\paper { indent = 0 ragged-right = ##f line-width = 180\mm }
\score {
  \new RhythmicStaff { \omit Staff.Clef \time 3/8 \autoBeamOff c'4 c'8 \bar "|." }
  \layout { }
}
\score {
  \new DrumStaff \drummode { \time 3/8 wbh4 wbh8 }
  \midi { \tempo 4 = 120 }
}
