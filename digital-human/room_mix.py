"""Same-room voice mix for two-voice digital-human dialogues (Veo on-camera voice + off-camera cloned voice).
Veo audio has 1-2 broadband micro-clicks per second, occasional clipping and is bone-dry; a clean TTS laid on top sounds like a different planet.
Chain: declip -> declick -> degrain (3.5k+ transient flattening) -> synthetic room IR per scene -> one shared phone-mic EQ for both voices.
Use: from room_mix import dad_chain, kid_chain, load  (48 kHz mono float)"""
import tempfile
import numpy as np, soundfile as sf, subprocess, os
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve, stft, istft
SR = 48000
# per-scene room: RT60 s / early reflections (ms, gain) / on-camera wet dB / off-camera wet dB (the off-camera voice holds the phone, so less reverb, same room)
SCENES = {
    "living":  {"rt60": 0.55, "er": [(3.5, .55), (7.8, .42), (12.5, .33), (17.9, .26), (24.0, .2), (31.0, .15)], "wet_dad": -8.0, "wet_kid": -15.0, "hf_damp": 0.55},
    "study":  {"rt60": 0.45, "er": [(4.2, .5), (9.1, .38), (14.0, .3), (20.5, .22), (27.0, .16)], "wet_dad": -9.0, "wet_kid": -16.0, "hf_damp": 0.6},
    "garage": {"rt60": 0.75, "er": [(5.0, .55), (11.0, .45), (18.5, .34), (26.0, .26), (35.0, .18), (46.0, .12)], "wet_dad": -7.5, "wet_kid": -14.0, "hf_damp": 0.5},  # garage: hard walls, longer tail
    "porch": {"rt60": 0.3, "er": [(6.0, .5), (11.5, .3), (19.0, .16), (28.0, .1)], "wet_dad": -10.0, "wet_kid": -16.0, "hf_damp": 0.7},  # porch: only the house wall reflects
}

def load(p, sr=SR):
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(f'ffmpeg -v error -y -i "{p}" -ac 1 -ar {sr} -c:a pcm_f32le {tmp}', shell=True, check=True)
    a, _ = sf.read(tmp, dtype="float64"); return a

def make_ir(scene, seed=3):
    S = SCENES[scene]; rng = np.random.default_rng(seed); n = int(SR * S["rt60"] * 1.3); t = np.arange(n) / SR
    tail = rng.standard_normal(n) * np.exp(-6.91 * t / S["rt60"])            # -60 dB @ rt60
    # highs decay faster: split the tail in two bands
    lo = sosfilt(butter(2, 2500, "lp", fs=SR, output="sos"), tail)
    hi = sosfilt(butter(2, 2500, "hp", fs=SR, output="sos"), tail) * np.exp(-6.91 * t / (S["rt60"] * S["hf_damp"]))
    tail = lo + hi; tail[: int(0.004 * SR)] *= np.linspace(0, 1, int(0.004 * SR))
    ir = np.zeros(n); ir[0] = 1.0                                              # wet only; dry is added in room()
    for ms, g in S["er"]:
        k = int(ms * SR / 1000); ir[k] += g * (1 if rng.random() > .3 else -1)
    ir[0] = 0.0
    ir += tail * 0.18
    ir = sosfilt(butter(1, 6500, "lp", fs=SR, output="sos"), ir)              # walls absorb highs
    return ir / np.sqrt(np.sum(ir ** 2))

def phone_mic(x):
    x = sosfiltfilt(butter(2, 95, "hp", fs=SR, output="sos"), x)
    x = sosfiltfilt(butter(4, 11500, "lp", fs=SR, output="sos"), x)           # same bandwidth for both voices
    return x

def declick(x, k=4.5, half_ms=1.5):
    """broadband micro-clicks: where the 1 ms envelope above 3 kHz exceeds k x the +-30 ms local median, crossfade to a 2.5 kHz low-passed copy"""
    from scipy.ndimage import median_filter
    hp = sosfiltfilt(butter(4, 3000, "hp", fs=SR, output="sos"), x); lp = sosfiltfilt(butter(4, 2500, "lp", fs=SR, output="sos"), x)
    F = 48; n = len(x) // F; env = np.sqrt((hp[: n * F].reshape(n, F) ** 2).mean(1))
    med = median_filter(env, size=61, mode="nearest"); floor = np.percentile(env, 20)
    hits = np.where((env > k * med) & (env > 3 * floor))[0]
    w = np.zeros(len(x)); h = int(half_ms * SR / 1000)
    win = np.hanning(2 * (F + 2 * h))
    for i in hits:
        c0 = i * F - h; seg = win
        a0 = max(0, c0); a1 = min(len(x), c0 + len(seg)); w[a0:a1] = np.maximum(w[a0:a1], seg[a0 - c0: a1 - c0])
    return x * (1 - w) + lp * w, len(hits)

def degrain(x):
    """grainy highs: per-bin temporal median limiting above 3.5 kHz; steady s/sh untouched"""
    x = x.copy(); pk = np.abs(x).max()
    f, t, Z = stft(x, SR, nperseg=1024, noverlap=1024 - 240)
    M = np.abs(Z); P = np.angle(Z); hb = f > 3500
    from scipy.ndimage import median_filter
    med = median_filter(M[hb], size=(1, 7), mode="nearest")
    lim = np.minimum(M[hb], 1.8 * med); M[hb] = lim
    # gentle shelf: -3 dB at 6 kHz ramping to -6 dB at 10 kHz
    g = np.ones_like(f); g[f > 6000] = 10 ** (-(3 + 3 * np.clip((f[f > 6000] - 6000) / 4000, 0, 1)) / 20); M *= g[:, None]
    _, y = istft(M * np.exp(1j * P), SR, nperseg=1024, noverlap=1024 - 240); y = y[: len(x)]
    if len(y) < len(x): y = np.pad(y, (0, len(x) - len(y)))
    return y

def room(x, scene, who):
    S = SCENES[scene]; ir = make_ir(scene); wet = fftconvolve(x, ir)[: len(x) + len(ir)]
    dry = np.pad(x, (0, len(wet) - len(x)))
    g = 10 ** (S["wet_dad" if who == "dad" else "wet_kid"] / 20)
    # match wet energy to dry, then apply wet dB
    wet *= np.sqrt(np.sum(x ** 2) / (np.sum(wet ** 2) + 1e-12)) * g
    return dry + wet

def declip(p_in, p_out):
    subprocess.run(f'ffmpeg -v error -y -i "{p_in}" -ac 1 -ar {SR} -af "volume=0.9,adeclip" -c:a pcm_f32le "{p_out}"', shell=True, check=True)

def dad_chain(a, scene):
    return phone_mic(room(degrain(declick(a)[0]), scene, "dad"))

def kid_chain(a, scene):
    return phone_mic(room(a, scene, "kid"))

def clicks(x):
    hp = sosfiltfilt(butter(6, 9000, "hp", fs=SR, output="sos"), x)
    env = np.array([np.sqrt(np.mean(hp[i:i + 240] ** 2)) for i in range(0, len(hp) - 240, 240)])
    med = np.array([np.median(env[max(0, i - 20): i + 20]) for i in range(len(env))])
    sp = np.where(env > 6 * med + 1e-5)[0]; ev = 0; last = -10
    for i in sp:
        if i - last > 2: ev += 1
        last = i
    return ev
