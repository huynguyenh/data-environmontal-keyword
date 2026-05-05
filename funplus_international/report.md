# Word Count Report: https://www.funplus.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,204
- **env_word_count:** 42
- **env_orientation_raw:** 0.37%

## Multi-language alternates declared by site

- `en` → [https://funplus.com/](https://funplus.com/)

## Sources cited (pages crawled)

1. [https://funplus.com/](https://funplus.com/) — `en`, 590 tokens, 0 env hits
2. [https://funplus.com/about](https://funplus.com/about) — `en`, 1,647 tokens, 1 env hits — keywords: `energy`×1
3. [https://funplus.com/info/from-intern-to-impact-a-story-of-success](https://funplus.com/info/from-intern-to-impact-a-story-of-success) — `en`, 876 tokens, 2 env hits — keywords: `environment`×2
4. [https://funplus.com/funplus-joins-the-green-game-jam-environmental-awareness-campaign-in-state-of-survival](https://funplus.com/funplus-joins-the-green-game-jam-environmental-awareness-campaign-in-state-of-survival) — `en`, 1,257 tokens, 30 env hits — keywords: `environmental`×13, `environment`×12, `preservation`×2, `emissions`×1, `conservation`×1, `carbon`×1
5. [https://funplus.com/aniimo-adds-platforms-ps5-and-epic-games-store](https://funplus.com/aniimo-adds-platforms-ps5-and-epic-games-store) — `en`, 645 tokens, 1 env hits — keywords: `energy`×1
6. [https://funplus.com/games/aniimo](https://funplus.com/games/aniimo) — `en`, 431 tokens, 0 env hits
7. [https://funplus.com/ourstudios/studio-ellipsis](https://funplus.com/ourstudios/studio-ellipsis) — `en`, 437 tokens, 2 env hits — keywords: `environment`×2
8. [https://funplus.com/foundation-galactic-frontier-valentines-day-event](https://funplus.com/foundation-galactic-frontier-valentines-day-event) — `en`, 590 tokens, 0 env hits
9. [https://funplus.com/games/guns-of-glory](https://funplus.com/games/guns-of-glory) — `en`, 424 tokens, 0 env hits
10. [https://funplus.com/funplus-dc-dark-legion-celebrates-first-anniversary](https://funplus.com/funplus-dc-dark-legion-celebrates-first-anniversary) — `en`, 1,064 tokens, 0 env hits
11. [https://funplus.com/games/foundation-galactic-frontier](https://funplus.com/games/foundation-galactic-frontier) — `en`, 437 tokens, 0 env hits
12. [https://funplus.com/spotlight](https://funplus.com/spotlight) — `en`, 720 tokens, 0 env hits
13. [https://funplus.com/games/tiles-survive](https://funplus.com/games/tiles-survive) — `en`, 484 tokens, 2 env hits — keywords: `energy`×1, `wasteland`×1
14. [https://funplus.com/info/embracing-the-year-of-the-fire-horse-with-andy-zhongs](https://funplus.com/info/embracing-the-year-of-the-fire-horse-with-andy-zhongs) — `en`, 1,076 tokens, 4 env hits — keywords: `energy`×3, `environment`×1
15. [https://funplus.com/state-of-survival-x-rambo-crossover](https://funplus.com/state-of-survival-x-rambo-crossover) — `en`, 526 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 17
- `environmental` × 13
- `energy` × 6
- `preservation` × 2
- `emissions` × 1
- `conservation` × 1
- `carbon` × 1
- `wasteland` × 1

## Dictionaries used

**English (CATA/LIWC)** — exact terms and stem prefixes (`*` = wildcard):

```
air, carbon, climate, conservation, conserve, conserved, conserves, conserving, eco-friendly, energy, erosion, greenlife, landscaping, natural, sustainability, sustainable,
biofertilizer*, biogas*, contaminat*, eco-activis*, ecolog*, emission*, emit*, energy-efficien*, environment*, erod*, externalit*, fertilis*, fertiliz*, pollut*, preserv*, purifi*, re-charge*, recharge*, recycl*, salvag*, solar*, toxic*, unpollut*, unspoil*, wast*, water*
```

**Vietnamese (mirror)** — phrase-level entries, kept verbatim in original Vietnamese:

```
không khí, phân bón sinh học, phân hữu cơ, khí sinh học, biogas, carbon, các-bon, khí hậu, bảo tồn, bảo vệ, gìn giữ, ô nhiễm, nhiễm bẩn, nhiễm độc, nhà hoạt động môi trường, thân thiện môi trường, thân thiện với môi trường, sinh thái, hệ sinh thái, phát thải, khí thải, lượng khí thải, không phát thải, năng lượng, tiết kiệm năng lượng, hiệu quả năng lượng, môi trường, xói mòn, ăn mòn, ngoại tác, ngoại ứng, phân bón, cuộc sống xanh, sống xanh, lối sống xanh, tăng trưởng xanh, năng lượng xanh, kinh tế xanh, phát triển xanh, công nghệ xanh, chuyển đổi xanh, cảnh quan, tự nhiên, thiên nhiên, giữ gìn, lọc nước, làm sạch, thanh lọc, sạc lại, nạp lại, tái chế, tận thu, mặt trời, năng lượng mặt trời, điện mặt trời, pin mặt trời, bền vững, phát triển bền vững, độc hại, chất độc, không ô nhiễm, hoang sơ, nguyên sơ, chất thải, rác thải, lãng phí, phế thải, rác, rác hữu cơ, nước, nước sạch, nguồn nước
```

## Methodology

- Crawler: requests + BeautifulSoup, default max 15 pages, same-domain internal links only.
- Page selection: try `/sitemap.xml` first; if absent, BFS from homepage. Both prioritize URL hints (about, sustainability, impact, mission, products, etc.).
- Skipped paths: `/privacy`, `/terms`, `/cookie`, `/legal`, `/careers`, `/contact`, paginated `/news/page/N` and `/blog/YYYY/`, plus binary file extensions.
- Text extraction: strip `<script>`, `<style>`, `<nav>`, `<footer>`, `<header>`, `<form>`, then collapse whitespace.
- Tokenization: lowercase, regex `[a-z0-9]+(?:-[a-z0-9]+)*` (preserves hyphenated tokens like `eco-friendly`).
- Language detection: `langdetect` on first 5,000 chars of combined text. `mixed` if top language confidence < 0.7.
- English dictionary: 16 exact terms + 26 stem prefixes (sourced from Master list → Dictionary tab).
- Vietnamese dictionary: ~72 phrase-level entries (mirror of EN dict).
- Per-page language detection (`langdetect`); pages tagged `vi` use VN dict, `en` use EN dict, `mixed` use both.
- VN word segmentation: `underthesea` (proper word boundaries for multi-syllable words like `môi trường`).
- EN env match: token == exact entry, OR token starts with a stem prefix (e.g., `pollut*` matches `pollution`).
- VN env match: phrase substring with Unicode word boundaries; longest-first to avoid double-counting overlaps.
- Soft hyphens (U+00AD) and zero-width spaces stripped from both source text and dictionary.
