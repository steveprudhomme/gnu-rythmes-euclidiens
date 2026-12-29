\version "2.26.0"
\header { title = "02   E(3, 4)" subtitle = "Main : PA / P / P" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" tagline = ##f }
\paper { indent = 0 ragged-right = ##f line-width = 180\mm }
\score {
  \new RhythmicStaff { \omit Staff.Clef \time 4/8 \autoBeamOff c'4 c'8 c'8 \bar "|." }
  \layout { }
}
\score {
  \new DrumStaff \drummode { \time 4/8 wbh4 wbh8 wbh8 }
  \midi { \tempo 4 = 120 }
}
