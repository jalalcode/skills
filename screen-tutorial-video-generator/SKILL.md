---
name: screen-tutorial-video-generator
description: Create and script software, website, and app tutorial videos simulating an OBS screen recording with cursor movements, click highlights, zoom-ins, and step-by-step walkthroughs. Use when the user asks to create, script, or generate app tutorials, website walkthroughs, UI guides, or OBS-style screencast videos.
---

# Screen Tutorial Video Generator

A specialized skill for scripting and generating software, website, and mobile/desktop app tutorial videos that simulate a professional OBS Studio screencast recording.

## When to Use

- Creating step-by-step walkthroughs for websites, web apps, SaaS tools, or desktop software.
- Structuring tutorial scripts and video generation prompts with realistic mouse cursor movements, button clicks, UI zoom-ins, and picture-in-picture presenter framing.

## Video Structure Framework

1. **Outcome Preview (استعراض النتيجة):** Start by showing the final result or dashboard so the viewer knows what they will achieve.
2. **Interface Orientation (التعريف بالواجهة):** Briefly highlight the main menus, toolbars, or workspace layout.
3. **Step-by-Step Action Walkthrough (التطبيق العملي خطوة بخطوة):** Guide the viewer through exact clicks, inputs, and settings in strict chronological order.
4. **Pro Tips & Common Mistakes (نصائح وتنبيهات):** Highlight keyboard shortcuts or settings that save time or prevent errors.
5. **Wrap-Up (الخاتمة):** Confirm the completed task and suggest the next logical step.

## Prompt Engineering Guidelines for Video Generation

When generating videos using the video generation tool:

- **Visual Style:** Crisp high-resolution desktop or mobile screen recording aesthetic, clean modern UI, subtle dark or light mode interface, OBS screencast presentation style.
- **UI & Cursor Details:** Smooth mouse cursor gliding across the screen, glowing yellow or red click ripple effects, smooth digital zoom-in on specific buttons, dropdown menus, and input fields.
- **Framing & Overlays:** Optional small rounded picture-in-picture webcam frame in the bottom corner, clean lower-third step badges (e.g., "Step 1", "Step 2").
- **Aspect Ratio:** 16:9 widescreen for desktop software/websites, or 9:16 vertical for mobile app tutorials.
- **Language:** Ensure UI text cues and narration match the requested language (e.g., Arabic).

## Production notes (this setup)

- Outline first: show the outcome preview, the interface tour, each click step with its narration line, the tips and the wrap-up, then wait for approval before recording, unless the user says "do it all at once".
- If no AI video-generation tool is available, record the real screen instead of simulating it: drive the website or web app with Playwright (headless Chromium), take a screenshot after each step, and keep the cursor path and click points. Then build the video with HyperFrames: screenshots as scenes, an animated cursor gliding between click points, click ripples, zoom-ins on the clicked area, step badges and captions (see `../explainer-video-generator/` for captions and fonts).
- Never type real passwords or personal data in a recorded demo; use a demo account and blur anything private.
- 16:9 (1920x1080) for desktop sites and software, 9:16 for mobile apps. Keep UI labels and narration in the requested language (e.g. Arabic, right-to-left).
- Voice: use the narration TTS available in the session (check credit first and never buy it for the user), the user's own recording, or render silent with captions and say so.
- Platform setup for ChatGPT, Gemini and Qwen: see `../explainer-video-generator/platforms/README.md`, which applies the same way.
