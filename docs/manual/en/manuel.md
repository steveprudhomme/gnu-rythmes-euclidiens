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

## Try the hand count with calypso

Open pattern 02 and select 60 BPM. At this speed you hear one click per second.

1. Open Gestes de la main.
2. Face your right palm towards you, thumb on the left.
3. Open the Konnakol + métronome WAV.
4. Mark the first TA with your palm.
5. On ka, touch your little finger with your thumb.
6. Return to the palm on each of the next two TA syllables.
7. Open MIDI + métronome to hear the difference between the rhythm and the pulse.

![Right palm facing you. The dot on the little finger marks the second eighth note.](../../../web/mains/1.png)

Check one cycle: palm, little finger, palm, palm. Percussion sounds on 1, 3 and 4. The click falls on 1 and 3. In longer groups continue with the ring finger, then the middle finger. This exercise adapts the opening gestures of a four-count Carnatic laghu to eighth notes. Count one gesture per eighth note, including rests.

National Council of Educational Research and Training. (n.d.). Raga and Tala. Madhurima, chap. 8, Adi Tala. https://ncert.nic.in/textbook/pdf/iemr108.pdf#page=13

## Generate a pattern and its practice files

Work in the repository root with Python 3.11 or later, LilyPond 2.26 and FFmpeg with libx264 and AAC. Put ffprobe on PATH to run the checks. The voice samples are included.

1. Install the audio dependencies.

   ```text
   python -m pip install -r requirements.txt
   ```

2. Generate the scores, MIDI, tracks and animations for pattern 02.

   ```text
   python scripts/generer.py --fiche 2
   ```

3. Play rythme-clic.wav in rythmes/02-E3-4/60-bpm.
4. To rebuild only the practice tracks and gestures for this pattern, run the practice generator.

   ```text
   python scripts/pratique.py --fiche 2
   ```

5. Generate all 80 patterns by dropping the filter.

   ```text
   python scripts/generer.py
   ```

6. Verify both sets of media.

   ```text
   python scripts/verifier.py
   ```


Result: the pattern directory contains the 120 BPM version. The 60-bpm subdirectory contains the slow version. rythme-clic.mid has separate rhythm and click tracks. WAVs with a click cover two cycles for odd-length grids. The MP4 plays four cycles.

## Rebuild the ka syllable

This procedure replaces sources/voix/ka.wav. From the repository root, place the Piper ta_IN-google-medium.onnx model and its ta_IN-google-medium.onnx.json file in build/voix.

1. Install the voice engine.

   ```text
   python -m pip install onnxruntime
   ```

2. Render the ka syllable.

   ```text
   python scripts/voix.py build/voix/ta_IN-google-medium.onnx --syllable ka
   ```

3. Listen to sources/voix/ka.wav.
4. Remix pattern 02 at both tempos.

   ```text
   python scripts/pratique.py --fiche 2
   ```


Listen to the second eighth note of the calypso at 60 BPM. You should hear ka between the first TA and the next. If the model fails to load, check that the JSON filename includes the entire model filename followed by .json. To apply the voice to all 80 patterns, run scripts/pratique.py without a filter and then rebuild the film.

## Build the workbooks, posters and site

Start with the generated patterns, Node.js and LilyPond. The capsules and their sources are in video/film/histoire.json and video/film/references-histoire.json.

1. Install the layout dependencies.

   ```text
   python -m pip install reportlab pdfrw pymupdf
   ```

2. Build both workbooks, both posters and the poster PNG.

   ```text
   python scripts/imprimes.py
   ```

3. Rebuild the web catalogue, CSV and combined LilyPond score.

   ```text
   python scripts/site.py
   ```

4. Start the local server.

   ```text
   python -m http.server 8000 --bind 127.0.0.1
   ```

5. Open http://127.0.0.1:8000 in your browser.

Result: page 2 of each workbook shows calypso with its historical capsule, linked reference and hand sequence. Page 3 covers the ti-galop. Switch versions on the shared web card 02 / 03 to compare files.

## Assemble the film and publish the manuals

On Windows, build the catalogue and workbooks before assembling the film. Install Georgia and Segoe UI. The edit uses the narration takes archived in video/film. Install pdfLaTeX with Latin Modern to build the manuals.

1. Assemble the continuous film.

   ```text
   python video/film/assembler.py
   ```

2. Copy the MP4 into the player directory in PowerShell.

   ```text
   Copy-Item build/film/Atlas-rythmique-80.mp4 video/film/ -Force
   ```

3. Generate the player and transcript.

   ```text
   python video/film/lecteur.py
   ```

4. Open the local film player and select pattern 03.
5. Generate the manuals from the DITA maps.

   ```text
   python scripts/manuel.py
   ```


Result: in the film, the click accompanies the feet at 60 BPM and then the voice at 120 BPM. The active finger follows each eighth note. Open manuel.pdf in docs/manual/fr and docs/manual/en, then find the same tutorial in manuel.md.

## Dub the film and pilot in English

From the repository root, build the French films and keep their edit directories in build/film and build/pilote. Install Beautiful Soup 4 and the production tools from the preceding chapter. Install Chatterbox Multilingual with its v3 model in a separate Python environment. The built-in voice reads consecutive sentences as one take.

1. Prepare the captions and English speech queue.

   ```text
   python scripts/english_film.py prepare
   ```

2. Generate the takes in the Chatterbox environment. To use the CPU, replace cuda with cpu.

   ```text
   python scripts/natural_voice.py --device cuda
   ```

3. Assemble the English feature.

   ```text
   python scripts/english_film.py film
   ```

4. Assemble the English pilot.

   ```text
   python scripts/english_film.py pilote
   ```

5. Align the pilot captions using faster-whisper.

   ```text
   python scripts/align_english.py pilote
   ```

6. Align the feature captions.

   ```text
   python scripts/align_english.py film
   ```

7. Rebuild both language editions of the players.

   ```text
   python scripts/english_players.py
   ```


Open pattern 03 in the French film and choose English. The English player opens at the same point and offers English and French captions. If ffprobe is outside your PATH, pass its path with --ffprobe to the film builder.

## Troubleshoot playback

If your player cuts off the start on repeat, use the MP4. Its four cycles already play in sequence.

If the MIDI plays a piano, assign a General MIDI drum kit to the track. Compare its attacks with rythme.wav.

To rebuild pattern 01, install the tools listed in the README. Run python scripts/generer.py --motif 1 from the root. Check the files in 01-E2-3 and its 60-bpm subfolder.

If you hear percussion alone, open rythme-clic.wav. At 60 BPM, count one second between clicks. On an odd grid, let the WAV play both cycles before starting again.
