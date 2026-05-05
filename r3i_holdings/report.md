# Word Count Report: https://r3i.vc

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,611
- **env_word_count:** 85
- **env_orientation_raw:** 1.12%

## Multi-language alternates declared by site

- `en` → [https://r3i.vc/](https://r3i.vc/)

## Sources cited (pages crawled)

1. [https://r3i.vc/](https://r3i.vc/) — `en`, 446 tokens, 9 env hits — keywords: `sustainable`×3, `water`×2, `preservation`×2, `sustainability`×1, `climate`×1
2. [https://r3i.vc/about-us](https://r3i.vc/about-us) — `?`, 0 tokens, 0 env hits
3. [https://r3i.vc/home](https://r3i.vc/home) — `en`, 446 tokens, 9 env hits — keywords: `sustainable`×3, `water`×2, `preservation`×2, `sustainability`×1, `climate`×1
4. [https://r3i.vc/planet43](https://r3i.vc/planet43) — `en`, 486 tokens, 4 env hits — keywords: `water`×3, `sustainable`×1
5. [https://r3i.vc/futurefit](https://r3i.vc/futurefit) — `en`, 326 tokens, 0 env hits
6. [https://r3i.vc/philanthrophy](https://r3i.vc/philanthrophy) — `en`, 748 tokens, 19 env hits — keywords: `climate`×7, `sustainable`×3, `water`×2, `sustainability`×2, `carbon`×1, `energy`×1, `environmental`×1, `conservation`×1, `recycled`×1
7. [https://r3i.vc/ventures](https://r3i.vc/ventures) — `en`, 518 tokens, 5 env hits — keywords: `sustainable`×4, `sustainability`×1
8. [https://r3i.vc/partnerships](https://r3i.vc/partnerships) — `en`, 379 tokens, 2 env hits — keywords: `natural`×1, `sustainable`×1
9. [https://r3i.vc/virtual-internship](https://r3i.vc/virtual-internship) — `en`, 465 tokens, 3 env hits — keywords: `sustainability`×2, `environments`×1
10. [https://r3i.vc/community](https://r3i.vc/community) — `en`, 846 tokens, 4 env hits — keywords: `sustainable`×2, `climate`×1, `energy`×1
11. [https://r3i.vc/search](https://r3i.vc/search) — `en`, 166 tokens, 0 env hits
12. [https://r3i.vc/capital](https://r3i.vc/capital) — `en`, 1,134 tokens, 16 env hits — keywords: `climate`×3, `sustainable`×3, `water`×2, `carbon`×2, `energy`×2, `watertech`×1, `environmental`×1, `conservation`×1, `sustainability`×1
13. [https://r3i.vc/blog/the-hidden-code-why-mental-health-is-venture-capital-s-greatest-blindspot](https://r3i.vc/blog/the-hidden-code-why-mental-health-is-venture-capital-s-greatest-blindspot) — `en`, 607 tokens, 4 env hits — keywords: `sustainability`×2, `sustainable`×2
14. [https://r3i.vc/_blog](https://r3i.vc/_blog) — `en`, 446 tokens, 9 env hits — keywords: `sustainable`×3, `water`×2, `preservation`×2, `sustainability`×1, `climate`×1
15. [https://r3i.vc/blog/the-research-revolution](https://r3i.vc/blog/the-research-revolution) — `en`, 598 tokens, 1 env hits — keywords: `preserves`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 25
- `climate` × 14
- `water` × 13
- `sustainability` × 11
- `preservation` × 6
- `energy` × 4
- `carbon` × 3
- `environmental` × 2
- `conservation` × 2
- `recycled` × 1
- `natural` × 1
- `environments` × 1
- `watertech` × 1
- `preserves` × 1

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
