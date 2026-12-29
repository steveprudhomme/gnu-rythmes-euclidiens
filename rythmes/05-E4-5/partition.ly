\version "2.26.0"
\header { title = "08   E(4, 5)" subtitle = "Main : P / P / P / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" tagline = ##f }
\paper { indent = 0 ragged-right = ##f line-width = 180\mm }
\score {
  \new RhythmicStaff { \omit Staff.Clef \time 5/8 \autoBeamOff c'8 c'8 c'8 c'4 \bar "|." }
  \layout { }
}
\score {
  \new DrumStaff \drummode { \time 5/8 wbh8 wbh8 wbh8 wbh4 }
  \midi { \tempo 4 = 120 }
}
