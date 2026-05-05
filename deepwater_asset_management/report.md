# Word Count Report: https://www.deepwatermgmt.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,123
- **env_word_count:** 18
- **env_orientation_raw:** 0.22%

## Multi-language alternates declared by site

- `en` → [https://deepwatermgmt.com/](https://deepwatermgmt.com/)

## Sources cited (pages crawled)

1. [https://deepwatermgmt.com/](https://deepwatermgmt.com/) — `en`, 620 tokens, 0 env hits
2. [https://deepwatermgmt.com/research-disclaimer](https://deepwatermgmt.com/research-disclaimer) — `en`, 1,085 tokens, 0 env hits
3. [https://deepwatermgmt.com/portfolio](https://deepwatermgmt.com/portfolio) — `en`, 368 tokens, 0 env hits
4. [https://deepwatermgmt.com/insights](https://deepwatermgmt.com/insights) — `en`, 944 tokens, 2 env hits — keywords: `energy`×2
5. [https://deepwatermgmt.com/team](https://deepwatermgmt.com/team) — `en`, 869 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://deepwatermgmt.com/utility-pages/licenses](https://deepwatermgmt.com/utility-pages/licenses) — `en`, 339 tokens, 1 env hits — keywords: `carbon`×1
7. [https://deepwatermgmt.com/utility-pages/changelog](https://deepwatermgmt.com/utility-pages/changelog) — `en`, 280 tokens, 0 env hits
8. [https://deepwatermgmt.com/utility-pages/style-guide](https://deepwatermgmt.com/utility-pages/style-guide) — `en`, 581 tokens, 0 env hits
9. [https://deepwatermgmt.com/projects/central-park-urban-retreat](https://deepwatermgmt.com/projects/central-park-urban-retreat) — `en`, 321 tokens, 4 env hits — keywords: `natural`×2, `sustainable`×1, `eco-friendly`×1
10. [https://deepwatermgmt.com/projects/horizon-view-mixed-complex](https://deepwatermgmt.com/projects/horizon-view-mixed-complex) — `en`, 336 tokens, 1 env hits — keywords: `sustainable`×1
11. [https://deepwatermgmt.com/projects/knowledge-commons-library](https://deepwatermgmt.com/projects/knowledge-commons-library) — `en`, 319 tokens, 3 env hits — keywords: `environment`×1, `eco-friendly`×1, `sustainable`×1
12. [https://deepwatermgmt.com/projects/pinnacle-corporate-hub](https://deepwatermgmt.com/projects/pinnacle-corporate-hub) — `en`, 315 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://deepwatermgmt.com/projects/vista-grand-conference-hall](https://deepwatermgmt.com/projects/vista-grand-conference-hall) — `en`, 312 tokens, 5 env hits — keywords: `eco-friendly`×2, `sustainability`×1, `energy-efficient`×1, `sustainable`×1
14. [https://deepwatermgmt.com/archive/projects](https://deepwatermgmt.com/archive/projects) — `?`, 0 tokens, 0 env hits
15. [https://deepwatermgmt.com/insights/deepwater-ai-summit-2025](https://deepwatermgmt.com/insights/deepwater-ai-summit-2025) — `en`, 1,434 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 6
- `eco-friendly` × 4
- `energy` × 2
- `natural` × 2
- `carbon` × 1
- `environment` × 1
- `sustainability` × 1
- `energy-efficient` × 1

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
