# Word Count Report: https://www.gu3.co.jp

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** pt
- **languages_available:** ja (primary: `ja`)
- **translated:** 0
- **total_word_count:** 17,259
- **env_word_count:** 3
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `ja` → [https://gu3.co.jp:443/](https://gu3.co.jp:443/)

## Sources cited (pages crawled)

1. [https://gu3.co.jp:443/](https://gu3.co.jp:443/) — `pt`, 148 tokens, 0 env hits
2. [https://gu3.co.jp:443/sustainability](https://gu3.co.jp:443/sustainability) — `pt`, 363 tokens, 0 env hits
3. [https://gu3.co.jp:443/sustainability/disclosure](https://gu3.co.jp:443/sustainability/disclosure) — `pt`, 852 tokens, 1 env hits — keywords: `energy`×1
4. [https://gu3.co.jp:443/company](https://gu3.co.jp:443/company) — `mixed`, 2,048 tokens, 0 env hits
5. [https://gu3.co.jp:443/company/access](https://gu3.co.jp:443/company/access) — `pt`, 402 tokens, 0 env hits
6. [https://gu3.co.jp:443/company/history](https://gu3.co.jp:443/company/history) — `pt`, 573 tokens, 0 env hits
7. [https://gu3.co.jp:443/company/activities](https://gu3.co.jp:443/company/activities) — `pt`, 310 tokens, 0 env hits
8. [https://gu3.co.jp:443/blockchain/portfolio](https://gu3.co.jp:443/blockchain/portfolio) — `pt`, 17 tokens, 0 env hits
9. [https://gu3.co.jp:443/blockchain](https://gu3.co.jp:443/blockchain) — `pt`, 107 tokens, 0 env hits
10. [https://gu3.co.jp:443/news](https://gu3.co.jp:443/news) — `pt`, 587 tokens, 0 env hits
11. [https://gu3.co.jp:443/ir](https://gu3.co.jp:443/ir) — `pt`, 93 tokens, 0 env hits
12. [https://gu3.co.jp:443/policy](https://gu3.co.jp:443/policy) — `pt`, 10,744 tokens, 2 env hits — keywords: `preserve`×2
13. [https://gu3.co.jp:443/en](https://gu3.co.jp:443/en) — `en`, 50 tokens, 0 env hits
14. [https://gu3.co.jp:443/game](https://gu3.co.jp:443/game) — `pt`, 285 tokens, 0 env hits
15. [https://gu3.co.jp:443/sitepolicy](https://gu3.co.jp:443/sitepolicy) — `pt`, 680 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preserve` × 2
- `energy` × 1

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
