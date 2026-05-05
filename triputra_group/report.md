# Word Count Report: https://triputra-group.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** id, en (primary: `id`)
- **translated:** 0
- **total_word_count:** 3,157
- **env_word_count:** 10
- **env_orientation_raw:** 0.32%

## Multi-language alternates declared by site

- `id` → [https://triputra-group.com/](https://triputra-group.com/)
- `en` → [https://triputra-group.com/en/](https://triputra-group.com/en/)

## Sources cited (pages crawled)

1. [https://triputra-group.com/](https://triputra-group.com/) — `id`, 181 tokens, 0 env hits
2. [https://triputra-group.com/bisnis/trading-services](https://triputra-group.com/bisnis/trading-services) — `id`, 138 tokens, 1 env hits — keywords: `energy`×1
3. [https://triputra-group.com/give-back-to-the-nation/yayasan-aa-rachmat](https://triputra-group.com/give-back-to-the-nation/yayasan-aa-rachmat) — `id`, 641 tokens, 0 env hits
4. [https://triputra-group.com/bisnis/energy](https://triputra-group.com/bisnis/energy) — `id`, 130 tokens, 4 env hits — keywords: `energy`×4
5. [https://triputra-group.com/give-back-to-the-nation/pendidikan](https://triputra-group.com/give-back-to-the-nation/pendidikan) — `id`, 225 tokens, 0 env hits
6. [https://triputra-group.com/bisnis/education](https://triputra-group.com/bisnis/education) — `id`, 134 tokens, 1 env hits — keywords: `energy`×1
7. [https://triputra-group.com/en](https://triputra-group.com/en) — `en`, 197 tokens, 2 env hits — keywords: `environment`×1, `sustainable`×1
8. [https://triputra-group.com/ruang-untuk-tumbuh/culture-development-program](https://triputra-group.com/ruang-untuk-tumbuh/culture-development-program) — `id`, 183 tokens, 0 env hits
9. [https://triputra-group.com/bisnis/agribusiness](https://triputra-group.com/bisnis/agribusiness) — `id`, 151 tokens, 1 env hits — keywords: `energy`×1
10. [https://triputra-group.com/ruang-untuk-tumbuh/collaboration-program](https://triputra-group.com/ruang-untuk-tumbuh/collaboration-program) — `id`, 183 tokens, 0 env hits
11. [https://triputra-group.com/give-back-to-the-nation/sosial](https://triputra-group.com/give-back-to-the-nation/sosial) — `id`, 230 tokens, 0 env hits
12. [https://triputra-group.com/ruang-untuk-tumbuh/gradual-leadership-development-program](https://triputra-group.com/ruang-untuk-tumbuh/gradual-leadership-development-program) — `id`, 351 tokens, 0 env hits
13. [https://triputra-group.com/give-back-to-the-nation/dana-pensiun](https://triputra-group.com/give-back-to-the-nation/dana-pensiun) — `id`, 268 tokens, 0 env hits
14. [https://triputra-group.com/join-us](https://triputra-group.com/join-us) — `en`, 5 tokens, 0 env hits
15. [https://triputra-group.com/bisnis/manufacturing](https://triputra-group.com/bisnis/manufacturing) — `id`, 140 tokens, 1 env hits — keywords: `energy`×1

## Env-word breakdown (matched, in original language)

- `energy` × 8
- `environment` × 1
- `sustainable` × 1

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
