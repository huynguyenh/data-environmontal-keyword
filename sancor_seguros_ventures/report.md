# Word Count Report: https://www.sancorsegurosventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, es, pt (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,020
- **env_word_count:** 4
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://sancorsegurosventures.com/en/](https://sancorsegurosventures.com/en/)
- `es` → [https://sancorsegurosventures.com/](https://sancorsegurosventures.com/)
- `pt` → [https://sancorsegurosventures.com/pt/](https://sancorsegurosventures.com/pt/)

## Sources cited (pages crawled)

1. [https://sancorsegurosventures.com/en](https://sancorsegurosventures.com/en) — `en`, 532 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://sancorsegurosventures.com/novedades/vivimos-nuestro-primer-summit](https://sancorsegurosventures.com/novedades/vivimos-nuestro-primer-summit) — `es`, 1,084 tokens, 0 env hits
3. [https://sancorsegurosventures.com/](https://sancorsegurosventures.com/) — `en`, 532 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://sancorsegurosventures.com/postulate-2](https://sancorsegurosventures.com/postulate-2) — `es`, 15 tokens, 0 env hits
5. [https://sancorsegurosventures.com/novedades/ya-no-morimos-de-infecciones-sino-de-habitos](https://sancorsegurosventures.com/novedades/ya-no-morimos-de-infecciones-sino-de-habitos) — `es`, 1,934 tokens, 1 env hits — keywords: `natural`×1
6. [https://sancorsegurosventures.com/en/home](https://sancorsegurosventures.com/en/home) — `en`, 522 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://sancorsegurosventures.com/novedades/motivia-premio-innovacion](https://sancorsegurosventures.com/novedades/motivia-premio-innovacion) — `es`, 418 tokens, 0 env hits
8. [https://sancorsegurosventures.com/novedades/%f0%9f%9b%a0%ef%b8%8ftools-data-ia](https://sancorsegurosventures.com/novedades/%f0%9f%9b%a0%ef%b8%8ftools-data-ia) — `es`, 535 tokens, 0 env hits
9. [https://sancorsegurosventures.com/novedades](https://sancorsegurosventures.com/novedades) — `es`, 644 tokens, 0 env hits
10. [https://sancorsegurosventures.com/pt](https://sancorsegurosventures.com/pt) — `pt`, 579 tokens, 0 env hits
11. [https://sancorsegurosventures.com/pt/inicio-pt](https://sancorsegurosventures.com/pt/inicio-pt) — `pt`, 569 tokens, 0 env hits
12. [https://sancorsegurosventures.com/inicio](https://sancorsegurosventures.com/inicio) — `es`, 579 tokens, 0 env hits
13. [https://sancorsegurosventures.com/postulate-2022](https://sancorsegurosventures.com/postulate-2022) — `es`, 15 tokens, 0 env hits
14. [https://sancorsegurosventures.com/convocatoria-2024](https://sancorsegurosventures.com/convocatoria-2024) — `es`, 15 tokens, 0 env hits
15. [https://sancorsegurosventures.com/inicio-2](https://sancorsegurosventures.com/inicio-2) — `es`, 47 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 3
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
