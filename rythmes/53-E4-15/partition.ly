\version "2.26.0"
\header { title = "58   E(4, 15)" subtitle = "Main : PARM / PARM / PARM / PAR" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" tagline = ##f }
\paper { indent = 0 ragged-right = ##f line-width = 180\mm }
\score {
  \new RhythmicStaff { \omit Staff.Clef \time 15/8 \autoBeamOff c'2 c'2 c'2 c'4. \bar "|." }
  \layout { }
}
\score {
  \new DrumStaff \drummode { \time 15/8 wbh2 wbh2 wbh2 wbh4. }
  \midi { \tempo 4 = 120 }
}
