"""Uno Ep1 music audition: cold open (0-32 s) + outro with each candidate track (uno/video/assets/music_candidates, gitignored mp3s).
Run from the repo root with .venv python; output uno/video/ep01/build/music_samples/."""
import sys, json, subprocess
from pathlib import Path
import numpy as np
sys.path.insert(0, 'tools')
import music, build
EP = Path('uno/video/ep01'); B = EP / 'build'
OUT = B / 'music_samples'; OUT.mkdir(exist_ok=True)
SR = build.SR
cands = {'A_Intergalactic': 'Intergalactic', 'B_Revive_The_Light': 'Revive The Light', 'C_Sizzr': 'Sizzr'}
D = Path('uno/video/assets/music_candidates')
sched = json.loads((B / 'schedule.json').read_text(encoding='utf-8'))
voice = np.zeros(int((sched['duration'] + 1) * SR), dtype=np.float32)
for sid, s in sched['segments'].items():
    a = build.decode(B / 'audio' / f'{sid}.mp3'); i = int(s['start'] * SR); voice[i:i + len(a)] += a
fx = build.decode(B / 'sfx.wav')[:len(voice)]; voice[:len(fx)] += fx
win = music.windows(EP, sched)
for tag, name in cands.items():
    if (OUT / f'uno_music_{tag}.mp4').exists(): continue
    f = next(D.glob(name + ' - *.mp3'))
    music.track = lambda f=f: f
    buf = music.mix(voice.copy(), SR, build.decode, level=0.08, fade_in=1.0, win=win)
    buf = buf / (np.max(np.abs(buf)) or 1) * 0.89
    wav = OUT / f'{tag}.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', str(wav)],
                   input=(buf * 32767).astype(np.int16).tobytes(), check=True)
    mp4 = OUT / f'uno_music_{tag}.mp4'
    fc = ('[0:v]split[s1][s2];[1:a]asplit[t1][t2];[s1]trim=0:32,setpts=PTS-STARTPTS[v1];[t1]atrim=0:32,asetpts=PTS-STARTPTS[a1];'
          '[s2]trim=474:496.3,setpts=PTS-STARTPTS[v2];[t2]atrim=474:496.3,asetpts=PTS-STARTPTS[a2];'
          '[v1][a1][v2][a2]concat=n=2:v=1:a=1[v][ar];[ar]loudnorm=I=-14:TP=-1.5[a];[v]scale=1280:720[vo]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(B / 'video.mp4'), '-i', str(wav), '-filter_complex', fc,
                    '-map', '[vo]', '-map', '[a]', '-c:v', 'libx264', '-crf', '26', '-preset', 'fast', '-c:a', 'aac', '-b:a', '160k',
                    str(mp4)], check=True)
    print(mp4, round(mp4.stat().st_size / 1e6, 1), 'MB', flush=True)
