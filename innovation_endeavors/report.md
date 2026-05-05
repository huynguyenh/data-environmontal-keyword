# Word Count Report: https://www.innovationendeavors.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,277
- **env_word_count:** 36
- **env_orientation_raw:** 0.49%

## Multi-language alternates declared by site

- `en` → [https://innovationendeavors.com/](https://innovationendeavors.com/)

## Sources cited (pages crawled)

1. [https://innovationendeavors.com/](https://innovationendeavors.com/) — `en`, 569 tokens, 1 env hits — keywords: `climate`×1
2. [https://innovationendeavors.com/about](https://innovationendeavors.com/about) — `en`, 292 tokens, 0 env hits
3. [https://innovationendeavors.com/team](https://innovationendeavors.com/team) — `en`, 193 tokens, 0 env hits
4. [https://innovationendeavors.com/insights](https://innovationendeavors.com/insights) — `en`, 468 tokens, 0 env hits
5. [https://innovationendeavors.com/portfolio](https://innovationendeavors.com/portfolio) — `en`, 456 tokens, 3 env hits — keywords: `climate`×2, `environments`×1
6. [https://innovationendeavors.com/portfolio?category=Physical+Economy](https://innovationendeavors.com/portfolio?category=Physical+Economy) — `en`, 456 tokens, 3 env hits — keywords: `climate`×2, `environments`×1
7. [https://innovationendeavors.com/thesis/physical-economy](https://innovationendeavors.com/thesis/physical-economy) — `en`, 838 tokens, 13 env hits — keywords: `energy`×6, `climate`×4, `carbon`×2, `emissions`×1
8. [https://innovationendeavors.com/curiosity-camp](https://innovationendeavors.com/curiosity-camp) — `en`, 315 tokens, 1 env hits — keywords: `climate`×1
9. [https://innovationendeavors.com/portfolio?category=Engineering+Health](https://innovationendeavors.com/portfolio?category=Engineering+Health) — `en`, 456 tokens, 3 env hits — keywords: `climate`×2, `environments`×1
10. [https://innovationendeavors.com/thesis/intelligent-software](https://innovationendeavors.com/thesis/intelligent-software) — `en`, 681 tokens, 2 env hits — keywords: `climate`×1, `energy`×1
11. [https://innovationendeavors.com/portfolio?category=Computing+Infrastructure](https://innovationendeavors.com/portfolio?category=Computing+Infrastructure) — `en`, 456 tokens, 3 env hits — keywords: `climate`×2, `environments`×1
12. [https://innovationendeavors.com/thesis/engineering-health](https://innovationendeavors.com/thesis/engineering-health) — `en`, 775 tokens, 2 env hits — keywords: `climate`×1, `energy`×1
13. [https://innovationendeavors.com/thesis/computing-infrastructure](https://innovationendeavors.com/thesis/computing-infrastructure) — `en`, 750 tokens, 2 env hits — keywords: `climate`×1, `energy`×1
14. [https://innovationendeavors.com/portfolio?category=Intelligent+Software](https://innovationendeavors.com/portfolio?category=Intelligent+Software) — `en`, 456 tokens, 3 env hits — keywords: `climate`×2, `environments`×1
15. [https://innovationendeavors.com/rdi-registration](https://innovationendeavors.com/rdi-registration) — `en`, 116 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 19
- `energy` × 9
- `environments` × 5
- `carbon` × 2
- `emissions` × 1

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
