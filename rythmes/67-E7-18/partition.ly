\version "2.26.0"
\header { title = "72   E(7, 18)" tagline = ##f }
\paper { indent = 0 ragged-right = ##f line-width = 180\mm }
\score {
  \new RhythmicStaff { \omit Staff.Clef \time 18/8 \autoBeamOff c'4. c'4 c'4. c'4 c'4. c'4 c'4. \bar "|." }
  \layout { }
}
\score {
  \new DrumStaff \drummode { \time 18/8 wbh4. wbh4 wbh4. wbh4 wbh4. wbh4 wbh4. }
  \midi { \tempo 4 = 120 }
}
