# Word Count Report: https://www.vascosystems.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 10
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,966
- **env_word_count:** 69
- **env_orientation_raw:** 2.33%

## Multi-language alternates declared by site

- `en` → [https://vascosystems.com/](https://vascosystems.com/)

## Sources cited (pages crawled)

1. [https://vascosystems.com/](https://vascosystems.com/) — `en`, 410 tokens, 8 env hits — keywords: `emissions`×7, `carbon`×1
2. [https://vascosystems.com/about-us](https://vascosystems.com/about-us) — `en`, 460 tokens, 5 env hits — keywords: `emissions`×2, `environments`×1, `environmental`×1, `sustainability`×1
3. [https://vascosystems.com/software/emissions](https://vascosystems.com/software/emissions) — `en`, 228 tokens, 10 env hits — keywords: `emissions`×8, `climate`×2
4. [https://vascosystems.com/com](https://vascosystems.com/com) — `?`, 0 tokens, 0 env hits
5. [https://vascosystems.com/software/operations](https://vascosystems.com/software/operations) — `en`, 240 tokens, 2 env hits — keywords: `emissions`×2
6. [https://vascosystems.com/qodef-tab--08887a2](https://vascosystems.com/qodef-tab--08887a2) — `?`, 0 tokens, 0 env hits
7. [https://vascosystems.com/blog](https://vascosystems.com/blog) — `en`, 176 tokens, 10 env hits — keywords: `climate`×5, `emissions`×4, `waters`×1
8. [https://vascosystems.com/software](https://vascosystems.com/software) — `en`, 279 tokens, 5 env hits — keywords: `emissions`×4, `carbon`×1
9. [https://vascosystems.com/software/finance](https://vascosystems.com/software/finance) — `en`, 263 tokens, 2 env hits — keywords: `emissions`×2
10. [https://vascosystems.com/software/commercial](https://vascosystems.com/software/commercial) — `en`, 188 tokens, 2 env hits — keywords: `emissions`×2
11. [https://vascosystems.com/qodef-tab--cf60eb7](https://vascosystems.com/qodef-tab--cf60eb7) — `?`, 0 tokens, 0 env hits
12. [https://vascosystems.com/qodef-tab--ecdb426](https://vascosystems.com/qodef-tab--ecdb426) — `?`, 0 tokens, 0 env hits
13. [https://vascosystems.com/software/claims](https://vascosystems.com/software/claims) — `en`, 246 tokens, 2 env hits — keywords: `emissions`×2
14. [https://vascosystems.com/climate-action](https://vascosystems.com/climate-action) — `en`, 476 tokens, 23 env hits — keywords: `emissions`×8, `climate`×5, `carbon`×3, `environmental`×3, `sustainable`×2, `energy`×1, `sustainability`×1
15. [https://vascosystems.com/qodef-tab--89ebe54](https://vascosystems.com/qodef-tab--89ebe54) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `emissions` × 41
- `climate` × 12
- `carbon` × 5
- `environmental` × 4
- `sustainability` × 2
- `sustainable` × 2
- `environments` × 1
- `waters` × 1
- `energy` × 1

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
