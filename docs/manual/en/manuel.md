# Euclidean rhythms handbook

## Play your first cycle

Open 01-E2-3 in the rythmes folder. Play rythme-4x.mp4. Count “one, two, three” four times.

Clap on one and three. Keep your hand raised on two. Across the loop boundary, three and one give two consecutive hits.

Play konnakol-4x.mp4. Say “TA ka / TA”. The slash separates groups. Each syllable takes one step.

## Practise a catalogue rhythm

Find its name in INDEX.md. Follow its number to open the folder. Several names may share one grid.

Open graphique.png. Start at point 1 at the top. Move clockwise. Clap at each filled dot.

Import rythme.mid into a drum track. Select General MIDI percussion channel 10. To layer the WAV, set the tempo to the selected 60 or 120 BPM and align both files at the start.

In the web atlas, find a name, choose 60 or 120 BPM and open a preview. The arrow downloads the file. The Tamil voice accents TA at the start of the group.

## Read the notation and files

E(k, n) means k hits in n steps. Each step lasts one eighth note, lasting 0.5 seconds at 60 BPM or 0.25 seconds at 120 BPM. Workbook numbers distinguish grids with the same dimensions.

In partition.ly each note lasts from one hit to the next. The PNG shows the engraved LilyPond score. The MIDI plays wood-block hits.

The percussion WAV covers one cycle. A quarter-note metronome accompanies the konnakol. For patterns with an odd number of eighth notes, the vocal WAV spans two cycles to keep the click steady across repeats. Both WAV files use 24 kHz mono PCM. Each MP4 plays four cycles. The SVG stays sharp when enlarged.

One step is TA. Two steps are TA ka, three are TA ki ta and four are TA ka di mi. Capitals mark the hit.

## Understand the grid

A 1 marks a hit and a 0 marks a step without a hit. Grid 101 places two hits in three steps.

Moving the starting point changes the numbered positions. The project preserves the catalogue’s rotations and names. The synthetic recitation helps you practise spacing.

The table lists traditions, interpretations and sources for each entry. Each exercise isolates one rhythmic cell.

## Troubleshoot playback

If your player cuts off the start on repeat, use the MP4. Its four cycles already play in sequence.

If the MIDI plays a piano, assign a General MIDI drum kit to the track. Compare its attacks with rythme.wav.

To rebuild pattern 01, install the tools listed in the README. Run python scripts/generer.py --motif 1 from the root. Check the files in 01-E2-3 and its 60-bpm subfolder.
