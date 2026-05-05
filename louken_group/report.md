# Word Count Report: https://www.loukengroup.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,162
- **env_word_count:** 12
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `en` → [https://loukengroup.com/](https://loukengroup.com/)

## Sources cited (pages crawled)

1. [https://loukengroup.com/](https://loukengroup.com/) — `en`, 165 tokens, 0 env hits
2. [https://loukengroup.com/about](https://loukengroup.com/about) — `en`, 375 tokens, 0 env hits
3. [https://loukengroup.com/building-with-soul-haoming-lee-on-the-man-on-a-mission-podcast](https://loukengroup.com/building-with-soul-haoming-lee-on-the-man-on-a-mission-podcast) — `en`, 300 tokens, 3 env hits — keywords: `sustainability`×3
4. [https://loukengroup.com/about_semplice](https://loukengroup.com/about_semplice) — `en`, 375 tokens, 0 env hits
5. [https://loukengroup.com/branding](https://loukengroup.com/branding) — `en`, 928 tokens, 0 env hits
6. [https://loukengroup.com/venture](https://loukengroup.com/venture) — `en`, 798 tokens, 3 env hits — keywords: `sustainable`×2, `sustainability`×1
7. [https://loukengroup.com/enterprise-transformation](https://loukengroup.com/enterprise-transformation) — `en`, 706 tokens, 0 env hits
8. [https://loukengroup.com/brand-to-market](https://loukengroup.com/brand-to-market) — `en`, 749 tokens, 1 env hits — keywords: `sustainable`×1
9. [https://loukengroup.com/happenings](https://loukengroup.com/happenings) — `en`, 384 tokens, 0 env hits
10. [https://loukengroup.com/internationalisation](https://loukengroup.com/internationalisation) — `en`, 304 tokens, 0 env hits
11. [https://loukengroup.com/louken-group-names-new-ceo-to-drive-branding-solutions](https://loukengroup.com/louken-group-names-new-ceo-to-drive-branding-solutions) — `en`, 344 tokens, 0 env hits
12. [https://loukengroup.com/trust-in-a-time-of-doubt-insights-from-financial-services-marketing-2025](https://loukengroup.com/trust-in-a-time-of-doubt-insights-from-financial-services-marketing-2025) — `en`, 355 tokens, 1 env hits — keywords: `eroded`×1
13. [https://loukengroup.com/the-business-show-asia-2024](https://loukengroup.com/the-business-show-asia-2024) — `en`, 339 tokens, 1 env hits — keywords: `sustainability`×1
14. [https://loukengroup.com/brandwatch-marketing-bootcamp-2024](https://loukengroup.com/brandwatch-marketing-bootcamp-2024) — `en`, 352 tokens, 0 env hits
15. [https://loukengroup.com/how-loukens-ceo-helps-apac-brands-transform-digitally-and-go-global](https://loukengroup.com/how-loukens-ceo-helps-apac-brands-transform-digitally-and-go-global) — `en`, 1,688 tokens, 3 env hits — keywords: `sustainable`×2, `environment`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 5
- `sustainable` × 5
- `eroded` × 1
- `environment` × 1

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
