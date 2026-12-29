\version "2.26.0"
\header { title = "10   Pas ternaire en 6/8   6/8" subtitle = "Main : PA / P / PA / P" subsubtitle = "Exercice adapté : P paume, A auriculaire, R annulaire, M majeur" tagline = ##f }
\paper { indent = 0 ragged-right = ##f line-width = 180\mm }
\score {
  \new RhythmicStaff { \omit Staff.Clef \time 6/8 \autoBeamOff c'4->^"D" c'8^"G" c'4->^"D" c'8^"G" \bar "|." }
  \layout { }
}
\score {
  \new DrumStaff \drummode { \time 6/8 bd4-> wbl8 bd4-> wbl8 }
  \midi { \tempo 4 = 120 }
}
