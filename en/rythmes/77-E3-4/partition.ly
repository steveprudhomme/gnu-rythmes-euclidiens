\version "2.26.0"
\header { title = "04   Tic-et-tac   2/4" subtitle = "Hand: P / P / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" tagline = ##f }
\paper { indent = 0 ragged-right = ##f line-width = 180\mm }
\score {
  \new RhythmicStaff { \omit Staff.Clef \time 2/4 \autoBeamOff c'8^"Dp" c'8^"G" c'4->^"Dt" \bar "|." }
  \layout { }
}
\score {
  \new DrumStaff \drummode { \time 2/4 wbh8 wbl8 tomfl4-> }
  \midi { \tempo 4 = 120 }
}
