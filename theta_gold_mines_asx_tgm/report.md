# Word Count Report: https://www.thetagoldmines.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,552
- **env_word_count:** 25
- **env_orientation_raw:** 0.55%

## Multi-language alternates declared by site

- `en` → [https://thetagoldmines.com/](https://thetagoldmines.com/)

## Sources cited (pages crawled)

1. [https://thetagoldmines.com/](https://thetagoldmines.com/) — `en`, 343 tokens, 6 env hits — keywords: `sustainable`×5, `environmental`×1
2. [https://thetagoldmines.com/esg/social-responsibilities](https://thetagoldmines.com/esg/social-responsibilities) — `en`, 37 tokens, 2 env hits — keywords: `environmental`×2
3. [https://thetagoldmines.com/company/corporate-responsibility](https://thetagoldmines.com/company/corporate-responsibility) — `en`, 309 tokens, 2 env hits — keywords: `sustainable`×2
4. [https://thetagoldmines.com/esg/environmental-sustainability](https://thetagoldmines.com/esg/environmental-sustainability) — `en`, 23 tokens, 4 env hits — keywords: `environmental`×2, `sustainability`×2
5. [https://thetagoldmines.com/company/board-of-directors](https://thetagoldmines.com/company/board-of-directors) — `en`, 778 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://thetagoldmines.com/company/constitution](https://thetagoldmines.com/company/constitution) — `en`, 112 tokens, 0 env hits
7. [https://thetagoldmines.com/company/senior-management](https://thetagoldmines.com/company/senior-management) — `en`, 637 tokens, 9 env hits — keywords: `sustainable`×3, `environmental`×3, `environment`×1, `energy`×1, `environmentally`×1
8. [https://thetagoldmines.com/company/corporate-governance](https://thetagoldmines.com/company/corporate-governance) — `en`, 271 tokens, 0 env hits
9. [https://thetagoldmines.com/investor-centre/annual-reports](https://thetagoldmines.com/investor-centre/annual-reports) — `en`, 74 tokens, 0 env hits
10. [https://thetagoldmines.com/investor-centre/analysts-reports](https://thetagoldmines.com/investor-centre/analysts-reports) — `en`, 55 tokens, 0 env hits
11. [https://thetagoldmines.com/projects/other-key-projects](https://thetagoldmines.com/projects/other-key-projects) — `en`, 937 tokens, 0 env hits
12. [https://thetagoldmines.com/gallery](https://thetagoldmines.com/gallery) — `en`, 173 tokens, 0 env hits
13. [https://thetagoldmines.com/projects/resources-reserves](https://thetagoldmines.com/projects/resources-reserves) — `en`, 142 tokens, 0 env hits
14. [https://thetagoldmines.com/investor-centre/media-coverage](https://thetagoldmines.com/investor-centre/media-coverage) — `en`, 513 tokens, 1 env hits — keywords: `water`×1
15. [https://thetagoldmines.com/projects/organic-growth-strategy](https://thetagoldmines.com/projects/organic-growth-strategy) — `en`, 148 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 11
- `environmental` × 8
- `sustainability` × 2
- `environment` × 1
- `energy` × 1
- `environmentally` × 1
- `water` × 1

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
