# Word Count Report: https://www.tirta.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 16,727
- **env_word_count:** 20
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://tirta.io/](https://tirta.io/)

## Sources cited (pages crawled)

1. [https://tirta.io/](https://tirta.io/) — `en`, 551 tokens, 1 env hits — keywords: `environments`×1
2. [https://tirta.io/about](https://tirta.io/about) — `en`, 316 tokens, 0 env hits
3. [https://tirta.io/post/ben-feder-speaking-at-la-games-conference](https://tirta.io/post/ben-feder-speaking-at-la-games-conference) — `en`, 34 tokens, 0 env hits
4. [https://tirta.io/post/ben-feder-on-deconstructor-of-fun](https://tirta.io/post/ben-feder-on-deconstructor-of-fun) — `en`, 31 tokens, 0 env hits
5. [https://tirta.io/post/why-disruption-innovation-and-creativity-still-lead-the-way-in-gaming](https://tirta.io/post/why-disruption-innovation-and-creativity-still-lead-the-way-in-gaming) — `en`, 718 tokens, 1 env hits — keywords: `eroding`×1
6. [https://tirta.io/team](https://tirta.io/team) — `en`, 1,095 tokens, 2 env hits — keywords: `environments`×1, `natural`×1
7. [https://tirta.io/news-and-insights](https://tirta.io/news-and-insights) — `en`, 763 tokens, 2 env hits — keywords: `environments`×1, `natural`×1
8. [https://tirta.io/post/hadean-raises-15m](https://tirta.io/post/hadean-raises-15m) — `en`, 34 tokens, 0 env hits
9. [https://tirta.io/post/storeel-raises-34m-for-short-dramas](https://tirta.io/post/storeel-raises-34m-for-short-dramas) — `en`, 31 tokens, 0 env hits
10. [https://tirta.io/tos-privacy-policy](https://tirta.io/tos-privacy-policy) — `en`, 4,444 tokens, 0 env hits
11. [https://tirta.io/portfolio](https://tirta.io/portfolio) — `en`, 2,398 tokens, 8 env hits — keywords: `environments`×4, `natural`×4
12. [https://tirta.io/post/ai-startup-cartwheel-raises-10-million-releases-its-first-character-animation-tools](https://tirta.io/post/ai-startup-cartwheel-raises-10-million-releases-its-first-character-animation-tools) — `en`, 312 tokens, 0 env hits
13. [https://tirta.io/post/looking-for-love-in-all-the-wrong-places](https://tirta.io/post/looking-for-love-in-all-the-wrong-places) — `en`, 2,055 tokens, 3 env hits — keywords: `water`×1, `conserve`×1, `environment`×1
14. [https://tirta.io/post/creativitys-big-bang-moment](https://tirta.io/post/creativitys-big-bang-moment) — `en`, 757 tokens, 0 env hits
15. [https://tirta.io/post/this-is-me-avatars-and-the-future-of-digital-identities](https://tirta.io/post/this-is-me-avatars-and-the-future-of-digital-identities) — `en`, 3,188 tokens, 3 env hits — keywords: `environment`×3

## Env-word breakdown (matched, in original language)

- `environments` × 7
- `natural` × 6
- `environment` × 4
- `eroding` × 1
- `water` × 1
- `conserve` × 1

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
