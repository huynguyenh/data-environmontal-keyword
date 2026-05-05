# Word Count Report: https://delphiventures.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 23,934
- **env_word_count:** 16
- **env_orientation_raw:** 0.07%

## Sources cited (pages crawled)

1. [https://delphiventures.io/](https://delphiventures.io/) — `en`, 1,817 tokens, 0 env hits
2. [https://delphiventures.io/about](https://delphiventures.io/about) — `en`, 1,264 tokens, 0 env hits
3. [https://delphiventures.io/portfolio-deep-tech](https://delphiventures.io/portfolio-deep-tech) — `en`, 590 tokens, 0 env hits
4. [https://delphiventures.io/our-writing](https://delphiventures.io/our-writing) — `en`, 676 tokens, 0 env hits
5. [https://delphiventures.io/disclosures](https://delphiventures.io/disclosures) — `en`, 969 tokens, 0 env hits
6. [https://delphiventures.io/our-media](https://delphiventures.io/our-media) — `en`, 438 tokens, 0 env hits
7. [https://delphiventures.io/portfolio-crypto](https://delphiventures.io/portfolio-crypto) — `en`, 610 tokens, 0 env hits
8. [https://delphiventures.io/writings/2025-safe-harbor-framework-overview](https://delphiventures.io/writings/2025-safe-harbor-framework-overview) — `en`, 491 tokens, 0 env hits
9. [https://delphiventures.io/writings/neurotech-investing-into-2035](https://delphiventures.io/writings/neurotech-investing-into-2035) — `en`, 8,576 tokens, 8 env hits — keywords: `environments`×3, `natural`×3, `environment`×1, `energy`×1
10. [https://delphiventures.io/writings/the-state-of-china-tech](https://delphiventures.io/writings/the-state-of-china-tech) — `en`, 3,304 tokens, 8 env hits — keywords: `energy`×4, `environment`×2, `waste`×1, `natural`×1
11. [https://delphiventures.io/writings/policy-formulation-survival-guide-for-security-status](https://delphiventures.io/writings/policy-formulation-survival-guide-for-security-status) — `en`, 505 tokens, 0 env hits
12. [https://delphiventures.io/writings/custody-rule-modernization-a-model-framework-for-crypto-asset-safeguarding](https://delphiventures.io/writings/custody-rule-modernization-a-model-framework-for-crypto-asset-safeguarding) — `en`, 520 tokens, 0 env hits
13. [https://delphiventures.io/writings/dawn-of-a-modular-blockchain-era](https://delphiventures.io/writings/dawn-of-a-modular-blockchain-era) — `en`, 1,522 tokens, 0 env hits
14. [https://delphiventures.io/writings/soda-leading-the-future-of-digital-asset-reporting](https://delphiventures.io/writings/soda-leading-the-future-of-digital-asset-reporting) — `en`, 2,166 tokens, 0 env hits
15. [https://delphiventures.io/writings/the-mainstream-gaming-promise](https://delphiventures.io/writings/the-mainstream-gaming-promise) — `en`, 486 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 5
- `natural` × 4
- `environments` × 3
- `environment` × 3
- `waste` × 1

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
