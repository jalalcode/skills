# project.json — the project state file

Created in Stage 1 and updated after every approval. The build in Stage 5 reads only this file, `words.json` and the assets, so every decision must land here.

```json
{
  "title": "5 أدوات ذكاء اصطناعي للمونتاج",
  "stage": 4,
  "format": { "ratio": "9:16", "width": 1080, "height": 1920, "fps": 30, "target_seconds": 45 },
  "language": { "narration": "ar-MA", "captions": "ar", "dir": "rtl" },
  "framework": "hyperframes",
  "script": [
    { "id": 1, "role": "hook", "narration": "واش عارف بلي…", "on_screen": "3 ثواني فقط", "visual": "logo-burst" },
    { "id": 2, "role": "body", "narration": "…", "on_screen": "…", "visual": "logo:capcut" },
    { "id": 3, "role": "cta",  "narration": "تابعني…", "on_screen": "تابع للمزيد", "visual": "outro" }
  ],
  "audio": {
    "voice": "assets/voice.wav",
    "source": "user-recording",
    "words": "words.json",
    "music": { "file": "assets/music.mp3", "license": "…", "gain_db": -20 },
    "sfx": [ { "file": "assets/sfx/whoosh.wav", "at": "scene-boundaries", "gain_db": -18 } ]
  },
  "timing": [
    { "scene": 1, "start": 0.00, "end": 3.10 },
    { "scene": 2, "start": 3.10, "end": 18.40 },
    { "scene": 3, "start": 18.40, "end": 22.00 }
  ],
  "brand": {
    "bg": "#0E0F13", "ink": "#FFFFFF", "accent": "#7C5CFF", "highlight": "#FFD23F",
    "font": "Readex Pro", "logo": "assets/logo.svg"
  },
  "assets": [ { "id": "capcut", "file": "assets/logos/capcut.svg", "source": "official press kit", "ok": true } ],
  "motion": { "captions": "karaoke", "transition": "slide", "energy": "punchy" },
  "revisions": [ { "round": 1, "items": ["0:07 logo bigger"], "done": true } ]
}
```

## words.json

Produced by `scripts/transcribe_words.py`, then corrected against the approved script (fix the text, keep the times):

```json
{ "language": "ar", "duration": 22.0,
  "words": [ { "w": "واش", "start": 0.12, "end": 0.38 }, { "w": "عارف", "start": 0.38, "end": 0.71 } ] }
```

Caption lines are built at render time by grouping consecutive words (≤ 4–6 words or a pause > 0.35 s starts a new line).
