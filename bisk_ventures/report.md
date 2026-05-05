# Word Count Report: https://www.biskventures.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,349
- **env_word_count:** 4
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://biskventures.com/](https://biskventures.com/)

## Sources cited (pages crawled)

1. [https://biskventures.com/](https://biskventures.com/) — `en`, 146 tokens, 0 env hits
2. [https://biskventures.com/about](https://biskventures.com/about) — `en`, 671 tokens, 0 env hits
3. [https://biskventures.com/events](https://biskventures.com/events) — `?`, 0 tokens, 0 env hits
4. [https://biskventures.com/news](https://biskventures.com/news) — `en`, 23 tokens, 0 env hits
5. [https://biskventures.com/media-kit](https://biskventures.com/media-kit) — `en`, 524 tokens, 0 env hits
6. [https://biskventures.com/portfolio](https://biskventures.com/portfolio) — `en`, 3,849 tokens, 2 env hits — keywords: `environment`×1, `wasting`×1
7. [https://biskventures.com/sitemap.html](https://biskventures.com/sitemap.html) — `en`, 128 tokens, 0 env hits
8. [https://biskventures.com/promoting-an-education-mindset-at-your-organization](https://biskventures.com/promoting-an-education-mindset-at-your-organization) — `en`, 880 tokens, 1 env hits — keywords: `environment`×1
9. [https://biskventures.com/5-ways-to-grow-client-enrollments-and-leads-in-an-organization-3](https://biskventures.com/5-ways-to-grow-client-enrollments-and-leads-in-an-organization-3) — `en`, 360 tokens, 0 env hits
10. [https://biskventures.com/5-ways-to-grow-client-enrollments-and-leads-in-an-organization-2](https://biskventures.com/5-ways-to-grow-client-enrollments-and-leads-in-an-organization-2) — `en`, 360 tokens, 0 env hits
11. [https://biskventures.com/5-ways-to-grow-client-enrollments-and-leads-in-an-organization](https://biskventures.com/5-ways-to-grow-client-enrollments-and-leads-in-an-organization) — `en`, 360 tokens, 0 env hits
12. [https://biskventures.com/5-ways-to-grow-client-enrollments](https://biskventures.com/5-ways-to-grow-client-enrollments) — `en`, 373 tokens, 0 env hits
13. [https://biskventures.com/insights](https://biskventures.com/insights) — `en`, 19 tokens, 0 env hits
14. [https://biskventures.com/press-releases](https://biskventures.com/press-releases) — `en`, 87 tokens, 0 env hits
15. [https://biskventures.com/press-releases/bisk-ventures-announces-partnership-with-apl-nexted](https://biskventures.com/press-releases/bisk-ventures-announces-partnership-with-apl-nexted) — `en`, 569 tokens, 1 env hits — keywords: `sustainability`×1

## Env-word breakdown (matched, in original language)

- `environment` × 2
- `wasting` × 1
- `sustainability` × 1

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
