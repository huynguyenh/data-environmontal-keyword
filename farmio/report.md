# Word Count Report: https://www.farmio.io

## Summary

- **crawl_status:** partial
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,479
- **env_word_count:** 16
- **env_orientation_raw:** 0.65%

## Multi-language alternates declared by site

- `en` → [https://farmio.io/](https://farmio.io/)

## Sources cited (pages crawled)

1. [https://farmio.io/](https://farmio.io/) — `en`, 35 tokens, 0 env hits
2. [https://farmio.io/about-us](https://farmio.io/about-us) — `en`, 35 tokens, 0 env hits
3. [https://farmio.io/en/about-us](https://farmio.io/en/about-us) — `en`, 191 tokens, 5 env hits — keywords: `sustainable`×3, `sustainability`×1, `waste`×1
4. [https://farmio.io/zh/about-us](https://farmio.io/zh/about-us) — `en`, 187 tokens, 4 env hits — keywords: `sustainable`×2, `sustainability`×1, `waste`×1
5. [https://farmio.io/ms/about-us](https://farmio.io/ms/about-us) — `en`, 187 tokens, 4 env hits — keywords: `sustainable`×2, `sustainability`×1, `waste`×1
6. [https://farmio.io/merchant](https://farmio.io/merchant) — `en`, 35 tokens, 0 env hits
7. [https://farmio.io/sign-up](https://farmio.io/sign-up) — `en`, 35 tokens, 0 env hits
8. [https://farmio.io/supplier](https://farmio.io/supplier) — `en`, 35 tokens, 0 env hits
9. [https://farmio.io/en/platform](https://farmio.io/en/platform) — `?`, 0 tokens, 0 env hits
10. [https://farmio.io/zh/platform](https://farmio.io/zh/platform) — `?`, 0 tokens, 0 env hits
11. [https://farmio.io/ms/platform](https://farmio.io/ms/platform) — `?`, 0 tokens, 0 env hits
12. [https://farmio.io/en](https://farmio.io/en) — `en`, 563 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://farmio.io/zh](https://farmio.io/zh) — `en`, 563 tokens, 1 env hits — keywords: `sustainable`×1
14. [https://farmio.io/ms](https://farmio.io/ms) — `en`, 563 tokens, 1 env hits — keywords: `sustainable`×1
15. [https://farmio.io/en/sign-up](https://farmio.io/en/sign-up) — `en`, 50 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 10
- `sustainability` × 3
- `waste` × 3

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
