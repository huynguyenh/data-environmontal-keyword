# Word Count Report: https://www.borderlesscapital.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 19,125
- **env_word_count:** 24
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://borderlesscapital.io/](https://borderlesscapital.io/)

## Sources cited (pages crawled)

1. [https://borderlesscapital.io/](https://borderlesscapital.io/) — `en`, 837 tokens, 0 env hits
2. [https://borderlesscapital.io/about](https://borderlesscapital.io/about) — `en`, 1,109 tokens, 0 env hits
3. [https://borderlesscapital.io/team](https://borderlesscapital.io/team) — `en`, 330 tokens, 0 env hits
4. [https://borderlesscapital.io/brand-assets](https://borderlesscapital.io/brand-assets) — `en`, 54 tokens, 0 env hits
5. [https://borderlesscapital.io/fund](https://borderlesscapital.io/fund) — `en`, 118 tokens, 0 env hits
6. [https://borderlesscapital.io/portfolio](https://borderlesscapital.io/portfolio) — `en`, 1,262 tokens, 0 env hits
7. [https://borderlesscapital.io/press](https://borderlesscapital.io/press) — `en`, 186 tokens, 0 env hits
8. [https://borderlesscapital.io/blog/the-critical-layer-how-dual-use-blockchain-infrastructure-became-a-national-security-imperative](https://borderlesscapital.io/blog/the-critical-layer-how-dual-use-blockchain-infrastructure-became-a-national-security-imperative) — `en`, 2,878 tokens, 3 env hits — keywords: `preserving`×2, `environment`×1
9. [https://borderlesscapital.io/blog/move-anywhere-our-investment-in-movement-labs](https://borderlesscapital.io/blog/move-anywhere-our-investment-in-movement-labs) — `en`, 795 tokens, 1 env hits — keywords: `environment`×1
10. [https://borderlesscapital.io/blog/whats-new](https://borderlesscapital.io/blog/whats-new) — `en`, 1,179 tokens, 0 env hits
11. [https://borderlesscapital.io/blog/styling-elements](https://borderlesscapital.io/blog/styling-elements) — `en`, 1,458 tokens, 2 env hits — keywords: `sustainable`×2
12. [https://borderlesscapital.io/blog/importing-content](https://borderlesscapital.io/blog/importing-content) — `en`, 1,508 tokens, 2 env hits — keywords: `sustainable`×1, `externalities`×1
13. [https://borderlesscapital.io/blog/best-practices](https://borderlesscapital.io/blog/best-practices) — `en`, 4,241 tokens, 12 env hits — keywords: `air`×5, `pollution`×2, `carbon`×2, `environmental`×2, `energy`×1
14. [https://borderlesscapital.io/blog/getting-started](https://borderlesscapital.io/blog/getting-started) — `en`, 2,574 tokens, 2 env hits — keywords: `emissions`×1, `recycling`×1
15. [https://borderlesscapital.io/blog/test-one](https://borderlesscapital.io/blog/test-one) — `en`, 596 tokens, 2 env hits — keywords: `carbon`×1, `energy`×1

## Env-word breakdown (matched, in original language)

- `air` × 5
- `sustainable` × 3
- `carbon` × 3
- `preserving` × 2
- `environment` × 2
- `energy` × 2
- `pollution` × 2
- `environmental` × 2
- `externalities` × 1
- `emissions` × 1
- `recycling` × 1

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
