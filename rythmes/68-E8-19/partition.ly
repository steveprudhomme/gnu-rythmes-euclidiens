\version "2.26.0"
\header { title = "73   E(8, 19)" subtitle = "Main : PA / PA / PAR / PA / PA / PAR / PA / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" tagline = ##f }
\paper { indent = 0 ragged-right = ##f line-width = 180\mm }
\score {
  \new RhythmicStaff { \omit Staff.Clef \time 19/8 \autoBeamOff c'4 c'4 c'4. c'4 c'4 c'4. c'4 c'4. \bar "|." }
  \layout { }
}
\score {
  \new DrumStaff \drummode { \time 19/8 wbh4 wbh4 wbh4. wbh4 wbh4 wbh4. wbh4 wbh4. }
  \midi { \tempo 4 = 120 }
}
