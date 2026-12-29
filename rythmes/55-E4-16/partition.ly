\version "2.26.0"
\header { title = "60   E(4, 16)" subtitle = "Main : PARM / PARM / PARM / PARM" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" tagline = ##f }
\paper { indent = 0 ragged-right = ##f line-width = 180\mm }
\score {
  \new RhythmicStaff { \omit Staff.Clef \time 16/8 \autoBeamOff c'2 c'2 c'2 c'2 \bar "|." }
  \layout { }
}
\score {
  \new DrumStaff \drummode { \time 16/8 wbh2 wbh2 wbh2 wbh2 }
  \midi { \tempo 4 = 120 }
}
