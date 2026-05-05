# Word Count Report: https://www.prysmcapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,900
- **env_word_count:** 7
- **env_orientation_raw:** 0.37%

## Multi-language alternates declared by site

- `en` → [https://prysmcapital.com/](https://prysmcapital.com/)

## Sources cited (pages crawled)

1. [https://prysmcapital.com/](https://prysmcapital.com/) — `en`, 172 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://prysmcapital.com/company/rivian](https://prysmcapital.com/company/rivian) — `en`, 107 tokens, 2 env hits — keywords: `sustainable`×1, `environments`×1
3. [https://prysmcapital.com/company/island](https://prysmcapital.com/company/island) — `en`, 139 tokens, 0 env hits
4. [https://prysmcapital.com/approach](https://prysmcapital.com/approach) — `en`, 168 tokens, 1 env hits — keywords: `sustainable`×1
5. [https://prysmcapital.com/team](https://prysmcapital.com/team) — `en`, 86 tokens, 0 env hits
6. [https://prysmcapital.com/companies](https://prysmcapital.com/companies) — `en`, 346 tokens, 0 env hits
7. [https://prysmcapital.com/news](https://prysmcapital.com/news) — `en`, 115 tokens, 0 env hits
8. [https://prysmcapital.com/company/1356](https://prysmcapital.com/company/1356) — `en`, 58 tokens, 0 env hits
9. [https://prysmcapital.com/company/also](https://prysmcapital.com/company/also) — `en`, 66 tokens, 0 env hits
10. [https://prysmcapital.com/company/alembic](https://prysmcapital.com/company/alembic) — `en`, 69 tokens, 0 env hits
11. [https://prysmcapital.com/company/sokin](https://prysmcapital.com/company/sokin) — `en`, 89 tokens, 0 env hits
12. [https://prysmcapital.com/company/replit](https://prysmcapital.com/company/replit) — `en`, 122 tokens, 1 env hits — keywords: `natural`×1
13. [https://prysmcapital.com/company/electra](https://prysmcapital.com/company/electra) — `en`, 88 tokens, 1 env hits — keywords: `air`×1
14. [https://prysmcapital.com/company/field-ai](https://prysmcapital.com/company/field-ai) — `en`, 127 tokens, 1 env hits — keywords: `environments`×1
15. [https://prysmcapital.com/company/clear-street](https://prysmcapital.com/company/clear-street) — `en`, 148 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 3
- `environments` × 2
- `natural` × 1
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
