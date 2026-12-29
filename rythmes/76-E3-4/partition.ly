\version "2.26.0"
\header { title = "03   Ti-galop de reel   2/4" subtitle = "Main : PA / P / P" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" tagline = ##f }
\paper { indent = 0 ragged-right = ##f line-width = 180\mm }
\score {
  \new RhythmicStaff { \omit Staff.Clef \time 2/4 \autoBeamOff c'4->^"D" c'8^"Dp" c'8^"G" \bar "|." }
  \layout { }
}
\score {
  \new DrumStaff \drummode { \time 2/4 bd4-> wbh8 wbl8 }
  \midi { \tempo 4 = 120 }
}
