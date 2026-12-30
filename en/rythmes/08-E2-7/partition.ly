\version "2.26.0"
\header { title = "13   E(2, 7)" subtitle = "Hand: PAR / PARM" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" tagline = ##f }
\paper { indent = 0 ragged-right = ##f line-width = 180\mm }
\score {
  \new RhythmicStaff { \omit Staff.Clef \time 7/8 \autoBeamOff c'4. c'2 \bar "|." }
  \layout { }
}
\score {
  \new DrumStaff \drummode { \time 7/8 wbh4. wbh2 }
  \midi { \tempo 4 = 120 }
}
