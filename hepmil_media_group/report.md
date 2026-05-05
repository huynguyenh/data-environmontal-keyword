# Word Count Report: https://www.hepmil.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 9
- **language_detected:** en
- **languages_available:** en, id, th, vi, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,727
- **env_word_count:** 3
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://www.hepmil.com/](https://www.hepmil.com/)
- `id` → [https://www.hepmil.com/id](https://www.hepmil.com/id)
- `th` → [https://www.hepmil.com/th](https://www.hepmil.com/th)
- `vi` → [https://www.hepmil.com/vi](https://www.hepmil.com/vi)
- `zh` → [https://www.hepmil.com/zh](https://www.hepmil.com/zh)

## Sources cited (pages crawled)

1. [https://hepmil.com/](https://hepmil.com/) — `en`, 261 tokens, 0 env hits
2. [https://hepmil.com/about-us](https://hepmil.com/about-us) — `en`, 678 tokens, 0 env hits
3. [https://hepmil.com/media](https://hepmil.com/media) — `en`, 315 tokens, 0 env hits
4. [https://hepmil.com/creators](https://hepmil.com/creators) — `en`, 392 tokens, 0 env hits
5. [https://hepmil.com/blank-5](https://hepmil.com/blank-5) — `en`, 401 tokens, 1 env hits — keywords: `water`×1
6. [https://hepmil.com/limpehstudios](https://hepmil.com/limpehstudios) — `en`, 356 tokens, 2 env hits — keywords: `environment`×1, `water`×1
7. [https://hepmil.com/content](https://hepmil.com/content) — `en`, 292 tokens, 0 env hits
8. [https://hepmil.com/blank-4-1](https://hepmil.com/blank-4-1) — `en`, 15 tokens, 0 env hits
9. [https://hepmil.com/creators-signup](https://hepmil.com/creators-signup) — `en`, 17 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 2
- `environment` × 1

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
