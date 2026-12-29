\version "2.26.0"
\header { title = "05   Double galop   2/4" subtitle = "Main : P / P / P / P" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" tagline = ##f }
\paper { indent = 0 ragged-right = ##f line-width = 180\mm }
\score {
  \new RhythmicStaff { \omit Staff.Clef \time 2/4 \autoBeamOff c'8->^"D" c'8^"G" c'8^"Dp" c'8^"G" \bar "|." }
  \layout { }
}
\score {
  \new DrumStaff \drummode { \time 2/4 bd8-> wbl8 wbh8 wbl8 }
  \midi { \tempo 4 = 120 }
}
