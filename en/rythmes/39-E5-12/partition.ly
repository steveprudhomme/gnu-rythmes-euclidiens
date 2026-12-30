\version "2.26.0"
\header { title = "44   E(5, 12)" subtitle = "Hand: PA / PAR / PA / PAR / PA" subsubtitle = "Adapted exercise: P palm, A little finger, R ring finger, M middle finger" tagline = ##f }
\paper { indent = 0 ragged-right = ##f line-width = 180\mm }
\score {
  \new RhythmicStaff { \omit Staff.Clef \time 12/8 \autoBeamOff c'4 c'4. c'4 c'4. c'4 \bar "|." }
  \layout { }
}
\score {
  \new DrumStaff \drummode { \time 12/8 wbh4 wbh4. wbh4 wbh4. wbh4 }
  \midi { \tempo 4 = 120 }
}
