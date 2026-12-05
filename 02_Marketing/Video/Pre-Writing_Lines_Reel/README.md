# Pre-Writing Lines: Instagram Reel

| File | What |
|---|---|
| `gg-prewriting-lines-reel-with-music.mp4` | 22.5 s, 1080×1920 (9:16), 30 fps, original synthesised music |
| `gg-prewriting-lines-reel-no-music.mp4` | Same video, silent track: add a real voiceover on top |
| `Source/make_scenes.py` | Draws the 6 scenes (HTML → PNG) from the repo's listing images, logo, fonts and illustrations |
| `Source/make_music.py` | Makes `music.wav` (no licensed music) |
| `Source/render.sh` | Zoom + fades per scene, joins them, adds sound |
| `gg-ig-reel-prewriting-hindi-1080x1920-v1.mp4` | **Hindi ad reel** v1: 34.5 s, 1080×1920, no sound (record your own Hindi voice on top) |
| `gg-ig-reel-prewriting-hindi-voice-1080x1920-v2.mp4` | Hindi ad reel v2: same video with an AI Hindi voice (Kokoro-82M, voice "hf_beta", Apache 2.0, logged in the licence tracker) |
| `Hindi_Voiceover_Script.md` | Scene-by-scene Hindi script for the ad reel |
| `Source/make_reel.py` | Builds the Hindi ad reel frames and video from real v4 page renders (with the PREVIEW mark) |
| `Source/make_voice_kokoro.py` + `Source/voice_lines_hi.txt` | Makes the Hindi AI voice lines with Kokoro (model files downloaded separately, not in the repo) |

Rebuild (needs Python with Playwright + Chromium, Pillow, numpy, and ffmpeg):
```
python3 Source/make_scenes.py /tmp/reel
python3 Source/make_music.py  /tmp/reel
bash    Source/render.sh      /tmp/reel
```

## Scenes and timing
| Time | Scene | On screen |
|---|---|---|
| 0–3.5 s | 1 | Logo + "Printable worksheets for kids 2–7", Garden Friends |
| 3.5–7 s | 2 | NEW · FOR AGE 2 · "Ready, set, trace!" + cover (image 01) |
| 7–10.5 s | 3 | LOOK INSIDE · "50 fun chapters" + image 03 |
| 10.5–14 s | 4 | PLAY & LEARN · "Help them find home!" + image 05 |
| 14–17.5 s | 5 | SKILLS THAT GROW · "Little hands, big steps" + image 04 |
| 17.5–22.5 s | 6 | "Start tracing today!" · ₹99 (was ₹299) · chips · "Shop now · link in bio" + image 07 |

Rules: 9:16, text inside the top 80% (Instagram's caption covers the bottom), no child photos, no licensed music.

## Voiceover for the 22.5 s reel (record your own voice; the Hindi ad reel v2 has an AI voice, see above)
Speak warmly, one line per scene, ~20 s in total. If it runs long, drop "Hi parents!"/"Namaste parents!" or shorten the last line.

### English
1. Hi parents! Welcome to Gyaan Garden, where knowledge grows.
2. Ready, set, trace! Meet Pre-Writing Lines, made for two-year-olds.
3. Fifty fun chapters: standing, sleeping, zigzag and curvy lines.
4. Picture paths make tracing feel like a game.
5. Little hands build pencil control and confidence.
6. Instant PDF, A4 and US Letter, only ninety-nine rupees. Tap the link in bio!

### Hindi (Devanagari)
1. नमस्ते पेरेंट्स! ज्ञान गार्डन में आपका स्वागत है, जहाँ ज्ञान बढ़ता है।
2. तैयार? चलो ट्रेस करें! पेश है प्री-राइटिंग लाइन्स, दो साल के बच्चों के लिए।
3. पचास मज़ेदार चैप्टर: खड़ी, लेटी, ज़िगज़ैग और घुमावदार लाइनें।
4. पिक्चर पाथ से ट्रेसिंग बन जाती है एक खेल।
5. छोटे हाथों में आती है पेंसिल पकड़ने की ताकत और आत्मविश्वास।
6. तुरंत PDF डाउनलोड, A4 और US Letter में, सिर्फ़ निन्यानवे रुपये में। लिंक बायो में है!

### Hindi (romanised)
1. Namaste parents! Gyaan Garden mein aapka swagat hai, jahaan gyaan badhta hai.
2. Taiyaar? Chalo trace karein! Pesh hai Pre-Writing Lines, do saal ke bachchon ke liye.
3. Pachaas mazedaar chapter: khadi, leti, zigzag aur ghumaavdaar lines.
4. Picture path se tracing ban jaati hai ek khel.
5. Chhote haathon mein aati hai pencil pakadne ki taakat aur aatmavishwaas.
6. Turant PDF download, A4 aur US Letter mein, sirf ninyaanve rupaye mein. Link bio mein hai!

### Adding the voice
- In Instagram: upload `…-no-music.mp4` as a Reel → Edit video → mic (voiceover) → record while it plays.
- Or record on a phone (quiet room, phone ~20 cm away) and sync it to the video in any editor.

## Related
- Static ad (4:5, 1080×1350) made on a Claude design canvas: "Gyaan Garden — Pre-Writing Lines Instagram Ad". Export it as an image from the canvas.
