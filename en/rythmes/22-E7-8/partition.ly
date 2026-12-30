\version "2.26.0"
\header { title = "27   E(7, 8)" subtitle = "Hand: PA / P / P / P / P / P / P" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" tagline = ##f }
\paper { indent = 0 ragged-right = ##f line-width = 180\mm }
\score {
  \new RhythmicStaff { \omit Staff.Clef \time 8/8 \autoBeamOff c'4 c'8 c'8 c'8 c'8 c'8 c'8 \bar "|." }
  \layout { }
}
\score {
  \new DrumStaff \drummode { \time 8/8 wbh4 wbh8 wbh8 wbh8 wbh8 wbh8 wbh8 }
  \midi { \tempo 4 = 120 }
}
