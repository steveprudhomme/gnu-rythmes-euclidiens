\version "2.26.0"
\header { title = "34   E(5, 9)" subtitle = "Hand: PA / PA / P / PA / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" tagline = ##f }
\paper { indent = 0 ragged-right = ##f line-width = 180\mm }
\score {
  \new RhythmicStaff { \omit Staff.Clef \time 9/8 \autoBeamOff c'4 c'4 c'8 c'4 c'4 \bar "|." }
  \layout { }
}
\score {
  \new DrumStaff \drummode { \time 9/8 wbh4 wbh4 wbh8 wbh4 wbh4 }
  \midi { \tempo 4 = 120 }
}
