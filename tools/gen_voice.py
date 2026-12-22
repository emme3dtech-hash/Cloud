"""Generate voice clips for the Krug timer with Piper (run in GitHub Actions)."""
import json, os, subprocess, sys, wave
from piper import PiperVoice

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
phrases = json.load(open(os.path.join(ROOT, "tools", "phrases.json"), encoding="utf-8"))
VOICES = {"m": "voices/ru_RU-ruslan-medium.onnx", "f": "voices/ru_RU-irina-medium.onnx"}
AF = ("silenceremove=start_periods=1:start_threshold=-50dB,areverse,"
      "silenceremove=start_periods=1:start_threshold=-50dB,areverse,"
      "loudnorm=I=-15:TP=-1.5:LRA=11")

for tag, model in VOICES.items():
    voice = PiperVoice.load(model)
    out_dir = os.path.join(ROOT, "app", "src", "main", "assets", "audio", tag)
    os.makedirs(out_dir, exist_ok=True)
    for key, text in phrases.items():
        wav = f"/tmp/{tag}_{key}.wav"
        with wave.open(wav, "wb") as w:
            if hasattr(voice, "synthesize_wav"):
                voice.synthesize_wav(text, w)
            else:
                voice.synthesize(text, w)
        mp3 = os.path.join(out_dir, key + ".mp3")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-af", AF,
                        "-ar", "24000", "-ac", "1", "-b:a", "48k", mp3], check=True)
        print(tag, key, os.path.getsize(mp3))
print("done")
