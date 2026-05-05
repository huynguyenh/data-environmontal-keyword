# Word Count Report: https://www.castomize.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,253
- **env_word_count:** 69
- **env_orientation_raw:** 0.67%

## Multi-language alternates declared by site

- `en` → [https://castomize.co/](https://castomize.co/)

## Sources cited (pages crawled)

1. [https://castomize.co/](https://castomize.co/) — `en`, 492 tokens, 1 env hits — keywords: `waterproof`×1
2. [https://castomize.co/mission](https://castomize.co/mission) — `en`, 335 tokens, 0 env hits
3. [https://castomize.co/products](https://castomize.co/products) — `en`, 1,596 tokens, 11 env hits — keywords: `waterproof`×10, `waterbath`×1
4. [https://castomize.co/company](https://castomize.co/company) — `en`, 551 tokens, 1 env hits — keywords: `sustainable`×1
5. [https://castomize.co/technology](https://castomize.co/technology) — `en`, 514 tokens, 2 env hits — keywords: `waterproof`×2
6. [https://castomize.co/article/apac-insider-singapore-business-awards-2025](https://castomize.co/article/apac-insider-singapore-business-awards-2025) — `en`, 453 tokens, 5 env hits — keywords: `sustainability`×3, `eco-friendly`×1, `waste`×1
7. [https://castomize.co/cast-splints/long-arm](https://castomize.co/cast-splints/long-arm) — `en`, 699 tokens, 5 env hits — keywords: `waterproof`×4, `natural`×1
8. [https://castomize.co/cast-splints/short-arm](https://castomize.co/cast-splints/short-arm) — `en`, 682 tokens, 6 env hits — keywords: `waterproof`×5, `natural`×1
9. [https://castomize.co/news](https://castomize.co/news) — `en`, 349 tokens, 1 env hits — keywords: `sustainable`×1
10. [https://castomize.co/article/sustainable-innovation-in-healthcare](https://castomize.co/article/sustainable-innovation-in-healthcare) — `en`, 427 tokens, 15 env hits — keywords: `sustainable`×5, `environmental`×4, `waste`×3, `sustainability`×1, `energy`×1, `conserving`×1
11. [https://castomize.co/achievements](https://castomize.co/achievements) — `en`, 1,887 tokens, 14 env hits — keywords: `sustainability`×8, `sustainable`×2, `climate`×1, `environmental`×1, `carbon`×1, `natural`×1
12. [https://castomize.co/cast-splints/ankle](https://castomize.co/cast-splints/ankle) — `en`, 698 tokens, 5 env hits — keywords: `waterproof`×4, `natural`×1
13. [https://castomize.co/article/the-story-of-castomize](https://castomize.co/article/the-story-of-castomize) — `en`, 907 tokens, 3 env hits — keywords: `sustainable`×1, `sustainability`×1, `waste`×1
14. [https://castomize.co/distributors](https://castomize.co/distributors) — `en`, 352 tokens, 0 env hits
15. [https://castomize.co/facilities](https://castomize.co/facilities) — `en`, 311 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waterproof` × 26
- `sustainability` × 13
- `sustainable` × 10
- `waste` × 5
- `environmental` × 5
- `natural` × 4
- `waterbath` × 1
- `eco-friendly` × 1
- `energy` × 1
- `conserving` × 1
- `climate` × 1
- `carbon` × 1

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
