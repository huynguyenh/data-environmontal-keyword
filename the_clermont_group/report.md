# Word Count Report: https://www.clermont.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 2,686
- **env_word_count:** 47
- **env_orientation_raw:** 1.75%

## Sources cited (pages crawled)

1. [https://clermont.com/](https://clermont.com/) — `fr`, 2 tokens, 0 env hits
2. [https://clermont.com/download-our-vision-for-sbfc](https://clermont.com/download-our-vision-for-sbfc) — `unknown`, 0 tokens, 0 env hits
3. [https://clermont.com/home](https://clermont.com/home) — `en`, 584 tokens, 5 env hits — keywords: `sustainable`×1, `energy`×1, `sustainability`×1, `environment`×1, `carbon`×1
4. [https://clermont.com/our-story](https://clermont.com/our-story) — `en`, 1,000 tokens, 3 env hits — keywords: `climate`×1, `pollution`×1, `carbon`×1
5. [https://clermont.com/culture-and-people](https://clermont.com/culture-and-people) — `en`, 200 tokens, 1 env hits — keywords: `carbon`×1
6. [https://clermont.com/our-businesses](https://clermont.com/our-businesses) — `en`, 237 tokens, 1 env hits — keywords: `carbon`×1
7. [https://clermont.com/better-world](https://clermont.com/better-world) — `fr`, 2 tokens, 0 env hits
8. [https://clermont.com/news-and-media](https://clermont.com/news-and-media) — `en`, 109 tokens, 1 env hits — keywords: `carbon`×1
9. [https://clermont.com/offices](https://clermont.com/offices) — `en`, 60 tokens, 0 env hits
10. [https://clermont.com/carbon-neutral-programme](https://clermont.com/carbon-neutral-programme) — `en`, 492 tokens, 36 env hits — keywords: `carbon`×11, `climate`×7, `emissions`×5, `sustainable`×2, `natural`×2, `energy`×2, `environmental`×1, `sustainability`×1, `emission`×1, `waste`×1, `conservation`×1, `biogas`×1, `water`×1
11. [https://clermont.com/download-goodness-of-business](https://clermont.com/download-goodness-of-business) — `unknown`, 0 tokens, 0 env hits
12. [https://clermont.com/download-the-purpose-driven-corporation](https://clermont.com/download-the-purpose-driven-corporation) — `unknown`, 0 tokens, 0 env hits
13. [https://clermont.com/download-the-quest-for-corporate-immortality](https://clermont.com/download-the-quest-for-corporate-immortality) — `unknown`, 0 tokens, 0 env hits
14. [https://clermont.com/download-chandler-foundation](https://clermont.com/download-chandler-foundation) — `unknown`, 0 tokens, 0 env hits
15. [https://clermont.com/download-answering-the-climate-challenge](https://clermont.com/download-answering-the-climate-challenge) — `unknown`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `carbon` × 16
- `climate` × 8
- `emissions` × 5
- `sustainable` × 3
- `energy` × 3
- `sustainability` × 2
- `natural` × 2
- `environment` × 1
- `pollution` × 1
- `environmental` × 1
- `emission` × 1
- `waste` × 1
- `conservation` × 1
- `biogas` × 1
- `water` × 1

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
