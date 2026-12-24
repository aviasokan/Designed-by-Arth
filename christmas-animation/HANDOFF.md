# Handoff: Sri Lingaa Intex Christmas video

## Ask
Make a Christmas video for the client Sri Lingaa Intex (logo "S" mark + "SRI LINGAA INTEX", site srilingaaintex.com; the user typed "sfilinga", assumed to be this client).
It must be **similar to this reference reel**: https://www.instagram.com/reel/DhNeIIfolPQ/ (Polycab India, @polycabindia, posted 2026-12-21; caption starts "It's that time of the year, where Christmas is in the spotlight.").

## Status
- The reel itself was never seen (cloud session cannot get past Instagram's login). Only the account, date and first caption line are known.
- Two Christmas films exist, both 9:16, 1080x1920, 16s, with synthesised music; neither is confirmed to match the reference:
  - `sri-lingaa-christmas-9x16.mp4`: snowy night, house photo, trees, sleigh, "Merry Christmas".
  - `sri-lingaa-christmas-spotlight-9x16.mp4`: dark green, spotlight beams, light-string tree, "Merry Christmas" (a guess at the Polycab style).
- Earlier work (Diwali films) is in `../diwali-animation/`.

## Next step (do on the MacBook, where Instagram opens)
1. Open the reel in a browser, note: duration, scenes and order, transitions, text style and wording, colours, music, aspect ratio.
2. Rebuild one film to match, keeping the logo (`layers/logo_name.png`, mark+name in one sprite), footer pill "Site Visit: srilingaaintex.com" and 9:16.

## How the films are built
- `index.html` / `spotlight.html`: canvas page, everything is a pure function `render(t)`.
- `node render.js out.mp4 [--page spotlight.html]` renders frames with Playwright, encodes with ffmpeg. Preview stills: `node render.js out.png --at 2,5,8 [--page ...]`.
- `make_music.py` writes `christmas-music.wav`; mux with ffmpeg (`-c:v copy -c:a aac -b:a 192k`).
- Fonts in `fonts/` (Great Vibes, Playfair Display); Inter is a system font.
- Branch: `claude/poster-lights-animation-juyryl`. No PR opened.
