# Word Count Report: https://www.parity.io

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 17,182
- **env_word_count:** 16
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://parity.io/](https://parity.io/)

## Sources cited (pages crawled)

1. [https://parity.io/](https://parity.io/) — `en`, 683 tokens, 1 env hits — keywords: `natural`×1
2. [https://parity.io/about-us](https://parity.io/about-us) — `en`, 683 tokens, 1 env hits — keywords: `natural`×1
3. [https://parity.io/technology](https://parity.io/technology) — `en`, 762 tokens, 2 env hits — keywords: `environments`×2
4. [https://parity.io/culture](https://parity.io/culture) — `en`, 603 tokens, 2 env hits — keywords: `environment`×2
5. [https://parity.io/bug-bounty](https://parity.io/bug-bounty) — `en`, 2,620 tokens, 0 env hits
6. [https://parity.io/blog](https://parity.io/blog) — `en`, 462 tokens, 0 env hits
7. [https://parity.io/applicant-notice](https://parity.io/applicant-notice) — `en`, 1,544 tokens, 0 env hits
8. [https://parity.io/cdn-cgi/l/email-protection](https://parity.io/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
9. [https://parity.io/blog/js-blockdeep](https://parity.io/blog/js-blockdeep) — `en`, 458 tokens, 1 env hits — keywords: `energy`×1
10. [https://parity.io/blog/refining-polkadots-economic-architecture-issuance-DOT-DAP-and-network-adjustments](https://parity.io/blog/refining-polkadots-economic-architecture-issuance-DOT-DAP-and-network-adjustments) — `en`, 819 tokens, 3 env hits — keywords: `emissions`×2, `sustainability`×1
11. [https://parity.io/blog/decentralization-and-the-evolution-of-financial-systems](https://parity.io/blog/decentralization-and-the-evolution-of-financial-systems) — `en`, 1,796 tokens, 2 env hits — keywords: `natural`×2
12. [https://parity.io/blog/polkadot-protocol-builders-program-advanced-developer-training-2026](https://parity.io/blog/polkadot-protocol-builders-program-advanced-developer-training-2026) — `en`, 808 tokens, 0 env hits
13. [https://parity.io/blog/JAM-demystified-explainer](https://parity.io/blog/JAM-demystified-explainer) — `en`, 2,835 tokens, 4 env hits — keywords: `environment`×4
14. [https://parity.io/blog/JAM-experience](https://parity.io/blog/JAM-experience) — `en`, 1,190 tokens, 0 env hits
15. [https://parity.io/blog/agile-coretime-pricing-model](https://parity.io/blog/agile-coretime-pricing-model) — `en`, 1,919 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 6
- `natural` × 4
- `environments` × 2
- `emissions` × 2
- `energy` × 1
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
