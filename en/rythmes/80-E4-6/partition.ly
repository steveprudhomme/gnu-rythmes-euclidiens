\version "2.26.0"
\header { title = "11   Waltz step in 3/4   3/4" subtitle = "Hand: PA / PA / P / P" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" tagline = ##f }
\paper { indent = 0 ragged-right = ##f line-width = 180\mm }
\score {
  \new RhythmicStaff { \omit Staff.Clef \time 3/4 \autoBeamOff c'4->^"D" c'4^"D" c'8^"D" c'8^"G" \bar "|." }
  \layout { }
}
\score {
  \new DrumStaff \drummode { \time 3/4 bd4-> bd4 bd8 wbl8 }
  \midi { \tempo 4 = 120 }
}
