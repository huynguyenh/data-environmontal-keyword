# Word Count Report: https://www.outboundcap.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,632
- **env_word_count:** 13
- **env_orientation_raw:** 0.17%

## Multi-language alternates declared by site

- `en` → [https://outboundcap.com/](https://outboundcap.com/)

## Sources cited (pages crawled)

1. [https://outboundcap.com/](https://outboundcap.com/) — `en`, 426 tokens, 0 env hits
2. [https://outboundcap.com/the-early-stage-growth-misconception](https://outboundcap.com/the-early-stage-growth-misconception) — `en`, 1,308 tokens, 7 env hits — keywords: `sustainable`×3, `sustainability`×1, `environment`×1, `toxic`×1, `wasted`×1
3. [https://outboundcap.com/team](https://outboundcap.com/team) — `en`, 390 tokens, 1 env hits — keywords: `energy`×1
4. [https://outboundcap.com/outbound-insights](https://outboundcap.com/outbound-insights) — `en`, 122 tokens, 0 env hits
5. [https://outboundcap.com/outbound-connect](https://outboundcap.com/outbound-connect) — `en`, 107 tokens, 0 env hits
6. [https://outboundcap.com/founders-do-you-have-what-it-takes](https://outboundcap.com/founders-do-you-have-what-it-takes) — `en`, 1,400 tokens, 2 env hits — keywords: `sustainable`×1, `environment`×1
7. [https://outboundcap.com/our-investment-in-dataships](https://outboundcap.com/our-investment-in-dataships) — `en`, 1,429 tokens, 1 env hits — keywords: `natural`×1
8. [https://outboundcap.com/blog](https://outboundcap.com/blog) — `en`, 213 tokens, 0 env hits
9. [https://outboundcap.com/home](https://outboundcap.com/home) — `en`, 426 tokens, 0 env hits
10. [https://outboundcap.com/portfolio](https://outboundcap.com/portfolio) — `en`, 265 tokens, 2 env hits — keywords: `energy`×1, `recycling`×1
11. [https://outboundcap.com/outbound-capital-manifesto](https://outboundcap.com/outbound-capital-manifesto) — `en`, 933 tokens, 0 env hits
12. [https://outboundcap.com/home-old](https://outboundcap.com/home-old) — `en`, 378 tokens, 0 env hits
13. [https://outboundcap.com/under-construction](https://outboundcap.com/under-construction) — `en`, 14 tokens, 0 env hits
14. [https://outboundcap.com/category/product-market-fit](https://outboundcap.com/category/product-market-fit) — `en`, 146 tokens, 0 env hits
15. [https://outboundcap.com/category/b2b-software](https://outboundcap.com/category/b2b-software) — `en`, 75 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 4
- `environment` × 2
- `energy` × 2
- `sustainability` × 1
- `toxic` × 1
- `wasted` × 1
- `natural` × 1
- `recycling` × 1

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
