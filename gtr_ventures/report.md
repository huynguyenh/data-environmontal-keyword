# Word Count Report: https://gtrventures.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,789
- **env_word_count:** 8
- **env_orientation_raw:** 0.29%

## Multi-language alternates declared by site

- `en` → [https://gtrventures.co/](https://gtrventures.co/)

## Sources cited (pages crawled)

1. [https://gtrventures.co/](https://gtrventures.co/) — `en`, 207 tokens, 0 env hits
2. [https://gtrventures.co/about-us](https://gtrventures.co/about-us) — `en`, 391 tokens, 0 env hits
3. [https://gtrventures.co/about-5](https://gtrventures.co/about-5) — `en`, 494 tokens, 0 env hits
4. [https://gtrventures.co/products](https://gtrventures.co/products) — `en`, 120 tokens, 0 env hits
5. [https://gtrventures.co/services-4](https://gtrventures.co/services-4) — `en`, 105 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://gtrventures.co/featured-reports](https://gtrventures.co/featured-reports) — `en`, 229 tokens, 4 env hits — keywords: `sustainable`×3, `sustainability`×1
7. [https://gtrventures.co/our-events](https://gtrventures.co/our-events) — `en`, 162 tokens, 0 env hits
8. [https://gtrventures.co/sme-finance-and-supply-chain](https://gtrventures.co/sme-finance-and-supply-chain) — `en`, 159 tokens, 0 env hits
9. [https://gtrventures.co/banks-insurance](https://gtrventures.co/banks-insurance) — `en`, 77 tokens, 0 env hits
10. [https://gtrventures.co/tradetech-show](https://gtrventures.co/tradetech-show) — `en`, 202 tokens, 0 env hits
11. [https://gtrventures.co/governments-institutions](https://gtrventures.co/governments-institutions) — `en`, 12 tokens, 0 env hits
12. [https://gtrventures.co/corporates](https://gtrventures.co/corporates) — `en`, 80 tokens, 3 env hits — keywords: `air`×3
13. [https://gtrventures.co/tradetech](https://gtrventures.co/tradetech) — `en`, 230 tokens, 0 env hits
14. [https://gtrventures.co/trade-insurance-and-risk-management](https://gtrventures.co/trade-insurance-and-risk-management) — `en`, 200 tokens, 0 env hits
15. [https://gtrventures.co/physical-trade](https://gtrventures.co/physical-trade) — `en`, 121 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 4
- `air` × 3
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
