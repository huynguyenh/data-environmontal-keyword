# Word Count Report: https://www.nuspace.sg

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,621
- **env_word_count:** 18
- **env_orientation_raw:** 0.27%

## Multi-language alternates declared by site

- `en` → [https://nuspace.sg/](https://nuspace.sg/)

## Sources cited (pages crawled)

1. [https://nuspace.sg/](https://nuspace.sg/) — `en`, 1,369 tokens, 10 env hits — keywords: `environmental`×4, `environment`×3, `carbon`×1, `climate`×1, `sustainable`×1
2. [https://nuspace.sg/about-us](https://nuspace.sg/about-us) — `en`, 345 tokens, 0 env hits
3. [https://nuspace.sg/nuspace-and-gomspace-signs-mou-to-develop-an-extended-value-proposition-in-singapore-newspace](https://nuspace.sg/nuspace-and-gomspace-signs-mou-to-develop-an-extended-value-proposition-in-singapore-newspace) — `en`, 583 tokens, 0 env hits
4. [https://nuspace.sg/successful-space-demonstration-of-qrng-pqc-module-with-squareroot8](https://nuspace.sg/successful-space-demonstration-of-qrng-pqc-module-with-squareroot8) — `en`, 912 tokens, 2 env hits — keywords: `environmental`×1, `pollution`×1
5. [https://nuspace.sg/cdn-cgi/l/email-protection](https://nuspace.sg/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
6. [https://nuspace.sg/stories-for-space](https://nuspace.sg/stories-for-space) — `en`, 1,302 tokens, 4 env hits — keywords: `carbon`×1, `climate`×1, `sustainable`×1, `environmental`×1
7. [https://nuspace.sg/solutions](https://nuspace.sg/solutions) — `en`, 238 tokens, 0 env hits
8. [https://nuspace.sg/products-and-services](https://nuspace.sg/products-and-services) — `en`, 95 tokens, 2 env hits — keywords: `solar`×2
9. [https://nuspace.sg/solutions/iot-platform](https://nuspace.sg/solutions/iot-platform) — `ca`, 253 tokens, 0 env hits
10. [https://nuspace.sg/solutions/satellite-engineering-services](https://nuspace.sg/solutions/satellite-engineering-services) — `mixed`, 237 tokens, 0 env hits
11. [https://nuspace.sg/solutions/education](https://nuspace.sg/solutions/education) — `ca`, 247 tokens, 0 env hits
12. [https://nuspace.sg/products-and-services/payload-computer](https://nuspace.sg/products-and-services/payload-computer) — `mixed`, 249 tokens, 0 env hits
13. [https://nuspace.sg/products-and-services/deployable](https://nuspace.sg/products-and-services/deployable) — `fr`, 264 tokens, 0 env hits
14. [https://nuspace.sg/products-and-services/adcs](https://nuspace.sg/products-and-services/adcs) — `ca`, 263 tokens, 0 env hits
15. [https://nuspace.sg/products-and-services/battery](https://nuspace.sg/products-and-services/battery) — `ca`, 264 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 6
- `environment` × 3
- `carbon` × 2
- `climate` × 2
- `sustainable` × 2
- `solar` × 2
- `pollution` × 1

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
