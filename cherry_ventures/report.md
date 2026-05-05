# Word Count Report: https://www.cherry.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,572
- **env_word_count:** 60
- **env_orientation_raw:** 0.57%

## Multi-language alternates declared by site

- `en` → [https://cherry.vc/](https://cherry.vc/)

## Sources cited (pages crawled)

1. [https://cherry.vc/](https://cherry.vc/) — `en`, 409 tokens, 4 env hits — keywords: `energy`×2, `environment`×1, `sustainability`×1
2. [https://cherry.vc/about](https://cherry.vc/about) — `en`, 1,666 tokens, 1 env hits — keywords: `environment`×1
3. [https://cherry.vc/founder-companies/the-exploration-company](https://cherry.vc/founder-companies/the-exploration-company) — `en`, 3 tokens, 0 env hits
4. [https://cherry.vc/founder-companies/moss](https://cherry.vc/founder-companies/moss) — `pt`, 1 tokens, 0 env hits
5. [https://cherry.vc/team](https://cherry.vc/team) — `en`, 124 tokens, 0 env hits
6. [https://cherry.vc/founder-companies/telli](https://cherry.vc/founder-companies/telli) — `unknown`, 0 tokens, 0 env hits
7. [https://cherry.vc/news](https://cherry.vc/news) — `en`, 632 tokens, 0 env hits
8. [https://cherry.vc/founder-companies/amboss](https://cherry.vc/founder-companies/amboss) — `tl`, 1 tokens, 0 env hits
9. [https://cherry.vc/founders](https://cherry.vc/founders) — `en`, 16 tokens, 0 env hits
10. [https://cherry.vc/imprint](https://cherry.vc/imprint) — `de`, 61 tokens, 0 env hits
11. [https://cherry.vc/sfdr](https://cherry.vc/sfdr) — `en`, 3,556 tokens, 53 env hits — keywords: `environmental`×24, `sustainability`×15, `sustainable`×7, `air`×2, `environmentally`×1, `energy`×1, `natural`×1, `emissions`×1, `fertilisers`×1
12. [https://cherry.vc/founder-companies/proxima](https://cherry.vc/founder-companies/proxima) — `unknown`, 0 tokens, 0 env hits
13. [https://cherry.vc/anti-harassment-discrimination-policy](https://cherry.vc/anti-harassment-discrimination-policy) — `en`, 710 tokens, 2 env hits — keywords: `environment`×2
14. [https://cherry.vc/building-europes-firsttrillion-dollarcompany](https://cherry.vc/building-europes-firsttrillion-dollarcompany) — `en`, 1,709 tokens, 0 env hits
15. [https://cherry.vc/v2-building-europes-firsttrillion-dollarcompany](https://cherry.vc/v2-building-europes-firsttrillion-dollarcompany) — `en`, 1,684 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 24
- `sustainability` × 16
- `sustainable` × 7
- `environment` × 4
- `energy` × 3
- `air` × 2
- `environmentally` × 1
- `natural` × 1
- `emissions` × 1
- `fertilisers` × 1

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
