# Word Count Report: https://www.socialcapital.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 7
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 49,244
- **env_word_count:** 88
- **env_orientation_raw:** 0.18%

## Sources cited (pages crawled)

1. [https://socialcapital.com/](https://socialcapital.com/) — `ca`, 30 tokens, 0 env hits
2. [https://socialcapital.com/about](https://socialcapital.com/about) — `en`, 413 tokens, 4 env hits — keywords: `sustainable`×2, `energy`×2
3. [https://socialcapital.com/annual-letters](https://socialcapital.com/annual-letters) — `en`, 245 tokens, 0 env hits
4. [https://socialcapital.com/ideas/2021-annual-letter](https://socialcapital.com/ideas/2021-annual-letter) — `en`, 12,346 tokens, 34 env hits — keywords: `energy`×16, `climate`×6, `solar`×6, `waters`×2, `natural`×2, `sustainable`×2
5. [https://socialcapital.com/ideas/2020-annual-letter](https://socialcapital.com/ideas/2020-annual-letter) — `en`, 12,528 tokens, 20 env hits — keywords: `climate`×8, `eroded`×4, `natural`×4, `water`×2, `environment`×2
6. [https://socialcapital.com/ideas/2019-annual-letter](https://socialcapital.com/ideas/2019-annual-letter) — `en`, 13,346 tokens, 18 env hits — keywords: `climate`×6, `wasting`×2, `energy`×2, `carbon`×2, `sustainable`×2, `externalities`×2, `environment`×2
7. [https://socialcapital.com/ideas/2018-annual-letter](https://socialcapital.com/ideas/2018-annual-letter) — `en`, 10,336 tokens, 12 env hits — keywords: `wasteful`×2, `air`×2, `environment`×2, `pollution`×2, `water`×2, `ecology`×2
8. [https://socialcapital.com/team](https://socialcapital.com/team) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 20
- `climate` × 20
- `sustainable` × 6
- `natural` × 6
- `solar` × 6
- `environment` × 6
- `eroded` × 4
- `water` × 4
- `waters` × 2
- `wasting` × 2
- `carbon` × 2
- `externalities` × 2
- `wasteful` × 2
- `air` × 2
- `pollution` × 2
- `ecology` × 2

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
