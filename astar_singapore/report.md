# Word Count Report: https://astar.network

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,993
- **env_word_count:** 6
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://astar.network/](https://astar.network/)

## Sources cited (pages crawled)

1. [https://astar.network/](https://astar.network/) — `en`, 660 tokens, 3 env hits — keywords: `sustainable`×1, `sustainability`×1, `environments`×1
2. [https://astar.network/about](https://astar.network/about) — `en`, 241 tokens, 0 env hits
3. [https://astar.network/ja/about](https://astar.network/ja/about) — `ja`, 83 tokens, 0 env hits
4. [https://astar.network/ko/about](https://astar.network/ko/about) — `ko`, 47 tokens, 0 env hits
5. [https://astar.network/solutions](https://astar.network/solutions) — `en`, 407 tokens, 0 env hits
6. [https://astar.network/developers](https://astar.network/developers) — `en`, 482 tokens, 1 env hits — keywords: `environment`×1
7. [https://astar.network/brand-asset-kit](https://astar.network/brand-asset-kit) — `en`, 215 tokens, 0 env hits
8. [https://astar.network/ecosystem](https://astar.network/ecosystem) — `en`, 179 tokens, 0 env hits
9. [https://astar.network/community](https://astar.network/community) — `en`, 212 tokens, 0 env hits
10. [https://astar.network/blog](https://astar.network/blog) — `en`, 1,250 tokens, 1 env hits — keywords: `sustainable`×1
11. [https://astar.network/term-of-use](https://astar.network/term-of-use) — `en`, 2,024 tokens, 1 env hits — keywords: `contamination`×1
12. [https://astar.network/ja/solutions](https://astar.network/ja/solutions) — `ja`, 84 tokens, 0 env hits
13. [https://astar.network/ko/solutions](https://astar.network/ko/solutions) — `ko`, 109 tokens, 0 env hits
14. [https://astar.network/builders-program](https://astar.network/builders-program) — `unknown`, 0 tokens, 0 env hits
15. [https://astar.network/spacelabs](https://astar.network/spacelabs) — `unknown`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2
- `sustainability` × 1
- `environments` × 1
- `environment` × 1
- `contamination` × 1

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
