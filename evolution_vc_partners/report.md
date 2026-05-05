# Word Count Report: https://www.evolutionvcp.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,342
- **env_word_count:** 8
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://evolutionvcp.com/](https://evolutionvcp.com/)

## Sources cited (pages crawled)

1. [https://evolutionvcp.com/](https://evolutionvcp.com/) — `en`, 45 tokens, 0 env hits
2. [https://evolutionvcp.com/technology](https://evolutionvcp.com/technology) — `en`, 7 tokens, 0 env hits
3. [https://evolutionvcp.com/technology-1](https://evolutionvcp.com/technology-1) — `mixed`, 7 tokens, 0 env hits
4. [https://evolutionvcp.com/advancedmaterials](https://evolutionvcp.com/advancedmaterials) — `de`, 14 tokens, 0 env hits
5. [https://evolutionvcp.com/fintech](https://evolutionvcp.com/fintech) — `fr`, 9 tokens, 0 env hits
6. [https://evolutionvcp.com/defense](https://evolutionvcp.com/defense) — `en`, 8 tokens, 0 env hits
7. [https://evolutionvcp.com/new-page-4](https://evolutionvcp.com/new-page-4) — `?`, 0 tokens, 0 env hits
8. [https://evolutionvcp.com/smokingandaccessories](https://evolutionvcp.com/smokingandaccessories) — `de`, 11 tokens, 0 env hits
9. [https://evolutionvcp.com/proptech](https://evolutionvcp.com/proptech) — `fr`, 6 tokens, 0 env hits
10. [https://evolutionvcp.com/edtech](https://evolutionvcp.com/edtech) — `fr`, 6 tokens, 0 env hits
11. [https://evolutionvcp.com/artificialintelligence](https://evolutionvcp.com/artificialintelligence) — `en`, 9 tokens, 0 env hits
12. [https://evolutionvcp.com/portfolio-1](https://evolutionvcp.com/portfolio-1) — `en`, 115 tokens, 0 env hits
13. [https://evolutionvcp.com/press](https://evolutionvcp.com/press) — `en`, 6,944 tokens, 8 env hits — keywords: `environment`×3, `air`×2, `preservation`×1, `energy`×1, `environments`×1
14. [https://evolutionvcp.com/portfolio-copy](https://evolutionvcp.com/portfolio-copy) — `fr`, 6 tokens, 0 env hits
15. [https://evolutionvcp.com/team](https://evolutionvcp.com/team) — `en`, 1,155 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `air` × 2
- `preservation` × 1
- `energy` × 1
- `environments` × 1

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
