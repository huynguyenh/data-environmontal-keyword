# Word Count Report: https://altair.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,797
- **env_word_count:** 18
- **env_orientation_raw:** 0.26%

## Multi-language alternates declared by site

- `en` → [https://altair.vc/](https://altair.vc/)

## Sources cited (pages crawled)

1. [https://altair.vc/](https://altair.vc/) — `en`, 471 tokens, 0 env hits
2. [https://altair.vc/investors](https://altair.vc/investors) — `en`, 153 tokens, 0 env hits
3. [https://altair.vc/team](https://altair.vc/team) — `en`, 29 tokens, 0 env hits
4. [https://altair.vc/media](https://altair.vc/media) — `cy`, 2 tokens, 0 env hits
5. [https://altair.vc/portfolio](https://altair.vc/portfolio) — `en`, 1,775 tokens, 8 env hits — keywords: `natural`×4, `sustainability`×2, `energy`×2
6. [https://altair.vc/policy](https://altair.vc/policy) — `en`, 1,538 tokens, 0 env hits
7. [https://altair.vc/how](https://altair.vc/how) — `en`, 163 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://altair.vc/old_portfolio](https://altair.vc/old_portfolio) — `en`, 2,461 tokens, 9 env hits — keywords: `natural`×4, `sustainability`×2, `energy`×2, `environment`×1
9. [https://altair.vc/abo1updates](https://altair.vc/abo1updates) — `en`, 37 tokens, 0 env hits
10. [https://altair.vc/abo2updates](https://altair.vc/abo2updates) — `en`, 37 tokens, 0 env hits
11. [https://altair.vc/altair_ii_data_room](https://altair.vc/altair_ii_data_room) — `en`, 12 tokens, 0 env hits
12. [https://altair.vc/altair_v_updates](https://altair.vc/altair_v_updates) — `en`, 34 tokens, 0 env hits
13. [https://altair.vc/page73629503.html](https://altair.vc/page73629503.html) — `en`, 85 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 8
- `sustainability` × 4
- `energy` × 4
- `sustainable` × 1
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
