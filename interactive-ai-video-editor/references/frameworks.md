# Framework skeletons (Stage 5)

All three read `project.json` + `words.json`. Fill them completely from the project; adapt sizes to `format`.

Shared caption logic: group words into lines (new line after 5 words or a gap > 0.35 s); show the line from its first word's `start` to its last word's `end`; the word whose `[start, end)` contains the current time gets `brand.highlight`.

---

## 1. Remotion (React + TypeScript)

Setup: `npx create-video@latest --blank my-video && cd my-video`, copy `project.json`, `words.json` and assets into `public/`.

`src/Root.tsx`
```tsx
import { Composition, staticFile } from "remotion";
import { Main } from "./Main";
import project from "../public/project.json";

const { width, height, fps } = project.format;
const duration = Math.ceil(project.timing[project.timing.length - 1].end * fps);

export const RemotionRoot = () => (
  <Composition id="Main" component={Main} width={width} height={height} fps={fps} durationInFrames={duration} />
);
```

`src/Main.tsx`
```tsx
import { AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig, interpolate, spring } from "remotion";
import project from "../public/project.json";
import words from "../public/words.json";

type W = { w: string; start: number; end: number };
const lines: W[][] = [];
for (const wd of words.words as W[]) {
  const cur = lines[lines.length - 1];
  if (!cur || cur.length >= 5 || wd.start - cur[cur.length - 1].end > 0.35) lines.push([wd]);
  else cur.push(wd);
}

const Captions = () => {
  const t = useCurrentFrame() / useVideoConfig().fps;
  const line = lines.find((l) => t >= l[0].start && t < l[l.length - 1].end + 0.15);
  if (!line) return null;
  return (
    <div dir={project.language.dir} style={{ position: "absolute", top: 1050, left: 130, right: 130, textAlign: "center",
      fontFamily: project.brand.font, fontSize: 64, fontWeight: 700, color: project.brand.ink, lineHeight: 1.3 }}>
      {line.map((wd, i) => (
        <span key={i} style={{ color: t >= wd.start && t < wd.end ? project.brand.highlight : undefined, marginInline: 8 }}>{wd.w}</span>
      ))}
    </div>
  );
};

const Scene = ({ s }: { s: (typeof project.script)[number] }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const pop = spring({ frame: f, fps, config: { damping: 12 } });
  return (
    <AbsoluteFill style={{ background: project.brand.bg, alignItems: "center", justifyContent: "center" }}>
      <div dir={project.language.dir} style={{ transform: `scale(${pop})`, fontFamily: project.brand.font, fontSize: 96,
        fontWeight: 700, color: project.brand.accent, textAlign: "center", padding: "0 130px" }}>{s.on_screen}</div>
    </AbsoluteFill>
  );
};

export const Main = () => {
  const { fps } = useVideoConfig();
  return (
    <AbsoluteFill>
      {project.timing.map((tm) => {
        const s = project.script.find((x) => x.id === tm.scene)!;
        return (
          <Sequence key={tm.scene} from={Math.round(tm.start * fps)} durationInFrames={Math.round((tm.end - tm.start) * fps)}>
            <Scene s={s} />
            {/* SFX on each boundary */}
            <Audio src={staticFile("assets/sfx/whoosh.wav")} volume={0.15} />
          </Sequence>
        );
      })}
      <Audio src={staticFile(project.audio.voice)} />
      <Audio src={staticFile(project.audio.music.file)} volume={0.1} />
      <Captions />
    </AbsoluteFill>
  );
};
```
Load the font with `@remotion/google-fonts/ReadexPro` or `@font-face` from `public/`. Stills: `npx remotion still Main out/s.png --frame=90`. Render: `npx remotion render Main out/video.mp4`.

---

## 2. HyperFrames (HTML + GSAP)

