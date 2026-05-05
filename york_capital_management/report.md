# Word Count Report: https://www.yorkcapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,576
- **env_word_count:** 10
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://yorkcapital.com/](https://yorkcapital.com/)

## Sources cited (pages crawled)

1. [https://yorkcapital.com/](https://yorkcapital.com/) — `en`, 73 tokens, 0 env hits
2. [https://yorkcapital.com/annual-report-on-environmental-social-and-governance-activity](https://yorkcapital.com/annual-report-on-environmental-social-and-governance-activity) — `en`, 96 tokens, 3 env hits — keywords: `environmental`×3
3. [https://yorkcapital.com/strategies](https://yorkcapital.com/strategies) — `en`, 300 tokens, 0 env hits
4. [https://yorkcapital.com/hedge-funds-team](https://yorkcapital.com/hedge-funds-team) — `en`, 103 tokens, 0 env hits
5. [https://yorkcapital.com/strategies/private-equity](https://yorkcapital.com/strategies/private-equity) — `en`, 1,942 tokens, 0 env hits
6. [https://yorkcapital.com/york-capital-has-added-an-analyst-who-covers-technology-companies](https://yorkcapital.com/york-capital-has-added-an-analyst-who-covers-technology-companies) — `en`, 102 tokens, 0 env hits
7. [https://yorkcapital.com/titan-home-improvement-announces-acquisition-of-home-smart-industries](https://yorkcapital.com/titan-home-improvement-announces-acquisition-of-home-smart-industries) — `en`, 97 tokens, 0 env hits
8. [https://yorkcapital.com/york-private-equity-acquires-healthcare-linen-services-group](https://yorkcapital.com/york-private-equity-acquires-healthcare-linen-services-group) — `en`, 94 tokens, 0 env hits
9. [https://yorkcapital.com/york-capital-backed-healthcare-linen-services-group-acquires-reino-linen-service](https://yorkcapital.com/york-capital-backed-healthcare-linen-services-group-acquires-reino-linen-service) — `en`, 100 tokens, 0 env hits
10. [https://yorkcapital.com/york-capital-backed-healthcare-linen-services-group-acquires-linen-king](https://yorkcapital.com/york-capital-backed-healthcare-linen-services-group-acquires-linen-king) — `en`, 97 tokens, 0 env hits
11. [https://yorkcapital.com/cennox-acquires-leading-safe-manufacturing-and-service-company-fireking-safety-and-security](https://yorkcapital.com/cennox-acquires-leading-safe-manufacturing-and-service-company-fireking-safety-and-security) — `en`, 106 tokens, 0 env hits
12. [https://yorkcapital.com/the-sterling-group-completes-the-acquisition-of-healthcare-linen-services-group](https://yorkcapital.com/the-sterling-group-completes-the-acquisition-of-healthcare-linen-services-group) — `en`, 742 tokens, 0 env hits
13. [https://yorkcapital.com/state-of-the-loan-market](https://yorkcapital.com/state-of-the-loan-market) — `en`, 3,249 tokens, 5 env hits — keywords: `environment`×2, `waterfall`×1, `natural`×1, `air`×1
14. [https://yorkcapital.com/activism-is-the-no-1-way-to-create-superior-returns-hedge-fund-manager-jamie-dinan-says](https://yorkcapital.com/activism-is-the-no-1-way-to-create-superior-returns-hedge-fund-manager-jamie-dinan-says) — `en`, 421 tokens, 1 env hits — keywords: `environment`×1
15. [https://yorkcapital.com/junk-loan-market-tensions-signal-end-of-buyout-led-binge](https://yorkcapital.com/junk-loan-market-tensions-signal-end-of-buyout-led-binge) — `en`, 1,054 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `environment` × 4
- `environmental` × 3
- `waterfall` × 1
- `natural` × 1
- `air` × 1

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
