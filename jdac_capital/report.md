# Word Count Report: https://www.jdac.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 2,567
- **env_word_count:** 2
- **env_orientation_raw:** 0.08%

## Sources cited (pages crawled)

1. [https://jdac.com/](https://jdac.com/) — `en`, 781 tokens, 0 env hits
2. [https://jdac.com/partnerships](https://jdac.com/partnerships) — `en`, 495 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://jdac.com/manifesto](https://jdac.com/manifesto) — `en`, 162 tokens, 0 env hits
4. [https://jdac.com/partnerships/abhi](https://jdac.com/partnerships/abhi) — `en`, 99 tokens, 0 env hits
5. [https://jdac.com/partnerships/advance-ai](https://jdac.com/partnerships/advance-ai) — `en`, 98 tokens, 0 env hits
6. [https://jdac.com/partnerships/ant-group](https://jdac.com/partnerships/ant-group) — `en`, 92 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://jdac.com/partnerships/atome](https://jdac.com/partnerships/atome) — `en`, 102 tokens, 0 env hits
8. [https://jdac.com/partnerships/bank-jago](https://jdac.com/partnerships/bank-jago) — `en`, 93 tokens, 0 env hits
9. [https://jdac.com/partnerships/gusto](https://jdac.com/partnerships/gusto) — `en`, 91 tokens, 0 env hits
10. [https://jdac.com/partnerships/metromile](https://jdac.com/partnerships/metromile) — `en`, 89 tokens, 0 env hits
11. [https://jdac.com/partnerships/oxygen](https://jdac.com/partnerships/oxygen) — `en`, 92 tokens, 0 env hits
12. [https://jdac.com/partnerships/stashfin](https://jdac.com/partnerships/stashfin) — `en`, 91 tokens, 0 env hits
13. [https://jdac.com/partnerships/convenience-bee](https://jdac.com/partnerships/convenience-bee) — `en`, 97 tokens, 0 env hits
14. [https://jdac.com/partnerships/ginee](https://jdac.com/partnerships/ginee) — `en`, 93 tokens, 0 env hits
15. [https://jdac.com/partnerships/gojek](https://jdac.com/partnerships/gojek) — `en`, 92 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2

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
