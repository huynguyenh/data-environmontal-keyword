# Word Count Report: https://www.ordzaar.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,785
- **env_word_count:** 19
- **env_orientation_raw:** 0.24%

## Multi-language alternates declared by site

- `en` → [https://ordzaar.com/](https://ordzaar.com/)

## Sources cited (pages crawled)

1. [https://ordzaar.com/](https://ordzaar.com/) — `de`, 4 tokens, 0 env hits
2. [https://ordzaar.com/applications/new](https://ordzaar.com/applications/new) — `en`, 14 tokens, 0 env hits
3. [https://ordzaar.com/portfolio?tab=ordinals&subtab=offers_received](https://ordzaar.com/portfolio?tab=ordinals&subtab=offers_received) — `en`, 15 tokens, 0 env hits
4. [https://ordzaar.com/blog](https://ordzaar.com/blog) — `en`, 674 tokens, 2 env hits — keywords: `preserve`×1, `sustainability`×1
5. [https://ordzaar.com/status](https://ordzaar.com/status) — `en`, 93 tokens, 0 env hits
6. [https://ordzaar.com/collections](https://ordzaar.com/collections) — `de`, 4 tokens, 0 env hits
7. [https://ordzaar.com/tools](https://ordzaar.com/tools) — `en`, 58 tokens, 0 env hits
8. [https://ordzaar.com/tools/collection-image-meta-gen](https://ordzaar.com/tools/collection-image-meta-gen) — `en`, 29 tokens, 0 env hits
9. [https://ordzaar.com/tools/art-compression](https://ordzaar.com/tools/art-compression) — `en`, 27 tokens, 0 env hits
10. [https://ordzaar.com/inscribe](https://ordzaar.com/inscribe) — `en`, 46 tokens, 0 env hits
11. [https://ordzaar.com/tools/psbt-decoder](https://ordzaar.com/tools/psbt-decoder) — `en`, 19 tokens, 0 env hits
12. [https://ordzaar.com/blog/clavicular-looksmaxxing-with-peptides-the-2026-deep-dive](https://ordzaar.com/blog/clavicular-looksmaxxing-with-peptides-the-2026-deep-dive) — `en`, 2,423 tokens, 12 env hits — keywords: `water`×7, `natural`×3, `contaminated`×1, `preserve`×1
13. [https://ordzaar.com/blog/skin-quality-looksmaxxing-peptides-guide](https://ordzaar.com/blog/skin-quality-looksmaxxing-peptides-guide) — `en`, 2,582 tokens, 2 env hits — keywords: `waste`×1, `wasted`×1
14. [https://ordzaar.com/blog/in-blockchain-s-labyrinth-a-quest-for-merchandising](https://ordzaar.com/blog/in-blockchain-s-labyrinth-a-quest-for-merchandising) — `en`, 922 tokens, 1 env hits — keywords: `preserve`×1
15. [https://ordzaar.com/blog/collecting-rare-sats-on-bitcoin](https://ordzaar.com/blog/collecting-rare-sats-on-bitcoin) — `en`, 875 tokens, 2 env hits — keywords: `preserve`×1, `preservation`×1

## Env-word breakdown (matched, in original language)

- `water` × 7
- `preserve` × 4
- `natural` × 3
- `sustainability` × 1
- `contaminated` × 1
- `waste` × 1
- `wasted` × 1
- `preservation` × 1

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
