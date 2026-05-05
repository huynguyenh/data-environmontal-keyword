# Word Count Report: https://www.tribex.co

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,862
- **env_word_count:** 15
- **env_orientation_raw:** 0.31%

## Multi-language alternates declared by site

- `en` → [https://tribex.co/](https://tribex.co/)

## Sources cited (pages crawled)

1. [https://tribex.co/](https://tribex.co/) — `en`, 348 tokens, 1 env hits — keywords: `sustainability`×1
2. [https://tribex.co/services/startup-innovation](https://tribex.co/services/startup-innovation) — `en`, 410 tokens, 0 env hits
3. [https://tribex.co/services/government-innovation](https://tribex.co/services/government-innovation) — `en`, 404 tokens, 1 env hits — keywords: `sustainability`×1
4. [https://tribex.co/services/innovation-services](https://tribex.co/services/innovation-services) — `en`, 282 tokens, 0 env hits
5. [https://tribex.co/services/corporate-innovation-services](https://tribex.co/services/corporate-innovation-services) — `en`, 387 tokens, 0 env hits
6. [https://tribex.co/flagship-accelerator](https://tribex.co/flagship-accelerator) — `en`, 349 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://tribex.co/xhub-tokyo](https://tribex.co/xhub-tokyo) — `en`, 447 tokens, 0 env hits
8. [https://tribex.co/success-stories](https://tribex.co/success-stories) — `en`, 156 tokens, 0 env hits
9. [https://tribex.co/partners](https://tribex.co/partners) — `en`, 50 tokens, 0 env hits
10. [https://tribex.co/cdn-cgi/l/email-protection](https://tribex.co/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
11. [https://tribex.co/network](https://tribex.co/network) — `en`, 116 tokens, 0 env hits
12. [https://tribex.co/accelerator/alumni](https://tribex.co/accelerator/alumni) — `en`, 1,533 tokens, 11 env hits — keywords: `energy`×4, `carbon`×3, `sustainability`×1, `sustainable`×1, `emissions`×1, `climate`×1
13. [https://tribex.co/accelerator](https://tribex.co/accelerator) — `en`, 245 tokens, 0 env hits
14. [https://tribex.co/services](https://tribex.co/services) — `?`, 0 tokens, 0 env hits
15. [https://tribex.co/blog](https://tribex.co/blog) — `en`, 135 tokens, 1 env hits — keywords: `energy`×1

## Env-word breakdown (matched, in original language)

- `energy` × 5
- `sustainability` × 3
- `carbon` × 3
- `sustainable` × 2
- `emissions` × 1
- `climate` × 1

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
