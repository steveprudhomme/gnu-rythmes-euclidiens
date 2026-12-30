"""Synthesize the English narration cues using the local Piper CLI and voice."""
import argparse,json,subprocess
from pathlib import Path

def render(executable,model,folder):
    lines=json.loads((folder/'lines.json').read_text(encoding='utf8'))
    records=[{'text':line,'output_file':str(folder/f'{i:03}.wav')} for i,line in enumerate(lines)]
    data=''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in records)
    subprocess.run([executable,'--espeak_data',str(Path(executable).parent/'espeak-ng-data'),'--model',model,'--json-input','--length_scale','0.96'],input=data.encode('utf8'),check=True)
    for row in records:
        if Path(row['output_file']).stat().st_size<1000:raise ValueError(row['output_file'])
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('executable');p.add_argument('model');p.add_argument('folder',type=Path);a=p.parse_args()
    render(a.executable,a.model,a.folder)
