# Word Count Report: https://tnbaura.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,099
- **env_word_count:** 20
- **env_orientation_raw:** 0.33%

## Multi-language alternates declared by site

- `en` → [https://tnbaura.vc/](https://tnbaura.vc/)

## Sources cited (pages crawled)

1. [https://tnbaura.vc/](https://tnbaura.vc/) — `en`, 368 tokens, 0 env hits
2. [https://tnbaura.vc/impact](https://tnbaura.vc/impact) — `en`, 205 tokens, 0 env hits
3. [https://tnbaura.vc/impact/super-social-commerce-group-buying-platform-for-second-third-tier-cities-and-rural-indonesia](https://tnbaura.vc/impact/super-social-commerce-group-buying-platform-for-second-third-tier-cities-and-rural-indonesia) — `en`, 588 tokens, 1 env hits — keywords: `environmental`×1
4. [https://tnbaura.vc/impact/vuihoc](https://tnbaura.vc/impact/vuihoc) — `en`, 500 tokens, 2 env hits — keywords: `environmental`×1, `sustainability`×1
5. [https://tnbaura.vc/impact/techcoop](https://tnbaura.vc/impact/techcoop) — `en`, 549 tokens, 5 env hits — keywords: `environmental`×2, `climate`×1, `sustainability`×1, `sustainable`×1
6. [https://tnbaura.vc/impact/gimo](https://tnbaura.vc/impact/gimo) — `en`, 571 tokens, 0 env hits
7. [https://tnbaura.vc/impact/colearn](https://tnbaura.vc/impact/colearn) — `en`, 441 tokens, 0 env hits
8. [https://tnbaura.vc/impact/charge-contributing-to-innovation](https://tnbaura.vc/impact/charge-contributing-to-innovation) — `en`, 811 tokens, 7 env hits — keywords: `sustainable`×2, `environmental`×2, `climate`×1, `energy`×1, `emissions`×1
9. [https://tnbaura.vc/impact/super-enabling-better-access](https://tnbaura.vc/impact/super-enabling-better-access) — `en`, 942 tokens, 3 env hits — keywords: `natural`×1, `climate`×1, `sustainable`×1
10. [https://tnbaura.vc/insights](https://tnbaura.vc/insights) — `en`, 113 tokens, 0 env hits
11. [https://tnbaura.vc/ethos](https://tnbaura.vc/ethos) — `en`, 84 tokens, 0 env hits
12. [https://tnbaura.vc/team](https://tnbaura.vc/team) — `en`, 98 tokens, 1 env hits — keywords: `sustainability`×1
13. [https://tnbaura.vc/portfolio](https://tnbaura.vc/portfolio) — `en`, 802 tokens, 1 env hits — keywords: `waterproof`×1
14. [https://tnbaura.vc/portfolio/super-indonesia](https://tnbaura.vc/portfolio/super-indonesia) — `en`, 15 tokens, 0 env hits
15. [https://tnbaura.vc/portfolio/ora-singapore](https://tnbaura.vc/portfolio/ora-singapore) — `en`, 12 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 6
- `sustainable` × 4
- `sustainability` × 3
- `climate` × 3
- `energy` × 1
- `emissions` × 1
- `natural` × 1
- `waterproof` × 1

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
