# Word Count Report: https://www.bigbangangels.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,073
- **env_word_count:** 25
- **env_orientation_raw:** 0.41%

## Multi-language alternates declared by site

- `en` → [https://www.bigbangangels.com/](https://www.bigbangangels.com/)

## Sources cited (pages crawled)

1. [https://bigbangangels.com/](https://bigbangangels.com/) — `en`, 115 tokens, 2 env hits — keywords: `sustainability`×1, `sustainable`×1
2. [https://bigbangangels.com/s-projects-side-by-side](https://bigbangangels.com/s-projects-side-by-side) — `en`, 212 tokens, 3 env hits — keywords: `environmental`×1, `sustainable`×1, `energy`×1
3. [https://bigbangangels.com/basecamp-nipa](https://bigbangangels.com/basecamp-nipa) — `en`, 247 tokens, 0 env hits
4. [https://bigbangangels.com/launchpad-boost](https://bigbangangels.com/launchpad-boost) — `en`, 503 tokens, 0 env hits
5. [https://bigbangangels.com/practices](https://bigbangangels.com/practices) — `en`, 348 tokens, 0 env hits
6. [https://bigbangangels.com/portfolio](https://bigbangangels.com/portfolio) — `en`, 462 tokens, 4 env hits — keywords: `sustainability`×1, `natural`×1, `water`×1, `eco-friendly`×1
7. [https://bigbangangels.com/community](https://bigbangangels.com/community) — `en`, 98 tokens, 0 env hits
8. [https://bigbangangels.com/bootcamp-nest](https://bigbangangels.com/bootcamp-nest) — `en`, 462 tokens, 4 env hits — keywords: `environment`×2, `eco-friendly`×1, `waste`×1
9. [https://bigbangangels.com/뉴스](https://bigbangangels.com/뉴스) — `ko`, 165 tokens, 0 env hits
10. [https://bigbangangels.com/launchpad-kisia](https://bigbangangels.com/launchpad-kisia) — `en`, 732 tokens, 5 env hits — keywords: `environment`×2, `environments`×2, `air`×1
11. [https://bigbangangels.com/team](https://bigbangangels.com/team) — `en`, 436 tokens, 1 env hits — keywords: `sustainability`×1
12. [https://bigbangangels.com/program](https://bigbangangels.com/program) — `en`, 292 tokens, 0 env hits
13. [https://bigbangangels.com/launchpad-big3](https://bigbangangels.com/launchpad-big3) — `en`, 839 tokens, 0 env hits
14. [https://bigbangangels.com/history](https://bigbangangels.com/history) — `en`, 124 tokens, 0 env hits
15. [https://bigbangangels.com/launchpadpoc](https://bigbangangels.com/launchpadpoc) — `en`, 1,038 tokens, 6 env hits — keywords: `waste`×3, `eco-friendly`×2, `energy`×1

## Env-word breakdown (matched, in original language)

- `eco-friendly` × 4
- `environment` × 4
- `waste` × 4
- `sustainability` × 3
- `sustainable` × 2
- `energy` × 2
- `environments` × 2
- `environmental` × 1
- `natural` × 1
- `water` × 1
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
