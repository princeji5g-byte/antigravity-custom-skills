# V3 Documentary & Shorts Production Playbook (*<YOUR_CHANNEL_NAME>*)

Aligned 100% with the **Channel Modification & Monetization Action Plan** to eliminate mass-produced slideshow signals, lift retention, and protect YPP monetization across 2026–2027.

---

## 1. Future Shorts Architecture (`45–55s`, Strict `<= 58s`, `9:16`)

Shorts are the channel's discovery funnel driving viewers into long-form documentaries. Apply all five structural rules:

1. **Curiosity Gap Hook (`0–3s`) & Yellow-Icon Ad Guard (`0–7s`):**
   - Never open with greetings or textbook dates (`"2011 में जब..."`). Open immediately with a question, contrast, or mystery. Keep the opening `0–7s` free of advertiser-sensitive keywords (`"अश्लील"`, `"सेक्स"`) — use educational phrasing (`"विवादित"`, `"गलत समझी गई"`) to prevent **Limited Ads (Yellow Icon)**.
2. **Rapid Visual Pacing (`2–3s` per Cut) & Zero Black-Bar Framing:**
   - Never leave static Ken Burns pans for `8–9s`, and never leave huge empty black bars above/below wide horizontal manuscripts (`fit="archival_slab"` zooms closely and pans across a blurred dark manuscript backdrop). Alternate visuals every **`2–3 seconds`** across:
     - **Real Wikimedia `.webm`/`.mp4` B-roll footage** (`fetch_wikimedia_art.py --media-type video`)
     - **Location-verified authentic photographs / archival plates** (`--media-type image`)
     - **Animated geographic maps** (`doc_graphics.py` `type: "map"`)
     - **Dark-slate archival document clippings** (`type: "document"` over `#14161A` dark grid canvas so lower subtitles read cleanly)
     - **Labeled cross-sections / timelines** (`type: "schematic"`, stamped `"ILLUSTRATION / SCHEMATIC"`)
3. **Mobile-Safe Calm Editorial Captions (`MarginV >= 440`):**
   - Render via FFmpeg `libass` (`Noto Sans Devanagari`, `Outline=2.0`, `Shadow=2.6`, **`MarginV=440` on `1080x1920` Shorts** to stay clear above the bottom `20–25%` YouTube Shorts mobile UI chrome, `4–5` word calm phrases) with `1–2` power words highlighted in **Yellow (`#FFD84F`)** or **Red (`#FF4A4A`)**.
4. **High-CTR Combined Custom Thumbnails (`thumbnail_designer.py`):**
   - Combine **`2–3` original scene images** (hero backdrop + angled detail cutout + optional archival card), red focus ring & yellow curiosity arrow, topic stamp, and dual-color highlighted Devanagari headline into crisp `thumbnail.png` + `< 2 MB` `thumbnail.jpg`.
4. **Pro Cut Transitions & Restraint (`editor_fx.py`):**
   - Use crisp cut-start impact (`whip_in`, `rgb_glitch`, planar `gbrp` `fire_burn`, `danger_shake`) only on key beats (`hook`, `schematic`, `climax`) paired with subtle SFX (`fire_whoosh`, `danger_boom`, `whoosh`, `shutter`, `paper_flip`). Never use sparkle/gold dust (`gold_dust`) or corner vignette frames (`film_frame`).
5. **Clean Retention-Protecting Ending (`<= 2s`, Zero Static Outro):**
   - Delete all `10-second` static Subscribe / Like / Watch-Full-Video end cards. Deliver the final punchline + a max `2-second` pointer to the **Related Video** link or next `8:00 PM IST` episode and cut cleanly to black/end.

---

## 2. Long-Form Documentary Architecture (`6–12 min`, `16:9` Watch-Page Foundation)

Starting February 1, 2027, Shorts ad pool payouts require maintaining `10M` Shorts views every `90 days`, whereas long-form watch-page ads have **no monthly floor**.

1. **Mandatory `4–5` Chapter Structure (`00:00` Timestamps in Description):**
   - Divide every `6–12 min` documentary (`build_big_video_from_spec.py`) into distinct chapters:
     1. **Hook & Mystery** (immediate visual contrast/question, zero greeting)
     2. **Historical Background** (animated route maps + dated manuscript/archival evidence)
     3. **Official Records / Audits / Archaeology** (zoomed primary excerpts, ASI / inscriptions / court or survey quotes)
     4. **Fact vs. Myth Breakdown** (labeled `ILLUSTRATION / SCHEMATIC` diagrams vs verified photos)
     5. **Conclusion** (reflective synthesis tying the mystery to the historical reality)
2. **Maximum `4–5s` Visual Hold Rule:**
   - Never hold a single still image for longer than **`4–5 seconds`** without cutting to a graphic callout, highlighted document excerpt, animated timeline/map, schematic diagram, or B-roll video clip.
3. **Consistent Channel Visual Identity:**
   - Use one clean editorial font pairing (`Noto Sans Devanagari` + clean UI mono/sans badges), a consistent `#FFD84F` / `#FF4A4A` accent color for highlighted evidence text, and restrained lower-third labels whenever introducing a historical person, date, or monument (`lower_third`).
   - Do **not** include unsolicited presenter/talking-head overlays or AI studio anchors.
4. **Topic Funnel (`1 Long -> 2–3 Linked Shorts`):**
   - For each `6–12 min` long documentary, produce **`2–3` focused Shorts** exploring distinct gripping angles/sub-mysteries of the same topic (`hook_short` + spin-off Shorts), and link every Short back to the Long documentary via YouTube Studio **Related Video**.

---

## 3. Audio, Location Accuracy & Licensing Rules (Zero-Strike Hygiene)

- **Audio Mix Balance:** Narration warm-EQ processed (`voice_director.py`), copyright-free documentary BGM mixed cleanly at **`-22 dB to -26 dB`** relative level (`bgm_generator.py`, zero copyrighted Bollywood audio), subtle cut SFX (`sfx_manager.py`), normalized to `-14 to -15 LUFS` (`max_volume <= -1.2 dB`).
- **Location Verification:** Verify the geographic location of every photo/video before staging. Never display another state/country's temple to illustrate a different site. Whenever no real photo exists, generate a schematic explicitly labeled `"ILLUSTRATION / SCHEMATIC"`.
- **Exact CC Attribution (Zero Blanket Credits):** Prefer `CC0` / Public Domain. Whenever `CC BY` / `CC BY-SA` files are used, write exact per-file attributions (`File:Title | Author | License | Commons URL`) into `credits.json`, `credits.md`, and the YouTube `DESCRIPTION`.
- **Synthetic Disclosure:** Pass `--synthetic` on `upload_to_youtube.py` (`containsSyntheticMedia=true`) whenever realistic AI-generated images/video of real people or historical events appear.
- **Schedule:** Publish all future queue uploads cleanly at **`20:00 IST` (8:00 PM IST)** on consecutive open dates via `upload_remaining_8pm_queue.py`.
