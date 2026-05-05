# Word Count Report: https://www.blackbirdcapital.com.au

## Summary

- **crawl_status:** success
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,445
- **env_word_count:** 4
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://blackbirdcapital.com.au/](https://blackbirdcapital.com.au/)

## Sources cited (pages crawled)

1. [https://blackbirdcapital.com.au/](https://blackbirdcapital.com.au/) — `en`, 282 tokens, 1 env hits — keywords: `energy`×1
2. [https://blackbirdcapital.com.au/about-us](https://blackbirdcapital.com.au/about-us) — `en`, 293 tokens, 0 env hits
3. [https://blackbirdcapital.com.au/loans/blackbird-select](https://blackbirdcapital.com.au/loans/blackbird-select) — `en`, 90 tokens, 0 env hits
4. [https://blackbirdcapital.com.au/loans/short-term-finance](https://blackbirdcapital.com.au/loans/short-term-finance) — `en`, 129 tokens, 0 env hits
5. [https://blackbirdcapital.com.au/loans](https://blackbirdcapital.com.au/loans) — `en`, 62 tokens, 0 env hits
6. [https://blackbirdcapital.com.au/loans/debtor-finance](https://blackbirdcapital.com.au/loans/debtor-finance) — `en`, 117 tokens, 0 env hits
7. [https://blackbirdcapital.com.au/loans/ato-tax-debt](https://blackbirdcapital.com.au/loans/ato-tax-debt) — `en`, 167 tokens, 0 env hits
8. [https://blackbirdcapital.com.au/loans/first-mortgage](https://blackbirdcapital.com.au/loans/first-mortgage) — `en`, 255 tokens, 0 env hits
9. [https://blackbirdcapital.com.au/loans/equipment-finance](https://blackbirdcapital.com.au/loans/equipment-finance) — `en`, 102 tokens, 0 env hits
10. [https://blackbirdcapital.com.au/loans/construction-finance](https://blackbirdcapital.com.au/loans/construction-finance) — `en`, 184 tokens, 0 env hits
11. [https://blackbirdcapital.com.au/loans/second-mortgage](https://blackbirdcapital.com.au/loans/second-mortgage) — `en`, 84 tokens, 0 env hits
12. [https://blackbirdcapital.com.au/investment](https://blackbirdcapital.com.au/investment) — `en`, 32 tokens, 0 env hits
13. [https://blackbirdcapital.com.au/home2](https://blackbirdcapital.com.au/home2) — `en`, 269 tokens, 1 env hits — keywords: `energy`×1
14. [https://blackbirdcapital.com.au/case-studies](https://blackbirdcapital.com.au/case-studies) — `en`, 1,379 tokens, 2 env hits — keywords: `energy`×2

## Env-word breakdown (matched, in original language)

- `energy` × 4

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
