# Word Count Report: https://www.idcapital.com.sg

## Summary

- **crawl_status:** partial
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,636
- **env_word_count:** 22
- **env_orientation_raw:** 0.83%

## Multi-language alternates declared by site

- `en` → [https://idcapital.com.sg/](https://idcapital.com.sg/)

## Sources cited (pages crawled)

1. [https://idcapital.com.sg/](https://idcapital.com.sg/) — `en`, 286 tokens, 0 env hits
2. [https://idcapital.com.sg/volunteer-index-impact](https://idcapital.com.sg/volunteer-index-impact) — `it`, 5 tokens, 0 env hits
3. [https://idcapital.com.sg/donate-index-impact](https://idcapital.com.sg/donate-index-impact) — `it`, 5 tokens, 0 env hits
4. [https://idcapital.com.sg/introduction-impact](https://idcapital.com.sg/introduction-impact) — `en`, 28 tokens, 0 env hits
5. [https://idcapital.com.sg/our-programs-impact](https://idcapital.com.sg/our-programs-impact) — `mixed`, 210 tokens, 0 env hits
6. [https://idcapital.com.sg/get-involved-impact](https://idcapital.com.sg/get-involved-impact) — `en`, 137 tokens, 0 env hits
7. [https://idcapital.com.sg/mission-index-impact](https://idcapital.com.sg/mission-index-impact) — `?`, 0 tokens, 0 env hits
8. [https://idcapital.com.sg/programs-impact](https://idcapital.com.sg/programs-impact) — `?`, 0 tokens, 0 env hits
9. [https://idcapital.com.sg/home](https://idcapital.com.sg/home) — `en`, 286 tokens, 0 env hits
10. [https://idcapital.com.sg/search](https://idcapital.com.sg/search) — `it`, 6 tokens, 0 env hits
11. [https://idcapital.com.sg/ourportfolio](https://idcapital.com.sg/ourportfolio) — `?`, 0 tokens, 0 env hits
12. [https://idcapital.com.sg/portfolio](https://idcapital.com.sg/portfolio) — `en`, 24 tokens, 0 env hits
13. [https://idcapital.com.sg/our-ecosystem](https://idcapital.com.sg/our-ecosystem) — `en`, 247 tokens, 0 env hits
14. [https://idcapital.com.sg/investment-thesis-proto](https://idcapital.com.sg/investment-thesis-proto) — `en`, 589 tokens, 17 env hits — keywords: `carbon`×8, `waste`×3, `sustainable`×2, `water`×2, `emissions`×2
15. [https://idcapital.com.sg/our-team](https://idcapital.com.sg/our-team) — `en`, 813 tokens, 5 env hits — keywords: `sustainable`×3, `recycling`×1, `sustainability`×1

## Env-word breakdown (matched, in original language)

- `carbon` × 8
- `sustainable` × 5
- `waste` × 3
- `water` × 2
- `emissions` × 2
- `recycling` × 1
- `sustainability` × 1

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
