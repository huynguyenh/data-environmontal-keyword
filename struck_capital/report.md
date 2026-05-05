# Word Count Report: https://www.struckcapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,158
- **env_word_count:** 12
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://struckcapital.com/](https://struckcapital.com/)

## Sources cited (pages crawled)

1. [https://struckcapital.com/](https://struckcapital.com/) — `en`, 636 tokens, 0 env hits
2. [https://struckcapital.com/about](https://struckcapital.com/about) — `en`, 516 tokens, 0 env hits
3. [https://struckcapital.com/humis-vp-of-people-talks-about-the-importance-of-hr-planning-to-mitigate-talent-changes](https://struckcapital.com/humis-vp-of-people-talks-about-the-importance-of-hr-planning-to-mitigate-talent-changes) — `en`, 115 tokens, 0 env hits
4. [https://struckcapital.com/the-evolution-and-implications-of-tokenized-decentralized-physical-infrastructure-networks-depins-exploring-sustainable-network-models](https://struckcapital.com/the-evolution-and-implications-of-tokenized-decentralized-physical-infrastructure-networks-depins-exploring-sustainable-network-models) — `en`, 3,370 tokens, 7 env hits — keywords: `environment`×3, `sustainable`×2, `energy`×1, `emission`×1
5. [https://struckcapital.com/portfolio](https://struckcapital.com/portfolio) — `en`, 1,462 tokens, 4 env hits — keywords: `solar`×2, `energy`×2
6. [https://struckcapital.com/team](https://struckcapital.com/team) — `en`, 2,285 tokens, 1 env hits — keywords: `environmental`×1
7. [https://struckcapital.com/news](https://struckcapital.com/news) — `en`, 301 tokens, 0 env hits
8. [https://struckcapital.com/disclosures](https://struckcapital.com/disclosures) — `en`, 232 tokens, 0 env hits
9. [https://struckcapital.com/studio](https://struckcapital.com/studio) — `en`, 290 tokens, 0 env hits
10. [https://struckcapital.com/capital](https://struckcapital.com/capital) — `en`, 377 tokens, 0 env hits
11. [https://struckcapital.com/adam-b-struck-featured-on-demo-day-podcast](https://struckcapital.com/adam-b-struck-featured-on-demo-day-podcast) — `en`, 112 tokens, 0 env hits
12. [https://struckcapital.com/adam-b-struck-featured-on-sand-hill-road-podcast](https://struckcapital.com/adam-b-struck-featured-on-sand-hill-road-podcast) — `en`, 110 tokens, 0 env hits
13. [https://struckcapital.com/sendoso-launches-freemium-egifting-platform](https://struckcapital.com/sendoso-launches-freemium-egifting-platform) — `en`, 105 tokens, 0 env hits
14. [https://struckcapital.com/mate-fertility-entering-d-c-area-market-to-make-reproductive-care-more-accessible](https://struckcapital.com/mate-fertility-entering-d-c-area-market-to-make-reproductive-care-more-accessible) — `en`, 132 tokens, 0 env hits
15. [https://struckcapital.com/payitoff-is-launching-a-myriad-of-fintech-products-in-2023](https://struckcapital.com/payitoff-is-launching-a-myriad-of-fintech-products-in-2023) — `en`, 115 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `energy` × 3
- `sustainable` × 2
- `solar` × 2
- `emission` × 1
- `environmental` × 1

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
