\version "2.26.0"
\header { title = "25   E(5, 8)" subtitle = "Main : P / PA / PA / P / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" tagline = ##f }
\paper { indent = 0 ragged-right = ##f line-width = 180\mm }
\score {
  \new RhythmicStaff { \omit Staff.Clef \time 8/8 \autoBeamOff c'8 c'4 c'4 c'8 c'4 \bar "|." }
  \layout { }
}
\score {
  \new DrumStaff \drummode { \time 8/8 wbh8 wbh4 wbh4 wbh8 wbh4 }
  \midi { \tempo 4 = 120 }
}
