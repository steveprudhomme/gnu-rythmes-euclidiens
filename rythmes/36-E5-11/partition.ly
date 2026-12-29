\version "2.26.0"
\header { title = "36   E(5, 11)" tagline = ##f }
\paper { indent = 0 ragged-right = ##f line-width = 180\mm }
\score {
  \new RhythmicStaff { \omit Staff.Clef \time 11/8 \autoBeamOff c'4 c'4 c'4 c'4 c'4. \bar "|." }
  \layout { }
}
\score {
  \new DrumStaff \drummode { \time 11/8 wbh4 wbh4 wbh4 wbh4 wbh4. }
  \midi { \tempo 4 = 120 }
}
