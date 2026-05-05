# Word Count Report: https://www.crosscourt.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 10
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 20,000
- **env_word_count:** 25
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://crosscourt.vc/](https://crosscourt.vc/)

## Sources cited (pages crawled)

1. [https://crosscourt.vc/](https://crosscourt.vc/) — `en`, 870 tokens, 5 env hits — keywords: `emission`×1, `sustainable`×1, `air`×1, `environments`×1, `energy`×1
2. [https://crosscourt.vc/blog](https://crosscourt.vc/blog) — `en`, 6,048 tokens, 5 env hits — keywords: `sustainable`×3, `natural`×1, `environmental`×1
3. [https://crosscourt.vc/join-us](https://crosscourt.vc/join-us) — `en`, 27 tokens, 0 env hits
4. [https://crosscourt.vc/home](https://crosscourt.vc/home) — `en`, 870 tokens, 5 env hits — keywords: `emission`×1, `sustainable`×1, `air`×1, `environments`×1, `energy`×1
5. [https://crosscourt.vc/blog/governing-thinking-through-epistemic-uncertainty](https://crosscourt.vc/blog/governing-thinking-through-epistemic-uncertainty) — `en`, 862 tokens, 1 env hits — keywords: `natural`×1
6. [https://crosscourt.vc/blog?author=655f756525830979bea61547](https://crosscourt.vc/blog?author=655f756525830979bea61547) — `en`, 6,048 tokens, 5 env hits — keywords: `sustainable`×3, `natural`×1, `environmental`×1
7. [https://crosscourt.vc/blog/agi-is-now-in-sight-and-is-inevitable](https://crosscourt.vc/blog/agi-is-now-in-sight-and-is-inevitable) — `en`, 1,048 tokens, 0 env hits
8. [https://crosscourt.vc/blog/the-ai-revolution-parallels-with-the-internet-and-the-rise-of-process-power](https://crosscourt.vc/blog/the-ai-revolution-parallels-with-the-internet-and-the-rise-of-process-power) — `en`, 1,616 tokens, 3 env hits — keywords: `sustainable`×3
9. [https://crosscourt.vc/blog/tennis-and-venture-capital-parallels](https://crosscourt.vc/blog/tennis-and-venture-capital-parallels) — `en`, 2,036 tokens, 1 env hits — keywords: `environmental`×1
10. [https://crosscourt.vc/blog/053024](https://crosscourt.vc/blog/053024) — `en`, 575 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 11
- `natural` × 3
- `environmental` × 3
- `emission` × 2
- `air` × 2
- `environments` × 2
- `energy` × 2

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
