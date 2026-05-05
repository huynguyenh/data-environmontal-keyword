# Word Count Report: https://www.jendela360.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** en, id (primary: `en`)
- **translated:** 0
- **total_word_count:** 31,470
- **env_word_count:** 24
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://jendela360.com/en](https://jendela360.com/en)
- `id` → [https://jendela360.com](https://jendela360.com)

## Sources cited (pages crawled)

1. [https://jendela360.com/](https://jendela360.com/) — `id`, 1,843 tokens, 0 env hits
2. [https://jendela360.com/about-us](https://jendela360.com/about-us) — `id`, 348 tokens, 0 env hits
3. [https://jendela360.com/en/about-us](https://jendela360.com/en/about-us) — `en`, 361 tokens, 3 env hits — keywords: `energy`×2, `waste`×1
4. [https://jendela360.com/sewa-apartemen-serpong-garden-apartment](https://jendela360.com/sewa-apartemen-serpong-garden-apartment) — `id`, 1,261 tokens, 0 env hits
5. [https://jendela360.com/sewa-apartemen-istana-sahid-apartment](https://jendela360.com/sewa-apartemen-istana-sahid-apartment) — `id`, 2,317 tokens, 3 env hits — keywords: `air`×3
6. [https://jendela360.com/sewa-apartemen-kempinski-grand-indonesia-apartment](https://jendela360.com/sewa-apartemen-kempinski-grand-indonesia-apartment) — `id`, 1,781 tokens, 2 env hits — keywords: `air`×2
7. [https://jendela360.com/sewa-apartemen-callia-apartment](https://jendela360.com/sewa-apartemen-callia-apartment) — `id`, 2,948 tokens, 2 env hits — keywords: `air`×2
8. [https://jendela360.com/sewa-apartemen-four-winds](https://jendela360.com/sewa-apartemen-four-winds) — `id`, 2,883 tokens, 3 env hits — keywords: `air`×3
9. [https://jendela360.com/sewa-apartemen-urban-heights-residence](https://jendela360.com/sewa-apartemen-urban-heights-residence) — `id`, 2,191 tokens, 0 env hits
10. [https://jendela360.com/sewa-apartemen-the-mansion-kemang](https://jendela360.com/sewa-apartemen-the-mansion-kemang) — `id`, 2,823 tokens, 2 env hits — keywords: `air`×2
11. [https://jendela360.com/sewa-apartemen-sudirman-hill-residence](https://jendela360.com/sewa-apartemen-sudirman-hill-residence) — `id`, 2,262 tokens, 2 env hits — keywords: `air`×2
12. [https://jendela360.com/sewa-apartemen-lucky-tower-residence](https://jendela360.com/sewa-apartemen-lucky-tower-residence) — `id`, 2,328 tokens, 1 env hits — keywords: `air`×1
13. [https://jendela360.com/sewa-apartemen-somerset-permata-berlian-residence](https://jendela360.com/sewa-apartemen-somerset-permata-berlian-residence) — `id`, 2,716 tokens, 2 env hits — keywords: `air`×2
14. [https://jendela360.com/sewa-apartemen-gardenia-boulevard-apartment](https://jendela360.com/sewa-apartemen-gardenia-boulevard-apartment) — `id`, 3,060 tokens, 2 env hits — keywords: `air`×2
15. [https://jendela360.com/sewa-apartemen-paradise-mansion-apartment](https://jendela360.com/sewa-apartemen-paradise-mansion-apartment) — `id`, 2,348 tokens, 2 env hits — keywords: `waterpark`×1, `air`×1

## Env-word breakdown (matched, in original language)

- `air` × 20
- `energy` × 2
- `waste` × 1
- `waterpark` × 1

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
