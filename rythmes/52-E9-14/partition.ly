\version "2.26.0"
\header { title = "57   E(9, 14)" subtitle = "Main : P / PA / P / PA / P / PA / P / PA / PA" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" tagline = ##f }
\paper { indent = 0 ragged-right = ##f line-width = 180\mm }
\score {
  \new RhythmicStaff { \omit Staff.Clef \time 14/8 \autoBeamOff c'8 c'4 c'8 c'4 c'8 c'4 c'8 c'4 c'4 \bar "|." }
  \layout { }
}
\score {
  \new DrumStaff \drummode { \time 14/8 wbh8 wbh4 wbh8 wbh4 wbh8 wbh4 wbh8 wbh4 wbh4 }
  \midi { \tempo 4 = 120 }
}
