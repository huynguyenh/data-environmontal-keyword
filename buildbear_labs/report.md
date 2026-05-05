# Word Count Report: https://www.buildbear.io

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,509
- **env_word_count:** 18
- **env_orientation_raw:** 0.33%

## Multi-language alternates declared by site

- `en` → [https://www.buildbear.io](https://www.buildbear.io)

## Sources cited (pages crawled)

1. [https://buildbear.io/](https://buildbear.io/) — `en`, 815 tokens, 3 env hits — keywords: `environment`×3
2. [https://buildbear.io/about](https://buildbear.io/about) — `en`, 226 tokens, 2 env hits — keywords: `environments`×2
3. [https://buildbear.io/plugins](https://buildbear.io/plugins) — `en`, 207 tokens, 0 env hits
4. [https://buildbear.io/sandbox](https://buildbear.io/sandbox) — `en`, 363 tokens, 3 env hits — keywords: `environment`×2, `environments`×1
5. [https://buildbear.io/phoenix-engine](https://buildbear.io/phoenix-engine) — `en`, 295 tokens, 2 env hits — keywords: `environment`×2
6. [https://buildbear.io/pricing](https://buildbear.io/pricing) — `en`, 332 tokens, 0 env hits
7. [https://buildbear.io/docs](https://buildbear.io/docs) — `en`, 94 tokens, 1 env hits — keywords: `environment`×1
8. [https://buildbear.io/blog](https://buildbear.io/blog) — `en`, 842 tokens, 1 env hits — keywords: `environment`×1
9. [https://buildbear.io/cicd](https://buildbear.io/cicd) — `en`, 255 tokens, 3 env hits — keywords: `environment`×3
10. [https://buildbear.io/cdn-cgi/l/email-protection](https://buildbear.io/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
11. [https://buildbear.io/docs/plugins/pimlico-alto-5efcae784d7b](https://buildbear.io/docs/plugins/pimlico-alto-5efcae784d7b) — `en`, 712 tokens, 2 env hits — keywords: `environments`×1, `environment`×1
12. [https://buildbear.io/docs/tutorials](https://buildbear.io/docs/tutorials) — `en`, 450 tokens, 0 env hits
13. [https://buildbear.io/docs/plugins/gelato-82a16aecd8b0](https://buildbear.io/docs/plugins/gelato-82a16aecd8b0) — `en`, 250 tokens, 0 env hits
14. [https://buildbear.io/docs/plugins/sentio-4d71b2077b54](https://buildbear.io/docs/plugins/sentio-4d71b2077b54) — `en`, 393 tokens, 1 env hits — keywords: `emissions`×1
15. [https://buildbear.io/docs/plugins/solidityscan-d2288ad9c50f](https://buildbear.io/docs/plugins/solidityscan-d2288ad9c50f) — `en`, 275 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 13
- `environments` × 4
- `emissions` × 1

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
