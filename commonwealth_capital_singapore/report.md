# Word Count Report: https://www.commonwealthcapital.asia

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,194
- **env_word_count:** 7
- **env_orientation_raw:** 0.22%

## Multi-language alternates declared by site

- `en` → [https://commonwealthcapital.asia/](https://commonwealthcapital.asia/)

## Sources cited (pages crawled)

1. [https://commonwealthcapital.asia/](https://commonwealthcapital.asia/) — `en`, 482 tokens, 0 env hits
2. [https://commonwealthcapital.asia/swissbake](https://commonwealthcapital.asia/swissbake) — `en`, 100 tokens, 1 env hits — keywords: `environment`×1
3. [https://commonwealthcapital.asia/souperfoods](https://commonwealthcapital.asia/souperfoods) — `en`, 80 tokens, 2 env hits — keywords: `preserves`×1, `preservatives`×1
4. [https://commonwealthcapital.asia/portopantry](https://commonwealthcapital.asia/portopantry) — `en`, 130 tokens, 0 env hits
5. [https://commonwealthcapital.asia/cso](https://commonwealthcapital.asia/cso) — `en`, 50 tokens, 0 env hits
6. [https://commonwealthcapital.asia/uvaxx](https://commonwealthcapital.asia/uvaxx) — `en`, 140 tokens, 0 env hits
7. [https://commonwealthcapital.asia/fso](https://commonwealthcapital.asia/fso) — `en`, 65 tokens, 0 env hits
8. [https://commonwealthcapital.asia/cfs](https://commonwealthcapital.asia/cfs) — `en`, 83 tokens, 0 env hits
9. [https://commonwealthcapital.asia/kct](https://commonwealthcapital.asia/kct) — `en`, 134 tokens, 0 env hits
10. [https://commonwealthcapital.asia/bro](https://commonwealthcapital.asia/bro) — `en`, 83 tokens, 0 env hits
11. [https://commonwealthcapital.asia/zacmeat](https://commonwealthcapital.asia/zacmeat) — `en`, 149 tokens, 0 env hits
12. [https://commonwealthcapital.asia/latestnews](https://commonwealthcapital.asia/latestnews) — `en`, 1,383 tokens, 4 env hits — keywords: `sustainable`×3, `sustainability`×1
13. [https://commonwealthcapital.asia/mojo](https://commonwealthcapital.asia/mojo) — `en`, 99 tokens, 0 env hits
14. [https://commonwealthcapital.asia/nkn](https://commonwealthcapital.asia/nkn) — `en`, 95 tokens, 0 env hits
15. [https://commonwealthcapital.asia/cwc](https://commonwealthcapital.asia/cwc) — `en`, 121 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 3
- `environment` × 1
- `preserves` × 1
- `preservatives` × 1
- `sustainability` × 1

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
