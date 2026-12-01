#!/usr/bin/env python3
"""Take QA: specs + English transcript (faster-whisper) + speaker similarity vs. the seed voice (CAM++) + 5-frame sheet.
Catches voice drift between Extend hops (similarity < ~0.8 usually sounds like a different person).

usage: python3 eval_take.py take.mp4 --ref-audio seed.wav
writes <name>_eval.json and <name>_sheet.png
"""
import argparse, json, subprocess
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("video", type=Path)
ap.add_argument("--ref-audio", type=Path, required=True)
a = ap.parse_args()
v = a.video.resolve(); stem = v.with_suffix("")

probe = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,r_frame_rate",
                                   "-of", "json", str(v)], capture_output=True, text=True, check=True).stdout)
dur = float(probe["format"]["duration"])
vs = next(s for s in probe["streams"] if s["codec_type"] == "video")
has_audio = any(s["codec_type"] == "audio" for s in probe["streams"])

res = {"file": str(v), "duration": round(dur, 2), "size": f'{vs["width"]}x{vs["height"]}', "fps": vs["r_frame_rate"], "audio": has_audio}

# 5-frame contact sheet
ts = [0.3, dur * 0.25, dur * 0.5, dur * 0.75, max(dur - 0.3, 0)]
frames = []
for i, t in enumerate(ts):
    f = Path(f"{stem}_f{i}.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(v), "-frames:v", "1", "-vf", "scale=360:-2", str(f)], check=True)
    frames.append(f)
sheet = Path(f"{stem}_sheet.png")
subprocess.run(["ffmpeg", "-v", "error", "-y", *sum([["-i", str(f)] for f in frames], []), "-filter_complex", f"hstack=inputs={len(frames)}", str(sheet)], check=True)
for f in frames: f.unlink()
res["sheet"] = str(sheet)

if has_audio:
    wav = Path(f"{stem}.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(v), "-ac", "1", "-ar", "16000", str(wav)], check=True)
    from faster_whisper import WhisperModel
    segs, _ = WhisperModel("small.en", compute_type="int8").transcribe(str(wav))
    res["transcript"] = " ".join(s.text.strip() for s in segs)
    from funasr import AutoModel
    sv = AutoModel(model="iic/speech_campplus_sv_zh-cn_16k-common", disable_update=True)
    import numpy as np
    def emb(p):
        e = sv.generate(input=str(p))[0]["spk_embedding"]
        e = np.asarray(e.cpu() if hasattr(e, "cpu") else e).reshape(-1)
        return e / np.linalg.norm(e)
    res["speaker_sim_vs_ref"] = round(float(emb(wav) @ emb(a.ref_audio)), 3)
    res["ref_audio"] = str(a.ref_audio)

Path(f"{stem}_eval.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
print(json.dumps(res, indent=2, ensure_ascii=False))
