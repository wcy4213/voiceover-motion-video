#!/usr/bin/env python3
"""Veo 3.1 on Vertex AI (Gemini API family) for digital-human shots: 9:16, native audio, people allowed,
reference images to lock a character, first/last frame, and 7-second Extend.

Auth = Application Default Credentials (gcloud auth application-default login). Set GOOGLE_CLOUD_PROJECT.
Examples:
  python3 veo_gen.py --prompt "..." --ref refs/a.png --ref refs/b.png --output out/take1.mp4
  python3 veo_gen.py --extend out/take1.mp4 --prompt "..." --output out/take1_ext.mp4
  python3 veo_gen.py --output out/take1.mp4 --resume
"""

import argparse
import os
import json
import mimetypes
from pathlib import Path
import sys
import time

import google.auth
from google.auth.transport.requests import Request
from google import genai
from google.genai import types


def img(path):
    p = Path(path)
    return types.Image(image_bytes=p.read_bytes(), mime_type=mimetypes.guess_type(p.name)[0] or "image/png")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--project", default=os.environ.get("GOOGLE_CLOUD_PROJECT"))
    ap.add_argument("--location", default="us-central1")
    ap.add_argument("--model", default="veo-3.1-generate-001")
    ap.add_argument("--prompt", default="")
    ap.add_argument("--negative", default="")
    ap.add_argument("--duration", type=int, choices=[4, 6, 7, 8], default=8, help="4/6/8 for new shots; --extend only accepts 7")
    ap.add_argument("--aspect", default="9:16", choices=["9:16", "16:9"])
    ap.add_argument("--resolution", default="1080p", choices=["720p", "1080p"])
    ap.add_argument("--no-audio", action="store_true")
    ap.add_argument("--person", default="allow_adult", choices=["allow_adult", "dont_allow", "allow_all"])
    ap.add_argument("--ref", action="append", default=[], help="reference image(s), up to 3, to lock a character/prop")
    ap.add_argument("--first", help="first frame (image-to-video)")
    ap.add_argument("--last", help="last frame (with --first)")
    ap.add_argument("--extend", help="existing mp4 to extend")
    ap.add_argument("--n", type=int, default=1, help="takes per call (1-4)")
    ap.add_argument("--seed", type=int)
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--resume", action="store_true")
    a = ap.parse_args()

    if not a.project and not a.resume:
        raise SystemExit("set GOOGLE_CLOUD_PROJECT or pass --project")
    out = a.output.resolve()
    state_path = out.with_suffix(".operation.json")
    state = json.loads(state_path.read_text()) if a.resume else None
    if state:
        a.project, a.location, a.model = state["project"], state["location"], state["model"]
    elif out.exists():
        raise FileExistsError(f"{out} exists, pick another --output")
    elif state_path.exists():
        raise FileExistsError(f"unfinished job {state_path}, use --resume")
    elif not a.prompt:
        raise SystemExit("--prompt is required")

    creds, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/cloud-platform"], quota_project_id=a.project)
    creds.refresh(Request())
    print(f"ADC ready. {a.project} / {a.location} / {a.model}", flush=True)

    with genai.Client(vertexai=True, project=a.project, location=a.location, credentials=creds,
                      http_options=types.HttpOptions(api_version="v1")) as client:
        if state:
            op = types.GenerateVideosOperation(name=state["operation_name"])
        else:
            cfg = dict(number_of_videos=a.n, duration_seconds=a.duration, aspect_ratio=a.aspect,
                       resolution=a.resolution, generate_audio=not a.no_audio, person_generation=a.person)
            if a.negative: cfg["negative_prompt"] = a.negative
            if a.seed is not None: cfg["seed"] = a.seed
            if a.ref:
                cfg["reference_images"] = [types.VideoGenerationReferenceImage(image=img(r), reference_type="asset") for r in a.ref[:3]]
            if a.last: cfg["last_frame"] = img(a.last)
            src = dict(prompt=a.prompt)
            if a.first: src["image"] = img(a.first)
            if a.extend:
                vp = Path(a.extend)
                src["video"] = types.Video(video_bytes=vp.read_bytes(), mime_type="video/mp4")
            config = types.GenerateVideosConfig(**cfg)
            print(f"submit {a.duration}s {a.aspect} {a.resolution} audio={not a.no_audio} refs={len(a.ref)} first={bool(a.first)} extend={bool(a.extend)}", flush=True)
            op = client.models.generate_videos(model=a.model, source=types.GenerateVideosSource(**src), config=config)
            out.parent.mkdir(parents=True, exist_ok=True)
            state_path.write_text(json.dumps({"operation_name": op.name, "project": a.project, "location": a.location,
                                              "model": a.model, "prompt": a.prompt, "refs": a.ref, "first": a.first,
                                              "extend": a.extend, "config": config.model_dump(exclude_none=True, exclude={"reference_images", "last_frame"})},
                                             indent=2, ensure_ascii=False))
        print("Operation:", op.name, flush=True)
        deadline = time.monotonic() + 1200
        while not op.done:
            if time.monotonic() >= deadline:
                raise TimeoutError("still processing, continue with --resume")
            time.sleep(15)
            op = client.operations.get(op)
            print("done" if op.done else "processing...", flush=True)
        if op.error:
            raise RuntimeError(json.dumps(op.error, ensure_ascii=False, default=str))
        res = op.response
        if not res or not res.generated_videos:
            raise RuntimeError(f"No video. filter reasons: {getattr(res, 'rai_media_filtered_reasons', None)}")
        for i, gv in enumerate(res.generated_videos):
            v = gv.video
            if not v or not v.video_bytes:
                print(f"[{i}] no inline bytes, uri={getattr(v, 'uri', None)}"); continue
            p = out if i == 0 else out.with_name(f"{out.stem}_{i}{out.suffix}")
            p.write_bytes(v.video_bytes)
            print(f"Saved: {p} ({p.stat().st_size:,} bytes)", flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"{type(e).__name__}: {e}", file=sys.stderr)
        sys.exit(1)
