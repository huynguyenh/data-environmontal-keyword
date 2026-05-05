# Word Count Report: https://www.bronzevalley.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,369
- **env_word_count:** 5
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://bronzevalley.com/](https://bronzevalley.com/)

## Sources cited (pages crawled)

1. [https://bronzevalley.com/](https://bronzevalley.com/) — `en`, 412 tokens, 0 env hits
2. [https://bronzevalley.com/about](https://bronzevalley.com/about) — `en`, 590 tokens, 0 env hits
3. [https://bronzevalley.com/impact](https://bronzevalley.com/impact) — `en`, 328 tokens, 2 env hits — keywords: `water`×1, `waste`×1
4. [https://bronzevalley.com/companies/oro-impact](https://bronzevalley.com/companies/oro-impact) — `en`, 377 tokens, 2 env hits — keywords: `water`×1, `waste`×1
5. [https://bronzevalley.com/post/2024-in-focus-bronze-valleys-impact-and-growth](https://bronzevalley.com/post/2024-in-focus-bronze-valleys-impact-and-growth) — `en`, 171 tokens, 0 env hits
6. [https://bronzevalley.com/post/another-year---new-opportunities-same-mission](https://bronzevalley.com/post/another-year---new-opportunities-same-mission) — `en`, 173 tokens, 0 env hits
7. [https://bronzevalley.com/post/bringing-together-community-the-economy-innovation-2024-impact-report](https://bronzevalley.com/post/bringing-together-community-the-economy-innovation-2024-impact-report) — `en`, 183 tokens, 0 env hits
8. [https://bronzevalley.com/post/celebrating-one-year-of-tech-row-a-year-of-growth-community-and-impact](https://bronzevalley.com/post/celebrating-one-year-of-tech-row-a-year-of-growth-community-and-impact) — `en`, 170 tokens, 0 env hits
9. [https://bronzevalley.com/post/bronze-valley-venturelab-delaware-gbeta---spring-2026-cohort](https://bronzevalley.com/post/bronze-valley-venturelab-delaware-gbeta---spring-2026-cohort) — `en`, 169 tokens, 0 env hits
10. [https://bronzevalley.com/companies/nicklpass](https://bronzevalley.com/companies/nicklpass) — `en`, 348 tokens, 0 env hits
11. [https://bronzevalley.com/venturelab](https://bronzevalley.com/venturelab) — `en`, 162 tokens, 0 env hits
12. [https://bronzevalley.com/companies/acclinate-inc](https://bronzevalley.com/companies/acclinate-inc) — `en`, 380 tokens, 0 env hits
13. [https://bronzevalley.com/meet-the-team](https://bronzevalley.com/meet-the-team) — `en`, 173 tokens, 0 env hits
14. [https://bronzevalley.com/companies/turnsignl-inc](https://bronzevalley.com/companies/turnsignl-inc) — `en`, 364 tokens, 0 env hits
15. [https://bronzevalley.com/companies/grovara-llc](https://bronzevalley.com/companies/grovara-llc) — `en`, 369 tokens, 1 env hits — keywords: `natural`×1

## Env-word breakdown (matched, in original language)

- `water` × 2
- `waste` × 2
- `natural` × 1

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
