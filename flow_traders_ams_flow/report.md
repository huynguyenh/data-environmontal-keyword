# Word Count Report: https://www.flowtraders.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 17,043
- **env_word_count:** 63
- **env_orientation_raw:** 0.37%

## Multi-language alternates declared by site

- `en` → [https://flowtraders.com/](https://flowtraders.com/)

## Sources cited (pages crawled)

1. [https://flowtraders.com/](https://flowtraders.com/) — `en`, 377 tokens, 1 env hits — keywords: `environment`×1
2. [https://flowtraders.com/about-us/where-we-operate](https://flowtraders.com/about-us/where-we-operate) — `en`, 796 tokens, 2 env hits — keywords: `natural`×1, `environment`×1
3. [https://flowtraders.com/about-us/sustainability](https://flowtraders.com/about-us/sustainability) — `en`, 630 tokens, 33 env hits — keywords: `sustainable`×11, `energy`×6, `climate`×5, `environmental`×5, `emissions`×4, `environment`×2
4. [https://flowtraders.com/about/where-we-operate](https://flowtraders.com/about/where-we-operate) — `en`, 796 tokens, 2 env hits — keywords: `natural`×1, `environment`×1
5. [https://flowtraders.com/about](https://flowtraders.com/about) — `en`, 421 tokens, 5 env hits — keywords: `sustainability`×2, `environmental`×2, `sustainable`×1
6. [https://flowtraders.com/about-us/leadership](https://flowtraders.com/about-us/leadership) — `en`, 2,589 tokens, 7 env hits — keywords: `sustainability`×7
7. [https://flowtraders.com/working-at/technology](https://flowtraders.com/working-at/technology) — `en`, 2,358 tokens, 2 env hits — keywords: `environment`×2
8. [https://flowtraders.com/what-we-do/institutional-trading](https://flowtraders.com/what-we-do/institutional-trading) — `en`, 251 tokens, 2 env hits — keywords: `natural`×1, `recycling`×1
9. [https://flowtraders.com/what-we-do](https://flowtraders.com/what-we-do) — `en`, 513 tokens, 2 env hits — keywords: `environment`×2
10. [https://flowtraders.com/uk-disclaimer-digital](https://flowtraders.com/uk-disclaimer-digital) — `en`, 947 tokens, 0 env hits
11. [https://flowtraders.com/investors/investor-updates](https://flowtraders.com/investors/investor-updates) — `en`, 70 tokens, 0 env hits
12. [https://flowtraders.com/INITcapital](https://flowtraders.com/INITcapital) — `en`, 2 tokens, 0 env hits
13. [https://flowtraders.com/investors/corporate-governance/agm](https://flowtraders.com/investors/corporate-governance/agm) — `en`, 1,317 tokens, 0 env hits
14. [https://flowtraders.com/investors/press-releases](https://flowtraders.com/investors/press-releases) — `en`, 3,383 tokens, 0 env hits
15. [https://flowtraders.com/investors/corporate-governance](https://flowtraders.com/investors/corporate-governance) — `en`, 2,593 tokens, 7 env hits — keywords: `sustainability`×7

## Env-word breakdown (matched, in original language)

- `sustainability` × 16
- `sustainable` × 12
- `environment` × 9
- `environmental` × 7
- `energy` × 6
- `climate` × 5
- `emissions` × 4
- `natural` × 3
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
