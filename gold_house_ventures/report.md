# Word Count Report: https://www.goldhouse.org

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 61,673
- **env_word_count:** 47
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://goldhouse.org/](https://goldhouse.org/)

## Sources cited (pages crawled)

1. [https://goldhouse.org/](https://goldhouse.org/) — `en`, 341 tokens, 0 env hits
2. [https://goldhouse.org/about](https://goldhouse.org/about) — `en`, 779 tokens, 0 env hits
3. [https://goldhouse.org/social-impact](https://goldhouse.org/social-impact) — `?`, 0 tokens, 0 env hits
4. [https://goldhouse.org/about-old](https://goldhouse.org/about-old) — `en`, 525 tokens, 0 env hits
5. [https://goldhouse.org/census](https://goldhouse.org/census) — `en`, 114 tokens, 0 env hits
6. [https://goldhouse.org/gold-records/book-club](https://goldhouse.org/gold-records/book-club) — `en`, 375 tokens, 1 env hits — keywords: `climate`×1
7. [https://goldhouse.org/for-investors](https://goldhouse.org/for-investors) — `en`, 219 tokens, 0 env hits
8. [https://goldhouse.org/gold100](https://goldhouse.org/gold100) — `en`, 58,535 tokens, 46 env hits — keywords: `energy`×10, `environmental`×6, `sustainable`×6, `natural`×4, `climate`×4, `environment`×3, `conservation`×2, `water`×2, `carbon`×1, `preserving`×1, `recharge`×1, `waterhouse`×1, `waterloo`×1, `environments`×1, `sustainability`×1, `ecological`×1, `preservation`×1
9. [https://goldhouse.org/nominate](https://goldhouse.org/nominate) — `en`, 82 tokens, 0 env hits
10. [https://goldhouse.org/goldrush/apply](https://goldhouse.org/goldrush/apply) — `en`, 107 tokens, 0 env hits
11. [https://goldhouse.org/?page_id=7018](https://goldhouse.org/?page_id=7018) — `?`, 0 tokens, 0 env hits
12. [https://goldhouse.org/goldbridge](https://goldhouse.org/goldbridge) — `en`, 282 tokens, 0 env hits
13. [https://goldhouse.org/members-dashboard](https://goldhouse.org/members-dashboard) — `en`, 150 tokens, 0 env hits
14. [https://goldhouse.org/a100?y=2020](https://goldhouse.org/a100?y=2020) — `en`, 82 tokens, 0 env hits
15. [https://goldhouse.org/a100-archive](https://goldhouse.org/a100-archive) — `en`, 82 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 10
- `environmental` × 6
- `sustainable` × 6
- `climate` × 5
- `natural` × 4
- `environment` × 3
- `conservation` × 2
- `water` × 2
- `carbon` × 1
- `preserving` × 1
- `recharge` × 1
- `waterhouse` × 1
- `waterloo` × 1
- `environments` × 1
- `sustainability` × 1
- `ecological` × 1
- `preservation` × 1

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
