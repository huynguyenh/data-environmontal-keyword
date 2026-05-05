# Word Count Report: https://www.skyarkchronicles.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,111
- **env_word_count:** 10
- **env_orientation_raw:** 0.14%

## Multi-language alternates declared by site

- `en` → [https://www.skyarkchronicles.com/](https://www.skyarkchronicles.com/)
- `zh` → [https://www.skyarkchronicles.com/zh/](https://www.skyarkchronicles.com/zh/)

## Sources cited (pages crawled)

1. [https://skyarkchronicles.com/](https://skyarkchronicles.com/) — `en`, 754 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://skyarkchronicles.com/about-us](https://skyarkchronicles.com/about-us) — `en`, 427 tokens, 0 env hits
3. [https://skyarkchronicles.com/teams/environment-artist](https://skyarkchronicles.com/teams/environment-artist) — `en`, 754 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://skyarkchronicles.com/press-kit](https://skyarkchronicles.com/press-kit) — `en`, 648 tokens, 0 env hits
5. [https://skyarkchronicles.com/games](https://skyarkchronicles.com/games) — `en`, 172 tokens, 0 env hits
6. [https://skyarkchronicles.com/legends](https://skyarkchronicles.com/legends) — `en`, 680 tokens, 3 env hits — keywords: `natural`×3
7. [https://skyarkchronicles.com/nft](https://skyarkchronicles.com/nft) — `en`, 179 tokens, 0 env hits
8. [https://skyarkchronicles.com/world](https://skyarkchronicles.com/world) — `en`, 243 tokens, 1 env hits — keywords: `energy`×1
9. [https://skyarkchronicles.com/heroes](https://skyarkchronicles.com/heroes) — `en`, 654 tokens, 0 env hits
10. [https://skyarkchronicles.com/news](https://skyarkchronicles.com/news) — `en`, 135 tokens, 0 env hits
11. [https://skyarkchronicles.com/hello-world](https://skyarkchronicles.com/hello-world) — `en`, 754 tokens, 1 env hits — keywords: `sustainable`×1
12. [https://skyarkchronicles.com/team](https://skyarkchronicles.com/team) — `en`, 126 tokens, 1 env hits — keywords: `environment`×1
13. [https://skyarkchronicles.com/hoh](https://skyarkchronicles.com/hoh) — `en`, 77 tokens, 0 env hits
14. [https://skyarkchronicles.com/teams/3d-supervisor](https://skyarkchronicles.com/teams/3d-supervisor) — `en`, 754 tokens, 1 env hits — keywords: `sustainable`×1
15. [https://skyarkchronicles.com/teams/co-founder-ceo](https://skyarkchronicles.com/teams/co-founder-ceo) — `en`, 754 tokens, 1 env hits — keywords: `sustainable`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 5
- `natural` × 3
- `energy` × 1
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
