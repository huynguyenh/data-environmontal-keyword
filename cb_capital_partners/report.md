# Word Count Report: https://www.cbcapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,208
- **env_word_count:** 7
- **env_orientation_raw:** 0.22%

## Multi-language alternates declared by site

- `en` → [https://cbcapital.com/](https://cbcapital.com/)

## Sources cited (pages crawled)

1. [https://cbcapital.com/](https://cbcapital.com/) — `en`, 694 tokens, 0 env hits
2. [https://cbcapital.com/mission](https://cbcapital.com/mission) — `en`, 111 tokens, 0 env hits
3. [https://cbcapital.com/services-2](https://cbcapital.com/services-2) — `en`, 298 tokens, 0 env hits
4. [https://cbcapital.com/services](https://cbcapital.com/services) — `en`, 87 tokens, 0 env hits
5. [https://cbcapital.com/technology](https://cbcapital.com/technology) — `en`, 108 tokens, 0 env hits
6. [https://cbcapital.com/financial-services](https://cbcapital.com/financial-services) — `en`, 80 tokens, 0 env hits
7. [https://cbcapital.com/services-2-1](https://cbcapital.com/services-2-1) — `en`, 264 tokens, 0 env hits
8. [https://cbcapital.com/clean-technology](https://cbcapital.com/clean-technology) — `en`, 85 tokens, 5 env hits — keywords: `energy`×2, `solar`×1, `waste`×1, `water`×1
9. [https://cbcapital.com/health-care-medical-devices-services](https://cbcapital.com/health-care-medical-devices-services) — `en`, 94 tokens, 0 env hits
10. [https://cbcapital.com/blank-9](https://cbcapital.com/blank-9) — `en`, 230 tokens, 0 env hits
11. [https://cbcapital.com/philanthropy](https://cbcapital.com/philanthropy) — `en`, 105 tokens, 1 env hits — keywords: `climate`×1
12. [https://cbcapital.com/industrial-manufacturing](https://cbcapital.com/industrial-manufacturing) — `en`, 87 tokens, 0 env hits
13. [https://cbcapital.com/blank-10](https://cbcapital.com/blank-10) — `en`, 651 tokens, 0 env hits
14. [https://cbcapital.com/valuations](https://cbcapital.com/valuations) — `en`, 131 tokens, 0 env hits
15. [https://cbcapital.com/news-1](https://cbcapital.com/news-1) — `en`, 183 tokens, 1 env hits — keywords: `energy`×1

## Env-word breakdown (matched, in original language)

- `energy` × 3
- `solar` × 1
- `waste` × 1
- `water` × 1
- `climate` × 1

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
