# Word Count Report: https://www.4sv.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, da, cs, pl, hr, pt, sv, it, fr, nl, de, es (primary: `en`)
- **translated:** 0
- **total_word_count:** 27,770
- **env_word_count:** 4
- **env_orientation_raw:** 0.01%

## Multi-language alternates declared by site

- `en` → [https://4sv.io/](https://4sv.io/)
- `da` → [https://4sv.io/da/](https://4sv.io/da/)
- `cs` → [https://4sv.io/cs/](https://4sv.io/cs/)
- `pl` → [https://4sv.io/pl/](https://4sv.io/pl/)
- `hr` → [https://4sv.io/hr/](https://4sv.io/hr/)
- `pt` → [https://4sv.io/pt/](https://4sv.io/pt/)
- `sv` → [https://4sv.io/sv/](https://4sv.io/sv/)
- `it` → [https://4sv.io/it/](https://4sv.io/it/)
- `fr` → [https://4sv.io/fr/](https://4sv.io/fr/)
- `nl` → [https://4sv.io/nl/](https://4sv.io/nl/)
- `de` → [https://4sv.io/de/](https://4sv.io/de/)
- `es` → [https://4sv.io/es/](https://4sv.io/es/)

## Sources cited (pages crawled)

1. [https://4sv.io/](https://4sv.io/) — `en`, 2,018 tokens, 2 env hits — keywords: `environment`×1, `environments`×1
2. [https://4sv.io/about-us](https://4sv.io/about-us) — `en`, 270 tokens, 0 env hits
3. [https://4sv.io/overview](https://4sv.io/overview) — `en`, 543 tokens, 1 env hits — keywords: `environment`×1
4. [https://4sv.io/pt](https://4sv.io/pt) — `pt`, 2,610 tokens, 0 env hits
5. [https://4sv.io/sv](https://4sv.io/sv) — `sv`, 2,281 tokens, 0 env hits
6. [https://4sv.io/hr](https://4sv.io/hr) — `hr`, 2,348 tokens, 0 env hits
7. [https://4sv.io/de](https://4sv.io/de) — `de`, 2,197 tokens, 0 env hits
8. [https://4sv.io/pl](https://4sv.io/pl) — `pl`, 2,409 tokens, 0 env hits
9. [https://4sv.io/abuse-policy](https://4sv.io/abuse-policy) — `en`, 602 tokens, 1 env hits — keywords: `environment`×1
10. [https://4sv.io/nl](https://4sv.io/nl) — `nl`, 2,102 tokens, 0 env hits
11. [https://4sv.io/es](https://4sv.io/es) — `es`, 2,631 tokens, 0 env hits
12. [https://4sv.io/testimonials](https://4sv.io/testimonials) — `en`, 227 tokens, 0 env hits
13. [https://4sv.io/cs](https://4sv.io/cs) — `cs`, 2,888 tokens, 0 env hits
14. [https://4sv.io/it](https://4sv.io/it) — `it`, 2,410 tokens, 0 env hits
15. [https://4sv.io/da](https://4sv.io/da) — `da`, 2,234 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 3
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
