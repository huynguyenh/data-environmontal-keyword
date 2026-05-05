# Word Count Report: https://www.scalarepartners.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,015
- **env_word_count:** 22
- **env_orientation_raw:** 0.22%

## Multi-language alternates declared by site

- `en` → [https://scalarepartners.com/](https://scalarepartners.com/)

## Sources cited (pages crawled)

1. [https://scalarepartners.com/](https://scalarepartners.com/) — `en`, 401 tokens, 1 env hits — keywords: `environment`×1
2. [https://scalarepartners.com/about](https://scalarepartners.com/about) — `en`, 1,036 tokens, 2 env hits — keywords: `environments`×2
3. [https://scalarepartners.com/services](https://scalarepartners.com/services) — `en`, 742 tokens, 0 env hits
4. [https://scalarepartners.com/investment](https://scalarepartners.com/investment) — `en`, 1,068 tokens, 0 env hits
5. [https://scalarepartners.com/investor-centre](https://scalarepartners.com/investor-centre) — `en`, 1,006 tokens, 0 env hits
6. [https://scalarepartners.com/thefoundersunion](https://scalarepartners.com/thefoundersunion) — `en`, 708 tokens, 0 env hits
7. [https://scalarepartners.com/portfolio-companies](https://scalarepartners.com/portfolio-companies) — `en`, 769 tokens, 0 env hits
8. [https://scalarepartners.com/news](https://scalarepartners.com/news) — `en`, 186 tokens, 0 env hits
9. [https://scalarepartners.com/services-usa](https://scalarepartners.com/services-usa) — `en`, 622 tokens, 0 env hits
10. [https://scalarepartners.com/thank-you](https://scalarepartners.com/thank-you) — `en`, 77 tokens, 0 env hits
11. [https://scalarepartners.com/news/acquisition-momentum](https://scalarepartners.com/news/acquisition-momentum) — `en`, 471 tokens, 1 env hits — keywords: `sustainable`×1
12. [https://scalarepartners.com/news/scalare-partners-acquires-planet-startup](https://scalarepartners.com/news/scalare-partners-acquires-planet-startup) — `en`, 661 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://scalarepartners.com/news/scalare-partners-launches-the-founders-union](https://scalarepartners.com/news/scalare-partners-launches-the-founders-union) — `en`, 366 tokens, 0 env hits
14. [https://scalarepartners.com/news/beyond-iwd-real-female-founder-support](https://scalarepartners.com/news/beyond-iwd-real-female-founder-support) — `en`, 369 tokens, 0 env hits
15. [https://scalarepartners.com/news/atc-2025-winners-announced](https://scalarepartners.com/news/atc-2025-winners-announced) — `en`, 1,533 tokens, 17 env hits — keywords: `energy`×6, `water`×3, `emissions`×1, `waste`×1, `sustainable`×1, `sustainability`×1, `environment`×1, `environments`×1, `environmental`×1, `climate`×1

## Env-word breakdown (matched, in original language)

- `energy` × 6
- `environments` × 3
- `sustainable` × 3
- `water` × 3
- `environment` × 2
- `emissions` × 1
- `waste` × 1
- `sustainability` × 1
- `environmental` × 1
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
