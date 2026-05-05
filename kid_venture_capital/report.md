# Word Count Report: https://www.kidventurecapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,779
- **env_word_count:** 13
- **env_orientation_raw:** 0.34%

## Multi-language alternates declared by site

- `en` → [https://kidventurecapital.com/](https://kidventurecapital.com/)

## Sources cited (pages crawled)

1. [https://kidventurecapital.com/](https://kidventurecapital.com/) — `en`, 345 tokens, 1 env hits — keywords: `energy`×1
2. [https://kidventurecapital.com/who-we-are-1](https://kidventurecapital.com/who-we-are-1) — `en`, 926 tokens, 7 env hits — keywords: `energy`×2, `waste`×2, `conservation`×1, `environment`×1, `natural`×1
3. [https://kidventurecapital.com/wereinvestedin](https://kidventurecapital.com/wereinvestedin) — `en`, 14 tokens, 0 env hits
4. [https://kidventurecapital.com/get-started](https://kidventurecapital.com/get-started) — `mixed`, 10 tokens, 0 env hits
5. [https://kidventurecapital.com/what-we-believe](https://kidventurecapital.com/what-we-believe) — `en`, 239 tokens, 0 env hits
6. [https://kidventurecapital.com/peopleleddesignfed](https://kidventurecapital.com/peopleleddesignfed) — `en`, 1,128 tokens, 0 env hits
7. [https://kidventurecapital.com/home](https://kidventurecapital.com/home) — `en`, 345 tokens, 1 env hits — keywords: `energy`×1
8. [https://kidventurecapital.com/greatvc-diversethinking](https://kidventurecapital.com/greatvc-diversethinking) — `en`, 158 tokens, 1 env hits — keywords: `energy`×1
9. [https://kidventurecapital.com/great-vc-cutting-edge](https://kidventurecapital.com/great-vc-cutting-edge) — `en`, 163 tokens, 1 env hits — keywords: `energy`×1
10. [https://kidventurecapital.com/great-vc-fair](https://kidventurecapital.com/great-vc-fair) — `en`, 160 tokens, 1 env hits — keywords: `energy`×1
11. [https://kidventurecapital.com/great-vc-human-centered](https://kidventurecapital.com/great-vc-human-centered) — `en`, 157 tokens, 1 env hits — keywords: `energy`×1
12. [https://kidventurecapital.com/diversity-in-vc](https://kidventurecapital.com/diversity-in-vc) — `en`, 134 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 8
- `waste` × 2
- `conservation` × 1
- `environment` × 1
- `natural` × 1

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
