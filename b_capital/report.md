# Word Count Report: https://www.b.is

## Summary

- **crawl_status:** success
- **pages_crawled:** 8
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 732
- **env_word_count:** 19
- **env_orientation_raw:** 2.60%

## Multi-language alternates declared by site

- `en` → [https://b.is/](https://b.is/)

## Sources cited (pages crawled)

1. [https://b.is/](https://b.is/) — `en`, 86 tokens, 2 env hits — keywords: `environment`×1, `sustainable`×1
2. [https://b.is/portfolio-1/vaxa](https://b.is/portfolio-1/vaxa) — `en`, 113 tokens, 6 env hits — keywords: `environment`×1, `sustainable`×1, `sustainability`×1, `energy`×1, `water`×1, `climate`×1
3. [https://b.is/portfolio-1/jurt](https://b.is/portfolio-1/jurt) — `en`, 91 tokens, 3 env hits — keywords: `sustainable`×1, `water`×1, `sustainability`×1
4. [https://b.is/portfolio-1/overtune](https://b.is/portfolio-1/overtune) — `en`, 107 tokens, 0 env hits
5. [https://b.is/portfolio-1/hallgruppen](https://b.is/portfolio-1/hallgruppen) — `en`, 88 tokens, 2 env hits — keywords: `sustainable`×1, `eco-friendly`×1
6. [https://b.is/portfolio-1/spp](https://b.is/portfolio-1/spp) — `en`, 89 tokens, 2 env hits — keywords: `sustainable`×1, `water`×1
7. [https://b.is/portfolio-1/adara](https://b.is/portfolio-1/adara) — `en`, 72 tokens, 2 env hits — keywords: `sustainable`×1, `energy-efficient`×1
8. [https://b.is/portfolio-1](https://b.is/portfolio-1) — `en`, 86 tokens, 2 env hits — keywords: `environment`×1, `sustainable`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 7
- `environment` × 3
- `water` × 3
- `sustainability` × 2
- `energy` × 1
- `climate` × 1
- `eco-friendly` × 1
- `energy-efficient` × 1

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
