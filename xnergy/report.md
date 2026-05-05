# Word Count Report: https://www.xnergytech.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 1
- **language_detected:** en
- **languages_available:** en, ko, jp, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,149
- **env_word_count:** 9
- **env_orientation_raw:** 0.78%

## Multi-language alternates declared by site

- `en` → [https://www.xnergytech.com/en/](https://www.xnergytech.com/en/)
- `ko` → [https://www.xnergytech.com/ko/](https://www.xnergytech.com/ko/)
- `jp` → [https://www.xnergytech.com/jp/](https://www.xnergytech.com/jp/)
- `zh` → [https://www.xnergytech.com/zh/](https://www.xnergytech.com/zh/)

## Sources cited (pages crawled)

1. [https://xnergytech.com/en](https://xnergytech.com/en) — `en`, 1,149 tokens, 9 env hits — keywords: `sustainable`×4, `sustainability`×2, `energy`×1, `environmental`×1, `environments`×1
2. [https://xnergytech.com/en/aboutus](https://xnergytech.com/en/aboutus) — `?`, 0 tokens, 0 env hits
3. [https://xnergytech.com/aboutus](https://xnergytech.com/aboutus) — `?`, 0 tokens, 0 env hits
4. [https://xnergytech.com/en/docs-category/brochures-en](https://xnergytech.com/en/docs-category/brochures-en) — `?`, 0 tokens, 0 env hits
5. [https://xnergytech.com/en/beyond-series](https://xnergytech.com/en/beyond-series) — `?`, 0 tokens, 0 env hits
6. [https://xnergytech.com/news-and-events](https://xnergytech.com/news-and-events) — `?`, 0 tokens, 0 env hits
7. [https://xnergytech.com/en/sunden-korea-xnergy-distributor](https://xnergytech.com/en/sunden-korea-xnergy-distributor) — `?`, 0 tokens, 0 env hits
8. [https://xnergytech.com/en/distributor-kickoff-meeting-training-workshop](https://xnergytech.com/en/distributor-kickoff-meeting-training-workshop) — `?`, 0 tokens, 0 env hits
9. [https://xnergytech.com/en/news-and-events](https://xnergytech.com/en/news-and-events) — `?`, 0 tokens, 0 env hits
10. [https://xnergytech.com/beyond-series](https://xnergytech.com/beyond-series) — `?`, 0 tokens, 0 env hits
11. [https://xnergytech.com/phoenix-series](https://xnergytech.com/phoenix-series) — `?`, 0 tokens, 0 env hits
12. [https://xnergytech.com/en/phoenix-series](https://xnergytech.com/en/phoenix-series) — `?`, 0 tokens, 0 env hits
13. [https://xnergytech.com/casestudies](https://xnergytech.com/casestudies) — `?`, 0 tokens, 0 env hits
14. [https://xnergytech.com/docs-category/brochures-en](https://xnergytech.com/docs-category/brochures-en) — `?`, 0 tokens, 0 env hits
15. [https://xnergytech.com/](https://xnergytech.com/) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 4
- `sustainability` × 2
- `energy` × 1
- `environmental` × 1
- `environments` × 1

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
