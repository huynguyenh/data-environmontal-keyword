# Word Count Report: https://newlunaventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 7
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,664
- **env_word_count:** 40
- **env_orientation_raw:** 1.50%

## Multi-language alternates declared by site

- `en` → [https://newlunaventures.com/](https://newlunaventures.com/)

## Sources cited (pages crawled)

1. [https://newlunaventures.com/](https://newlunaventures.com/) — `en`, 1,102 tokens, 17 env hits — keywords: `sustainable`×7, `energy`×3, `water`×2, `sustainability`×2, `environmental`×2, `environment`×1
2. [https://newlunaventures.com/values](https://newlunaventures.com/values) — `en`, 347 tokens, 4 env hits — keywords: `environmental`×4
3. [https://newlunaventures.com/portfolio](https://newlunaventures.com/portfolio) — `en`, 618 tokens, 14 env hits — keywords: `natural`×4, `energy`×4, `sustainable`×2, `environmental`×2, `environment`×1, `waterways`×1
4. [https://newlunaventures.com/library](https://newlunaventures.com/library) — `en`, 200 tokens, 2 env hits — keywords: `environment`×1, `emissions`×1
5. [https://newlunaventures.com/connect](https://newlunaventures.com/connect) — `en`, 50 tokens, 0 env hits
6. [https://newlunaventures.com/learn](https://newlunaventures.com/learn) — `en`, 172 tokens, 3 env hits — keywords: `sustainable`×2, `environment`×1
7. [https://newlunaventures.com/operational-support](https://newlunaventures.com/operational-support) — `en`, 175 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 11
- `environmental` × 8
- `energy` × 7
- `environment` × 4
- `natural` × 4
- `water` × 2
- `sustainability` × 2
- `waterways` × 1
- `emissions` × 1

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
