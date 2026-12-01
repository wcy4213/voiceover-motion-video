#!/usr/bin/env python3
"""Chain Veo 3.1 Extend hops into one continuous talking-head take.

Each spoken line becomes one 7-second Extend from the previous clip, so camera, light, wardrobe and voice carry over.
A failed poll is resumed, never resubmitted (resubmitting bills the shot again). RAI blocks stop the chain.

segments.json:
  {"seed": "seed.mp4",
   "character": "same man, same clothes, same light and framing",
   "room": "Quiet study, morning window light.",
   "negative": "subtitles, captions, on-screen text, extra people",
   "segments": [{"id": 1, "text": "Should I move my 401(k) to cash? ..."}, ...]}

usage: python3 extend_chain.py segments.json out_dir/
"""
import json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
spec_path, out_dir = sys.argv[1], sys.argv[2]
spec = json.load(open(spec_path))
base_dir = os.path.dirname(os.path.abspath(spec_path))
os.makedirs(out_dir, exist_ok=True)

CONT = f"Continue the same handheld vertical phone shot in the same place, {spec['character']}."
prev = os.path.join(base_dir, spec["seed"])
for s in spec["segments"]:
    out = os.path.join(out_dir, f"s{s['id']:02d}.mp4")
    if os.path.exists(out):
        prev = out
        continue
    # End every line on a closed-mouth listening beat: those 1-2 s become free "listen" shots in the edit,
    # and the next hop never starts from silence (silent tails make the voice drift).
    prompt = (f"{CONT} He keeps talking to the person holding the phone, in the same voice, clear lip sync. "
              f"He says: \"{s['text']}\" Then he stops talking, keeps his lips closed and looks at her, waiting. "
              f"{spec['room']} No subtitles or on-screen text.")
    op = out[:-4] + ".operation.json"
    for attempt in range(8):
        cmd = [sys.executable, os.path.join(HERE, "veo_gen.py"), "--output", out]
        if os.path.exists(op):
            cmd += ["--resume"]
        else:
            cmd += ["--duration", "7", "--extend", prev, "--negative", spec.get("negative", ""), "--prompt", prompt]
        r = subprocess.run(cmd, capture_output=True, text=True)
        print(f"[s{s['id']:02d}] attempt {attempt + 1}: {(r.stdout + r.stderr)[-200:].strip()}", flush=True)
        if os.path.exists(out):
            break
        if "usage guidelines" in r.stdout + r.stderr:
            sys.exit(f"RAI blocked at s{s['id']:02d}; rewrite the line")
        time.sleep(20 + 20 * attempt)
    if not os.path.exists(out):
        sys.exit(f"failed at s{s['id']:02d}")
    prev = out
print("chain done:", out_dir)
