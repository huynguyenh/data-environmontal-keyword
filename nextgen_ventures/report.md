# Word Count Report: https://www.nextgenventures.nl

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,627
- **env_word_count:** 3
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://nextgenventures.nl/](https://nextgenventures.nl/)

## Sources cited (pages crawled)

1. [https://nextgenventures.nl/](https://nextgenventures.nl/) — `en`, 880 tokens, 0 env hits
2. [https://nextgenventures.nl/index.php/about-and-team](https://nextgenventures.nl/index.php/about-and-team) — `en`, 467 tokens, 0 env hits
3. [https://nextgenventures.nl/index.php/esg](https://nextgenventures.nl/index.php/esg) — `en`, 360 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://nextgenventures.nl/about-and-team](https://nextgenventures.nl/about-and-team) — `en`, 467 tokens, 0 env hits
5. [https://nextgenventures.nl/attendi-quietly-impacting-healthcare-one-word-at-a-time](https://nextgenventures.nl/attendi-quietly-impacting-healthcare-one-word-at-a-time) — `en`, 2,328 tokens, 0 env hits
6. [https://nextgenventures.nl/esg](https://nextgenventures.nl/esg) — `en`, 360 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://nextgenventures.nl/nxg-in-the-fd-investment-of-e22m-for-a-utrecht-based-company-in-the-modernization-of-heart-surgeries](https://nextgenventures.nl/nxg-in-the-fd-investment-of-e22m-for-a-utrecht-based-company-in-the-modernization-of-heart-surgeries) — `en`, 567 tokens, 0 env hits
8. [https://nextgenventures.nl/nxg3](https://nextgenventures.nl/nxg3) — `en`, 655 tokens, 0 env hits
9. [https://nextgenventures.nl/stories-insights](https://nextgenventures.nl/stories-insights) — `en`, 489 tokens, 0 env hits
10. [https://nextgenventures.nl/index.php/get-in-contact](https://nextgenventures.nl/index.php/get-in-contact) — `en`, 880 tokens, 0 env hits
11. [https://nextgenventures.nl/collaborate](https://nextgenventures.nl/collaborate) — `en`, 456 tokens, 0 env hits
12. [https://nextgenventures.nl/portfolio-imagine-better-health-together](https://nextgenventures.nl/portfolio-imagine-better-health-together) — `en`, 336 tokens, 0 env hits
13. [https://nextgenventures.nl/2025-year-end](https://nextgenventures.nl/2025-year-end) — `en`, 436 tokens, 0 env hits
14. [https://nextgenventures.nl/mid-year-check-in-our-investments-and-other-noteworthy-news](https://nextgenventures.nl/mid-year-check-in-our-investments-and-other-noteworthy-news) — `en`, 446 tokens, 0 env hits
15. [https://nextgenventures.nl/in-the-fd-plasmacure-venture-medical](https://nextgenventures.nl/in-the-fd-plasmacure-venture-medical) — `en`, 500 tokens, 1 env hits — keywords: `air`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 2
- `air` × 1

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
