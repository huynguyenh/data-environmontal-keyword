# Word Count Report: https://www.kodland.org

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, es, pt, id, it, tr, pl, ru, kz (primary: `en`)
- **translated:** 0
- **total_word_count:** 15,322
- **env_word_count:** 13
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://www.kodland.org/](https://www.kodland.org/)
- `es` → [https://www.kodland.org/es](https://www.kodland.org/es)
- `pt` → [https://www.kodland.org/pt](https://www.kodland.org/pt)
- `id` → [https://www.kodland.org/id](https://www.kodland.org/id)
- `it` → [https://www.kodland.org/it](https://www.kodland.org/it)
- `tr` → [https://www.kodland.org/tr](https://www.kodland.org/tr)
- `pl` → [https://www.kodland.org/pl](https://www.kodland.org/pl)
- `ru` → [https://www.kodland.org/ru](https://www.kodland.org/ru)
- `kz` → [https://www.kodland.org/kz](https://www.kodland.org/kz)

## Sources cited (pages crawled)

1. [https://kodland.org/](https://kodland.org/) — `en`, 2,852 tokens, 3 env hits — keywords: `environment`×3
2. [https://kodland.org/about](https://kodland.org/about) — `en`, 372 tokens, 0 env hits
3. [https://kodland.org/kz/about](https://kodland.org/kz/about) — `ru`, 35 tokens, 0 env hits
4. [https://kodland.org/pt/about](https://kodland.org/pt/about) — `pt`, 387 tokens, 0 env hits
5. [https://kodland.org/es/about](https://kodland.org/es/about) — `es`, 408 tokens, 0 env hits
6. [https://kodland.org/id/about](https://kodland.org/id/about) — `id`, 298 tokens, 0 env hits
7. [https://kodland.org/it/about](https://kodland.org/it/about) — `it`, 368 tokens, 0 env hits
8. [https://kodland.org/tr/about](https://kodland.org/tr/about) — `tr`, 395 tokens, 0 env hits
9. [https://kodland.org/pl/about](https://kodland.org/pl/about) — `pl`, 360 tokens, 0 env hits
10. [https://kodland.org/ru/about](https://kodland.org/ru/about) — `ru`, 17 tokens, 0 env hits
11. [https://kodland.org/courses/design](https://kodland.org/courses/design) — `en`, 2,511 tokens, 3 env hits — keywords: `environments`×2, `environment`×1
12. [https://kodland.org/courses/draw](https://kodland.org/courses/draw) — `en`, 1,525 tokens, 1 env hits — keywords: `environment`×1
13. [https://kodland.org/courses](https://kodland.org/courses) — `en`, 713 tokens, 0 env hits
14. [https://kodland.org/courses/math](https://kodland.org/courses/math) — `en`, 2,450 tokens, 1 env hits — keywords: `environment`×1
15. [https://kodland.org/courses/coding](https://kodland.org/courses/coding) — `en`, 2,631 tokens, 5 env hits — keywords: `environment`×5

## Env-word breakdown (matched, in original language)

- `environment` × 11
- `environments` × 2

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
