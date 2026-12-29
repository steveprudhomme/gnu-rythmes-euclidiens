\version "2.26.0"
\header { title = "30   E(7, 9)" tagline = ##f }
\paper { indent = 0 ragged-right = ##f line-width = 180\mm }
\score {
  \new RhythmicStaff { \omit Staff.Clef \time 9/8 \autoBeamOff c'4 c'8 c'8 c'4 c'8 c'8 c'8 \bar "|." }
  \layout { }
}
\score {
  \new DrumStaff \drummode { \time 9/8 wbh4 wbh8 wbh8 wbh4 wbh8 wbh8 wbh8 }
  \midi { \tempo 4 = 120 }
}
