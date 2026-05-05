# Word Count Report: https://www.halodoc.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** id (primary: `id`)
- **translated:** 0
- **total_word_count:** 17,648
- **env_word_count:** 18
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `id` → [https://halodoc.com/](https://halodoc.com/)

## Sources cited (pages crawled)

1. [https://halodoc.com/](https://halodoc.com/) — `id`, 199 tokens, 0 env hits
2. [https://halodoc.com/kesehatan](https://halodoc.com/kesehatan) — `en`, 212 tokens, 1 env hits — keywords: `air`×1
3. [https://halodoc.com/artikel](https://halodoc.com/artikel) — `id`, 273 tokens, 0 env hits
4. [https://halodoc.com/kesehatan/abdominal-migrain](https://halodoc.com/kesehatan/abdominal-migrain) — `id`, 1,310 tokens, 1 env hits — keywords: `air`×1
5. [https://halodoc.com/kesehatan/abilify](https://halodoc.com/kesehatan/abilify) — `id`, 1,615 tokens, 1 env hits — keywords: `air`×1
6. [https://halodoc.com/kesehatan/ablasi-retina](https://halodoc.com/kesehatan/ablasi-retina) — `id`, 1,437 tokens, 0 env hits
7. [https://halodoc.com/kesehatan/abses](https://halodoc.com/kesehatan/abses) — `id`, 2,397 tokens, 2 env hits — keywords: `air`×2
8. [https://halodoc.com/kesehatan/abses-gigi](https://halodoc.com/kesehatan/abses-gigi) — `id`, 1,754 tokens, 2 env hits — keywords: `air`×2
9. [https://halodoc.com/kesehatan/abses-hati](https://halodoc.com/kesehatan/abses-hati) — `id`, 1,101 tokens, 0 env hits
10. [https://halodoc.com/kesehatan/abses-otak](https://halodoc.com/kesehatan/abses-otak) — `id`, 1,019 tokens, 0 env hits
11. [https://halodoc.com/kesehatan/abses-paru](https://halodoc.com/kesehatan/abses-paru) — `id`, 1,673 tokens, 0 env hits
12. [https://halodoc.com/kesehatan/abses-payudara](https://halodoc.com/kesehatan/abses-payudara) — `id`, 951 tokens, 0 env hits
13. [https://halodoc.com/kesehatan/abses-perianal](https://halodoc.com/kesehatan/abses-perianal) — `id`, 1,451 tokens, 6 env hits — keywords: `air`×6
14. [https://halodoc.com/kesehatan/abses-peritonsil](https://halodoc.com/kesehatan/abses-peritonsil) — `id`, 1,284 tokens, 4 env hits — keywords: `air`×4
15. [https://halodoc.com/kesehatan/acarbose](https://halodoc.com/kesehatan/acarbose) — `id`, 972 tokens, 1 env hits — keywords: `air`×1

## Env-word breakdown (matched, in original language)

- `air` × 18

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
