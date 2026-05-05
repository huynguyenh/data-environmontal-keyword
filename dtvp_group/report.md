# Word Count Report: https://www.atumventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 9
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,739
- **env_word_count:** 11
- **env_orientation_raw:** 0.29%

## Multi-language alternates declared by site

- `en` → [https://atumventures.com/](https://atumventures.com/)

## Sources cited (pages crawled)

1. [https://atumventures.com/](https://atumventures.com/) — `en`, 387 tokens, 6 env hits — keywords: `energy`×5, `climate`×1
2. [https://atumventures.com/what-we-do](https://atumventures.com/what-we-do) — `en`, 484 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://atumventures.com/raisethebar](https://atumventures.com/raisethebar) — `en`, 320 tokens, 3 env hits — keywords: `energy`×1, `water`×1, `waste`×1
4. [https://atumventures.com/let-s-connect](https://atumventures.com/let-s-connect) — `en`, 86 tokens, 0 env hits
5. [https://atumventures.com/resources](https://atumventures.com/resources) — `en`, 47 tokens, 0 env hits
6. [https://atumventures.com/collective](https://atumventures.com/collective) — `en`, 600 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://atumventures.com/portfolio](https://atumventures.com/portfolio) — `en`, 294 tokens, 0 env hits
8. [https://atumventures.com/build-with-us](https://atumventures.com/build-with-us) — `en`, 10 tokens, 0 env hits
9. [https://atumventures.com/data-protection-notice-for-customers](https://atumventures.com/data-protection-notice-for-customers) — `en`, 1,511 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 6
- `sustainable` × 2
- `climate` × 1
- `water` × 1
- `waste` × 1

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
