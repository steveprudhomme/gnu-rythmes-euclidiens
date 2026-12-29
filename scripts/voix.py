"""Create the five bundled practice syllables using eSpeak NG (French)."""
import argparse
import ctypes as ct
from pathlib import Path
import wave

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("library", help="eSpeak NG shared library")
    parser.add_argument("data_parent", help="Directory containing espeak-ng-data")
    args = parser.parse_args()
    engine = ct.CDLL(args.library)
    rate = engine.espeak_Initialize(2, 0, args.data_parent.encode(), 0)
    if rate <= 0 or engine.espeak_SetVoiceByName(b"fr") != 0:
        raise RuntimeError("French voice unavailable")
    chunks = []
    callback_type = ct.CFUNCTYPE(ct.c_int, ct.c_void_p, ct.c_int, ct.c_void_p)
    @callback_type
    def collect(pointer, count, events):
        if pointer and count:
            chunks.append(ct.string_at(pointer, 2 * count))
        return 0
    engine.espeak_SetSynthCallback(collect)
    dest = Path(__file__).resolve().parents[1] / "sources" / "voix"
    dest.mkdir(parents=True, exist_ok=True)
    for word in ("ta", "ka", "ki", "di", "mi"):
        chunks.clear()
        phrase = f"[[{word}]]".encode()
        if engine.espeak_Synth(phrase, len(phrase)+1, 0, 1, 0, 0x101, None, None):
            raise RuntimeError(word)
        with wave.open(str(dest / (word + ".wav")), "wb") as output:
            output.setparams((1, 2, rate, 0, "NONE", "none"))
            output.writeframes(b"".join(chunks))
    engine.espeak_Terminate()

if __name__ == "__main__":
    main()