Setup: Node ≥ 22, FFmpeg, `npm i hyperframes gsap@3`. For the composition conventions (timed elements, `data-*` timing, `check` / `snapshot` / `render`), follow `../../explainer-video-generator/scripts/build_short.py`, which generates a working HyperFrames project; reuse its caption and font code.

Pattern for word-synced captions inside the GSAP timeline:
```js
const tl = gsap.timeline({ paused: true });
lines.forEach((line, li) => {
  const el = document.querySelector(`#cap-${li}`);           // one <div dir="rtl"> per line, words as <span>
  tl.set(el, { autoAlpha: 1 }, line[0].start).set(el, { autoAlpha: 0 }, line.at(-1).end + 0.15);
  line.forEach((wd, wi) => {
    const sp = el.children[wi];
    tl.to(sp, { color: brand.highlight, scale: 1.08, duration: 0.08 }, wd.start)
      .to(sp, { color: brand.ink, scale: 1, duration: 0.08 }, wd.end);
  });
});
```
Commands: `npx hyperframes check` (0 errors, no `outside_safe_zone`) → `npx hyperframes snapshot --at 1,5,12` → `npx hyperframes render -o video.mp4`.

---

## 3. Python (MoviePy 2 + Pillow)

Setup: `pip install moviepy pillow` and FFmpeg. Arabic text: Pillow with `libraqm` renders RTL/ligatures correctly (`features.check("raqm")`); otherwise add `arabic-reshaper` + `python-bidi`.

`build.py`
```python
import json
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from moviepy import (AudioFileClip, ColorClip, CompositeAudioClip, CompositeVideoClip, ImageClip, afx)

P = json.load(open("project.json")); WD = json.load(open("words.json"))["words"]
W, H, FPS = P["format"]["width"], P["format"]["height"], P["format"]["fps"]
B = P["brand"]; FONT = "assets/fonts/ReadexPro-Bold.ttf"
total = P["timing"][-1]["end"]

def lines_of(words):
    out = []
    for w in words:
        if not out or len(out[-1]) >= 5 or w["start"] - out[-1][-1]["end"] > 0.35: out.append([w])
        else: out[-1].append(w)
    return out

def text_img(words, hi, size=64):
    font = ImageFont.truetype(FONT, size)
    img = Image.new("RGBA", (W - 260, int(size * 1.6)), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    x = img.width                                   # RTL: lay words right to left
    for i, w in enumerate(words):
        wlen = d.textlength(w["w"], font=font, direction="rtl", language="ar")
        x -= wlen
        d.text((x, 0), w["w"], font=font, fill=B["highlight"] if i == hi else B["ink"], direction="rtl", language="ar")
        x -= size * 0.35
    return img

clips = [ColorClip((W, H), color=tuple(int(B["bg"][i:i+2], 16) for i in (1, 3, 5))).with_duration(total)]
for tm in P["timing"]:
    s = next(x for x in P["script"] if x["id"] == tm["scene"])
    big = ImageClip(np.array(text_img([{"w": s["on_screen"]}], -1, 96)))
    clips.append(big.with_start(tm["start"]).with_duration(tm["end"] - tm["start"]).with_position(("center", 700)))
for line in lines_of(WD):                           # one clip per (line, highlighted word)
    for i, w in enumerate(line):
        end = line[i + 1]["start"] if i + 1 < len(line) else w["end"] + 0.15
        im = ImageClip(np.array(text_img(line, i)))
        clips.append(im.with_start(w["start"]).with_duration(end - w["start"]).with_position((130, 1050)))

voice = AudioFileClip(P["audio"]["voice"])
music = AudioFileClip(P["audio"]["music"]["file"]).with_effects([afx.MultiplyVolume(0.1)]).with_duration(total)
video = CompositeVideoClip(clips, size=(W, H)).with_audio(CompositeAudioClip([voice, music])).with_duration(total)
video.write_videofile("video.mp4", fps=FPS, codec="libx264", audio_codec="aac")
```
Stills: `video.save_frame("s.png", t=5)`.
