# Word Count Report: https://www.ycabventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, id (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,663
- **env_word_count:** 4
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://www.ycabventures.com/](https://www.ycabventures.com/)
- `id` → [https://www.ycabventures.com/id/](https://www.ycabventures.com/id/)

## Sources cited (pages crawled)

1. [https://ycabventures.com/](https://ycabventures.com/) — `en`, 313 tokens, 0 env hits
2. [https://ycabventures.com/about-us](https://ycabventures.com/about-us) — `en`, 575 tokens, 2 env hits — keywords: `sustainable`×2
3. [https://ycabventures.com/impact-investment](https://ycabventures.com/impact-investment) — `en`, 335 tokens, 0 env hits
4. [https://ycabventures.com/our-impact](https://ycabventures.com/our-impact) — `en`, 39 tokens, 0 env hits
5. [https://ycabventures.com/impact-investment/fund-profiles](https://ycabventures.com/impact-investment/fund-profiles) — `en`, 152 tokens, 0 env hits
6. [https://ycabventures.com/impact-investment/portfolio](https://ycabventures.com/impact-investment/portfolio) — `id`, 83 tokens, 0 env hits
7. [https://ycabventures.com/id/impact-investment-id](https://ycabventures.com/id/impact-investment-id) — `id`, 376 tokens, 0 env hits
8. [https://ycabventures.com/laporan-tahunan-keberlanjutan](https://ycabventures.com/laporan-tahunan-keberlanjutan) — `id`, 27 tokens, 0 env hits
9. [https://ycabventures.com/our-team](https://ycabventures.com/our-team) — `en`, 589 tokens, 0 env hits
10. [https://ycabventures.com/id](https://ycabventures.com/id) — `id`, 325 tokens, 0 env hits
11. [https://ycabventures.com/microfinance](https://ycabventures.com/microfinance) — `en`, 365 tokens, 1 env hits — keywords: `sustainable`×1
12. [https://ycabventures.com/news-media](https://ycabventures.com/news-media) — `en`, 12 tokens, 0 env hits
13. [https://ycabventures.com/mardiah-ari-a-story-of-strong-willed-mother-son](https://ycabventures.com/mardiah-ari-a-story-of-strong-willed-mother-son) — `en`, 522 tokens, 0 env hits
14. [https://ycabventures.com/nurbaiti-anything-to-keep-her-children-stay-in-school](https://ycabventures.com/nurbaiti-anything-to-keep-her-children-stay-in-school) — `en`, 497 tokens, 0 env hits
15. [https://ycabventures.com/tri-amini-strike-gold-with-salted-eggs](https://ycabventures.com/tri-amini-strike-gold-with-salted-eggs) — `en`, 453 tokens, 1 env hits — keywords: `energy`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 3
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
