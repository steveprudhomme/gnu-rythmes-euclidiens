"""Render the Tamil syllable bank from the Piper ta_IN-google-medium model."""
import argparse
import json
from pathlib import Path
import wave

import numpy as np

# Use the model's phoneme inventory directly to avoid letter-name readings.
PHONES = {"ta-accent": "tˈaː", "ta": "tˈaː", "ka": "kˈaː", "ki": "kˈiː", "di": "dˈiː", "mi": "mˈiː"}

def main():
    import onnxruntime as ort
    parser = argparse.ArgumentParser()
    parser.add_argument("model", type=Path, help="ta_IN-google-medium.onnx, next to its .json")
    parser.add_argument("--syllable", choices=PHONES, action="append", help="Regenerate only this syllable (repeatable)")
    args = parser.parse_args()
    config = json.loads(Path(str(args.model)+".json").read_text(encoding="utf8"))
    assert config["language"]["code"] == "ta_IN"
    ids = config["phoneme_id_map"]
    session = ort.InferenceSession(str(args.model), providers=["CPUExecutionProvider"])
    dest = Path(__file__).resolve().parents[1] / "sources" / "voix"
    rate = config["audio"]["sample_rate"]
    for name in args.syllable or PHONES:
        phones = PHONES[name]
        sequence = ids["^"] + ids["_"]
        for phone in phones:
            sequence += ids[phone] + ids["_"]
        sequence += ids["$"]
        data = {"input": np.array([sequence], dtype=np.int64),
                "input_lengths": np.array([len(sequence)],dtype=np.int64),
                "scales": np.array([0.45,1.05,0.30],dtype=np.float32),
                "sid": np.array([0],dtype=np.int64)}
        sound = session.run(None,data)[0].ravel()
        nonquiet = np.flatnonzero(abs(sound) > max(abs(sound))*0.009)
        sound = sound[max(0,nonquiet[0]-100):nonquiet[-1]+150]
        pcm = (sound * (26000 / max(abs(sound)))).astype("<i2")
        with wave.open(str(dest/(name+".wav")), "wb") as wav:
            wav.setparams((1,2,rate,0,"NONE","none"))
            wav.writeframes(pcm.tobytes())
        print(name, round(len(pcm)/rate,3))

if __name__ == "__main__":
    main()
