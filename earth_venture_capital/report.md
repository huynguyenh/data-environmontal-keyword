# Word Count Report: https://www.earth.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,197
- **env_word_count:** 213
- **env_orientation_raw:** 2.96%

## Multi-language alternates declared by site

- `en` → [https://earth.vc/](https://earth.vc/)

## Sources cited (pages crawled)

1. [https://earth.vc/](https://earth.vc/) — `en`, 208 tokens, 2 env hits — keywords: `climate`×1, `energy`×1
2. [https://earth.vc/team](https://earth.vc/team) — `en`, 156 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://earth.vc/earth-vc](https://earth.vc/earth-vc) — `en`, 167 tokens, 4 env hits — keywords: `energy`×4
4. [https://earth.vc/earth-foundation](https://earth.vc/earth-foundation) — `en`, 208 tokens, 4 env hits — keywords: `climate`×4
5. [https://earth.vc/nuclear-ai-sea-2026](https://earth.vc/nuclear-ai-sea-2026) — `en`, 1,332 tokens, 25 env hits — keywords: `energy`×21, `sustainability`×3, `solar`×1
6. [https://earth.vc/media](https://earth.vc/media) — `en`, 247 tokens, 8 env hits — keywords: `climate`×8
7. [https://earth.vc/climate-job](https://earth.vc/climate-job) — `en`, 1,030 tokens, 13 env hits — keywords: `solar`×7, `climate`×5, `energy`×1
8. [https://earth.vc/climate-job/consultant---commissioning-engineer](https://earth.vc/climate-job/consultant---commissioning-engineer) — `en`, 664 tokens, 7 env hits — keywords: `energy`×4, `sustainable`×2, `emissions`×1
9. [https://earth.vc/portfolio](https://earth.vc/portfolio) — `en`, 541 tokens, 58 env hits — keywords: `energy`×50, `sustainable`×3, `solar`×2, `air`×1, `waste`×1, `waste-to-worth`×1
10. [https://earth.vc/insights](https://earth.vc/insights) — `en`, 1,014 tokens, 35 env hits — keywords: `climate`×18, `waste`×4, `sustainable`×3, `emissions`×2, `waterways`×2, `energy`×2, `pollutes`×1, `carbon`×1, `pollution`×1, `sustainability`×1
11. [https://earth.vc/event-list](https://earth.vc/event-list) — `en`, 861 tokens, 31 env hits — keywords: `climate`×13, `energy`×12, `solar`×3, `sustainable`×3
12. [https://earth.vc/event-details/avpn-x-viin-monthly-gathering-impact-investing](https://earth.vc/event-details/avpn-x-viin-monthly-gathering-impact-investing) — `en`, 122 tokens, 0 env hits
13. [https://earth.vc/event-details/fireside-chat-with-tien-nguyen-scaling-sustainable-tech-with-venture-capital](https://earth.vc/event-details/fireside-chat-with-tien-nguyen-scaling-sustainable-tech-with-venture-capital) — `en`, 236 tokens, 10 env hits — keywords: `climate`×5, `sustainable`×4, `sustainability`×1
14. [https://earth.vc/pitch-to-us](https://earth.vc/pitch-to-us) — `en`, 19 tokens, 0 env hits
15. [https://earth.vc/product-page/book-our-fragile-moment-vietnamese](https://earth.vc/product-page/book-our-fragile-moment-vietnamese) — `en`, 392 tokens, 15 env hits — keywords: `climate`×13, `natural`×1, `environmental`×1

## Env-word breakdown (matched, in original language)

- `energy` × 95
- `climate` × 67
- `sustainable` × 16
- `solar` × 13
- `sustainability` × 5
- `waste` × 5
- `emissions` × 3
- `waterways` × 2
- `air` × 1
- `waste-to-worth` × 1
- `pollutes` × 1
- `carbon` × 1
- `pollution` × 1
- `natural` × 1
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
