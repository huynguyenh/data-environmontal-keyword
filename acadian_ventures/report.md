# Word Count Report: https://www.acadianventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,370
- **env_word_count:** 3
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://acadianventures.com/](https://acadianventures.com/)

## Sources cited (pages crawled)

1. [https://acadianventures.com/](https://acadianventures.com/) — `en`, 318 tokens, 0 env hits
2. [https://acadianventures.com/team](https://acadianventures.com/team) — `en`, 1,414 tokens, 1 env hits — keywords: `energy`×1
3. [https://acadianventures.com/future-of-work/2025](https://acadianventures.com/future-of-work/2025) — `en`, 2,632 tokens, 0 env hits
4. [https://acadianventures.com/companies](https://acadianventures.com/companies) — `en`, 1,450 tokens, 2 env hits — keywords: `energy`×1, `sustainable`×1
5. [https://acadianventures.com/summit/2026](https://acadianventures.com/summit/2026) — `en`, 1,255 tokens, 0 env hits
6. [https://acadianventures.com/manifesto](https://acadianventures.com/manifesto) — `en`, 545 tokens, 0 env hits
7. [https://acadianventures.com/ideas](https://acadianventures.com/ideas) — `en`, 200 tokens, 0 env hits
8. [https://acadianventures.com/future-of-work/2024](https://acadianventures.com/future-of-work/2024) — `en`, 1,301 tokens, 0 env hits
9. [https://acadianventures.com/future-of-work/2023](https://acadianventures.com/future-of-work/2023) — `en`, 1,652 tokens, 0 env hits
10. [https://acadianventures.com/summit/2025](https://acadianventures.com/summit/2025) — `en`, 2,218 tokens, 0 env hits
11. [https://acadianventures.com/ideas/2025-future-of-work-100](https://acadianventures.com/ideas/2025-future-of-work-100) — `en`, 77 tokens, 0 env hits
12. [https://acadianventures.com/ideas/acadian-ventures-honored-as-one-of-america-s-top-venture-capital-firms](https://acadianventures.com/ideas/acadian-ventures-honored-as-one-of-america-s-top-venture-capital-firms) — `en`, 77 tokens, 0 env hits
13. [https://acadianventures.com/ideas/acadian-ventures-summit-2026-may-19-20-2026-6e651](https://acadianventures.com/ideas/acadian-ventures-summit-2026-may-19-20-2026-6e651) — `en`, 77 tokens, 0 env hits
14. [https://acadianventures.com/ideas/compa-raises-35m-series-b](https://acadianventures.com/ideas/compa-raises-35m-series-b) — `en`, 77 tokens, 0 env hits
15. [https://acadianventures.com/ideas/kombo-raises-25m-series-a-157f5](https://acadianventures.com/ideas/kombo-raises-25m-series-a-157f5) — `en`, 77 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2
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
