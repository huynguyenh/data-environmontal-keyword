# Word Count Report: https://www.01fintech.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 17,686
- **env_word_count:** 57
- **env_orientation_raw:** 0.32%

## Multi-language alternates declared by site

- `en` → [https://01fgroup.com/01fintech](https://01fgroup.com/01fintech)

## Sources cited (pages crawled)

1. [https://01fgroup.com/01fintech](https://01fgroup.com/01fintech) — `en`, 336 tokens, 0 env hits
2. [https://01fgroup.com/about-menu](https://01fgroup.com/about-menu) — `en`, 5,340 tokens, 28 env hits — keywords: `energy`×10, `climate`×7, `sustainable`×6, `environment`×2, `ecological`×1, `solar`×1, `sustainability`×1
3. [https://01fgroup.com/about](https://01fgroup.com/about) — `en`, 5,340 tokens, 28 env hits — keywords: `energy`×10, `climate`×7, `sustainable`×6, `environment`×2, `ecological`×1, `solar`×1, `sustainability`×1
4. [https://01fgroup.com/what-makes-us-unique/commercial-impact](https://01fgroup.com/what-makes-us-unique/commercial-impact) — `en`, 85 tokens, 0 env hits
5. [https://01fgroup.com/01f-global-partner-solutions](https://01fgroup.com/01f-global-partner-solutions) — `en`, 390 tokens, 1 env hits — keywords: `energy`×1
6. [https://01fgroup.com/](https://01fgroup.com/) — `en`, 334 tokens, 0 env hits
7. [https://01fgroup.com/activities?tags=Portfolio](https://01fgroup.com/activities?tags=Portfolio) — `en`, 1,003 tokens, 0 env hits
8. [https://01fgroup.com/activities?tags=Events](https://01fgroup.com/activities?tags=Events) — `en`, 1,003 tokens, 0 env hits
9. [https://01fgroup.com/activities?tags=Media](https://01fgroup.com/activities?tags=Media) — `en`, 1,003 tokens, 0 env hits
10. [https://01fgroup.com/portfolio](https://01fgroup.com/portfolio) — `en`, 73 tokens, 0 env hits
11. [https://01fgroup.com/activities](https://01fgroup.com/activities) — `en`, 1,003 tokens, 0 env hits
12. [https://01fgroup.com/our-investment-strategies](https://01fgroup.com/our-investment-strategies) — `en`, 336 tokens, 0 env hits
13. [https://01fgroup.com/home](https://01fgroup.com/home) — `en`, 334 tokens, 0 env hits
14. [https://01fgroup.com/activities-menu](https://01fgroup.com/activities-menu) — `en`, 1,003 tokens, 0 env hits
15. [https://01fgroup.com/kenny-man](https://01fgroup.com/kenny-man) — `en`, 103 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 21
- `climate` × 14
- `sustainable` × 12
- `environment` × 4
- `ecological` × 2
- `solar` × 2
- `sustainability` × 2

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
