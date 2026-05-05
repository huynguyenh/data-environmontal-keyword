# Word Count Report: https://sanghacapital.co

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,896
- **env_word_count:** 99
- **env_orientation_raw:** 0.91%

## Multi-language alternates declared by site

- `en` → [https://sanghacapital.co/](https://sanghacapital.co/)

## Sources cited (pages crawled)

1. [https://sanghacapital.co/](https://sanghacapital.co/) — `en`, 268 tokens, 3 env hits — keywords: `energy`×2, `sustainable`×1
2. [https://sanghacapital.co/about-us](https://sanghacapital.co/about-us) — `en`, 815 tokens, 5 env hits — keywords: `energy`×3, `environmental`×1, `conservation`×1
3. [https://sanghacapital.co/esg-policy](https://sanghacapital.co/esg-policy) — `en`, 1,758 tokens, 34 env hits — keywords: `sustainability`×15, `environmental`×7, `energy`×4, `sustainable`×2, `climate`×1, `air`×1, `water`×1, `pollution`×1, `carbon`×1, `energy-efficient`×1
4. [https://sanghacapital.co/news](https://sanghacapital.co/news) — `en`, 76 tokens, 2 env hits — keywords: `energy`×2
5. [https://sanghacapital.co/data-privacy-notice-sangha-capital-fund-iii](https://sanghacapital.co/data-privacy-notice-sangha-capital-fund-iii) — `en`, 2,137 tokens, 5 env hits — keywords: `natural`×3, `energy`×2
6. [https://sanghacapital.co/cvp-website-disclosures](https://sanghacapital.co/cvp-website-disclosures) — `en`, 604 tokens, 17 env hits — keywords: `sustainability`×10, `sustainable`×3, `energy`×2, `environmental`×1, `environmentally`×1
7. [https://sanghacapital.co/portfolio](https://sanghacapital.co/portfolio) — `en`, 48 tokens, 2 env hits — keywords: `energy`×2
8. [https://sanghacapital.co/data-privacy-notice-sangha-capital-fund](https://sanghacapital.co/data-privacy-notice-sangha-capital-fund) — `en`, 2,174 tokens, 5 env hits — keywords: `natural`×3, `energy`×2
9. [https://sanghacapital.co/website-disclosures-sangha-cvp](https://sanghacapital.co/website-disclosures-sangha-cvp) — `en`, 576 tokens, 14 env hits — keywords: `sustainability`×7, `sustainable`×3, `energy`×2, `environmental`×1, `environmentally`×1
10. [https://sanghacapital.co/data-privacy-notice-sangha-capital-c-scsp](https://sanghacapital.co/data-privacy-notice-sangha-capital-c-scsp) — `en`, 2,154 tokens, 5 env hits — keywords: `natural`×3, `energy`×2
11. [https://sanghacapital.co/investment-thesis](https://sanghacapital.co/investment-thesis) — `en`, 198 tokens, 7 env hits — keywords: `energy`×5, `climate`×1, `sustainable`×1
12. [https://sanghacapital.co/membership-portal](https://sanghacapital.co/membership-portal) — `?`, 0 tokens, 0 env hits
13. [https://sanghacapital.co/old-home](https://sanghacapital.co/old-home) — `en`, 10 tokens, 0 env hits
14. [https://sanghacapital.co/archive-newsletter/02-2021](https://sanghacapital.co/archive-newsletter/02-2021) — `en`, 39 tokens, 0 env hits
15. [https://sanghacapital.co/archive-newsletter/03-2021](https://sanghacapital.co/archive-newsletter/03-2021) — `en`, 39 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 32
- `energy` × 28
- `sustainable` × 10
- `environmental` × 10
- `natural` × 9
- `climate` × 2
- `environmentally` × 2
- `conservation` × 1
- `air` × 1
- `water` × 1
- `pollution` × 1
- `carbon` × 1
- `energy-efficient` × 1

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
