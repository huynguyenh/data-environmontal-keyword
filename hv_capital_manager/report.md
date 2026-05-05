# Word Count Report: https://www.hvcapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 14,532
- **env_word_count:** 190
- **env_orientation_raw:** 1.31%

## Multi-language alternates declared by site

- `en` → [https://hvcapital.com/](https://hvcapital.com/)

## Sources cited (pages crawled)

1. [https://hvcapital.com/](https://hvcapital.com/) — `en`, 84 tokens, 0 env hits
2. [https://hvcapital.com/esg](https://hvcapital.com/esg) — `en`, 621 tokens, 2 env hits — keywords: `climate`×1, `sustainable`×1
3. [https://hvcapital.com/approach](https://hvcapital.com/approach) — `en`, 581 tokens, 0 env hits
4. [https://hvcapital.com/companies/sumup](https://hvcapital.com/companies/sumup) — `en`, 224 tokens, 0 env hits
5. [https://hvcapital.com/sfdr-statement](https://hvcapital.com/sfdr-statement) — `en`, 8,962 tokens, 155 env hits — keywords: `environmental`×84, `sustainable`×25, `sustainability`×13, `air`×8, `environmentally`×7, `energy`×4, `natural`×4, `emissions`×4, `fertilizers`×4, `climate`×2
6. [https://hvcapital.com/companies](https://hvcapital.com/companies) — `en`, 193 tokens, 1 env hits — keywords: `climate`×1
7. [https://hvcapital.com/imprint](https://hvcapital.com/imprint) — `en`, 371 tokens, 0 env hits
8. [https://hvcapital.com/team](https://hvcapital.com/team) — `en`, 656 tokens, 0 env hits
9. [https://hvcapital.com/companies/sennder](https://hvcapital.com/companies/sennder) — `en`, 367 tokens, 0 env hits
10. [https://hvcapital.com/companies/agreena](https://hvcapital.com/companies/agreena) — `en`, 430 tokens, 17 env hits — keywords: `climate`×6, `carbon`×3, `sustainability`×2, `sustainable`×2, `natural`×1, `environmental`×1, `emissions`×1, `ecological`×1
11. [https://hvcapital.com/companies/enpal](https://hvcapital.com/companies/enpal) — `en`, 449 tokens, 13 env hits — keywords: `energy`×8, `solar`×2, `climate`×2, `solar-powered`×1
12. [https://hvcapital.com/companies/storyblok](https://hvcapital.com/companies/storyblok) — `en`, 474 tokens, 0 env hits
13. [https://hvcapital.com/companies/upvest](https://hvcapital.com/companies/upvest) — `en`, 304 tokens, 1 env hits — keywords: `environment`×1
14. [https://hvcapital.com/companies/zalando](https://hvcapital.com/companies/zalando) — `en`, 411 tokens, 1 env hits — keywords: `sustainable`×1
15. [https://hvcapital.com/companies/delivery-hero](https://hvcapital.com/companies/delivery-hero) — `en`, 405 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 85
- `sustainable` × 29
- `sustainability` × 15
- `climate` × 12
- `energy` × 12
- `air` × 8
- `environmentally` × 7
- `natural` × 5
- `emissions` × 5
- `fertilizers` × 4
- `carbon` × 3
- `solar` × 2
- `ecological` × 1
- `solar-powered` × 1
- `environment` × 1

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
