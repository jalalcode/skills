#!/usr/bin/env python3
"""Word-level transcription of a voice-over to words.json (Stage 3).

Usage:
    pip install faster-whisper
    python3 transcribe_words.py voice.wav --lang ar -o words.json [--model large-v3] [--prompt "approved script text"]

Output:
    {"language": "ar", "duration": 22.0,
     "words": [{"w": "واش", "start": 0.12, "end": 0.38}, ...]}

Pass the approved script with --prompt so dialect words and names are spelled
as in the script. Then compare with the script and fix any misheard word in
the JSON, keeping its times. The audio is never sped up or stretched.
"""
import argparse
import json
import sys


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("audio")
    ap.add_argument("--lang", default="ar")
    ap.add_argument("--model", default="large-v3", help="tiny/base/small/medium/large-v3")
    ap.add_argument("--prompt", default=None, help="approved script text, to guide spelling")
    ap.add_argument("-o", "--out", default="words.json")
    a = ap.parse_args()

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("faster-whisper is not installed: pip install faster-whisper")

    model = WhisperModel(a.model, device="auto", compute_type="auto")
    segments, info = model.transcribe(
        a.audio, language=a.lang, word_timestamps=True,
        initial_prompt=a.prompt, vad_filter=True,
    )
    words = []
    for seg in segments:
        for w in seg.words or []:
            text = w.word.strip()
            if text:
                words.append({"w": text, "start": round(w.start, 3), "end": round(w.end, 3)})

    out = {"language": info.language, "duration": round(info.duration, 3), "words": words}
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(f"{len(words)} words, {info.duration:.1f}s -> {a.out}")


if __name__ == "__main__":
    main()
