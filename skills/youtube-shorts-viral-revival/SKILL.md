---
name: youtube-shorts-viral-revival
description: Production standard for high-retention Hindi/Hinglish YouTube Shorts (36-43s) modeled after high-retention 1K+ Shorts winners.
---

# YouTube Shorts Viral Revival & 1K+ Winner Standard

## 1. Proven 1K+ Winner Metadata Baseline
- **Category:** Use `categoryId = "22"` (`People & Blogs`), matching all `780–1,308` view winners on this channel (verified high-retention Shorts baseline).
- **Devanagari-First Title (`65–90%` Devanagari Hindi + `#Shorts`):** Lead directly with a Hindi mystery/number hook (`48km राम सेतु...`, `सिनौली में मिला 4000 साल...`), NOT an English title prefix (`Modhera Sun Temple:`). Keep under `85` chars ending cleanly with `#Shorts`.
- **Tags (`18–22` Bilingual Tags):** Always include `"Shorts"`, `"YouTubeShorts"`, `"<YOUR_CHANNEL_NAME>"`, plus topic-matched English & Devanagari Hindi search phrases (`<= 420` chars total). Never stuff off-topic clusters.
- **Human Hindi Description (`600–850` chars):** Concise 2–3 sentence Hindi story + channel CTA + `Images: Wikimedia Commons CC0/CC BY` + hashtags. Keep full `- File:... | Author | License | URL` lists inside local `credits.md`, NOT pasted as robotic tables on YouTube.
- **Keyword & Pace Safety:** Never use sensitive/adult terms (`Kamasutra`, `अश्लील`), never burst `> 4–8` uploads/day, and publish OAuth consent screen **In Production**.

## 2. First-`2.5s` Scroll-Stop Formula
- **Visual Hook Banner (`hook_headline`):** Gold-bordered upper pill banner in `build_human_short.py` for immediate thumb-stop.
- **Beat 1 Opening Rule:** Maximum `13` spoken words (`<= 3.8s`) + tight `36–43s` total Short duration.
