# Word Count Report: https://odyssey.ventures

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 31,116
- **env_word_count:** 125
- **env_orientation_raw:** 0.40%

## Multi-language alternates declared by site

- `en` → [https://odyssey.ventures/](https://odyssey.ventures/)

## Sources cited (pages crawled)

1. [https://odyssey.ventures/](https://odyssey.ventures/) — `en`, 657 tokens, 0 env hits
2. [https://odyssey.ventures/about](https://odyssey.ventures/about) — `en`, 1,615 tokens, 5 env hits — keywords: `energy`×2, `climate`×1, `water`×1, `sustainable`×1
3. [https://odyssey.ventures/we-believe](https://odyssey.ventures/we-believe) — `en`, 3,367 tokens, 13 env hits — keywords: `energy`×10, `environments`×2, `solar`×1
4. [https://odyssey.ventures/home](https://odyssey.ventures/home) — `en`, 657 tokens, 0 env hits
5. [https://odyssey.ventures/portfolio](https://odyssey.ventures/portfolio) — `en`, 273 tokens, 4 env hits — keywords: `sustainable`×2, `waste`×1, `water`×1
6. [https://odyssey.ventures/we-believe/the-next-supercycle](https://odyssey.ventures/we-believe/the-next-supercycle) — `en`, 3,070 tokens, 13 env hits — keywords: `energy`×10, `environments`×2, `solar`×1
7. [https://odyssey.ventures/founders-stories-flow-engineering](https://odyssey.ventures/founders-stories-flow-engineering) — `en`, 599 tokens, 0 env hits
8. [https://odyssey.ventures/founders-stories-viridi-co2](https://odyssey.ventures/founders-stories-viridi-co2) — `en`, 670 tokens, 12 env hits — keywords: `carbon`×8, `waste`×2, `climate`×1, `sustainable`×1
9. [https://odyssey.ventures/we-believe?author=67fe1fdc45a1fc43da20847d](https://odyssey.ventures/we-believe?author=67fe1fdc45a1fc43da20847d) — `en`, 3,367 tokens, 13 env hits — keywords: `energy`×10, `environments`×2, `solar`×1
10. [https://odyssey.ventures/https://www.theinformation.com/articles/handshake-mercor-revenue-surges-demand-human-contractors-train-ai?rc=ac9bdw&shared=30f6bbc56b531bde](https://odyssey.ventures/https://www.theinformation.com/articles/handshake-mercor-revenue-surges-demand-human-contractors-train-ai?rc=ac9bdw&shared=30f6bbc56b531bde) — `?`, 0 tokens, 0 env hits
11. [https://odyssey.ventures/we-believe/tag/AI](https://odyssey.ventures/we-believe/tag/AI) — `en`, 3,368 tokens, 13 env hits — keywords: `energy`×10, `environments`×2, `solar`×1
12. [https://odyssey.ventures/we-believe/tag/Supercycle](https://odyssey.ventures/we-believe/tag/Supercycle) — `en`, 3,368 tokens, 13 env hits — keywords: `energy`×10, `environments`×2, `solar`×1
13. [https://odyssey.ventures/we-believe/tag/Science](https://odyssey.ventures/we-believe/tag/Science) — `en`, 3,368 tokens, 13 env hits — keywords: `energy`×10, `environments`×2, `solar`×1
14. [https://odyssey.ventures/we-believe/tag/Deeptech](https://odyssey.ventures/we-believe/tag/Deeptech) — `en`, 3,368 tokens, 13 env hits — keywords: `energy`×10, `environments`×2, `solar`×1
15. [https://odyssey.ventures/we-believe/tag/Venture+Capital](https://odyssey.ventures/we-believe/tag/Venture+Capital) — `en`, 3,369 tokens, 13 env hits — keywords: `energy`×10, `environments`×2, `solar`×1

## Env-word breakdown (matched, in original language)

- `energy` × 82
- `environments` × 16
- `solar` × 8
- `carbon` × 8
- `sustainable` × 4
- `waste` × 3
- `climate` × 2
- `water` × 2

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
