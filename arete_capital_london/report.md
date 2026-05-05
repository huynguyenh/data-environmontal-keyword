# Word Count Report: https://www.aretecapital.xyz

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 14,253
- **env_word_count:** 10
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://aretecapital.xyz/](https://aretecapital.xyz/)

## Sources cited (pages crawled)

1. [https://aretecapital.xyz/](https://aretecapital.xyz/) — `en`, 368 tokens, 0 env hits
2. [https://aretecapital.xyz/about](https://aretecapital.xyz/about) — `en`, 293 tokens, 0 env hits
3. [https://aretecapital.xyz/research](https://aretecapital.xyz/research) — `en`, 186 tokens, 0 env hits
4. [https://aretecapital.xyz/portfolio](https://aretecapital.xyz/portfolio) — `en`, 203 tokens, 0 env hits
5. [https://aretecapital.xyz/blog](https://aretecapital.xyz/blog) — `?`, 0 tokens, 0 env hits
6. [https://aretecapital.xyz/posts?author=659e3d3ca404d02800c34ff4](https://aretecapital.xyz/posts?author=659e3d3ca404d02800c34ff4) — `en`, 143 tokens, 0 env hits
7. [https://aretecapital.xyz/posts?author=659e4aacfb03562bebc62a88](https://aretecapital.xyz/posts?author=659e4aacfb03562bebc62a88) — `en`, 114 tokens, 0 env hits
8. [https://aretecapital.xyz/posts](https://aretecapital.xyz/posts) — `en`, 167 tokens, 0 env hits
9. [https://aretecapital.xyz/home-2](https://aretecapital.xyz/home-2) — `en`, 463 tokens, 0 env hits
10. [https://aretecapital.xyz/home](https://aretecapital.xyz/home) — `en`, 368 tokens, 0 env hits
11. [https://aretecapital.xyz/portfolio-2](https://aretecapital.xyz/portfolio-2) — `en`, 214 tokens, 0 env hits
12. [https://aretecapital.xyz/home-1](https://aretecapital.xyz/home-1) — `en`, 336 tokens, 0 env hits
13. [https://aretecapital.xyz/posts/intents](https://aretecapital.xyz/posts/intents) — `en`, 3,686 tokens, 2 env hits — keywords: `natural`×1, `environments`×1
14. [https://aretecapital.xyz/posts/realworld-asset-thesis-tradmarkets](https://aretecapital.xyz/posts/realworld-asset-thesis-tradmarkets) — `en`, 3,977 tokens, 4 env hits — keywords: `environments`×1, `natural`×1, `preserving`×1, `environment`×1
15. [https://aretecapital.xyz/posts/optimistic-rollups](https://aretecapital.xyz/posts/optimistic-rollups) — `en`, 3,735 tokens, 4 env hits — keywords: `environment`×4

## Env-word breakdown (matched, in original language)

- `environment` × 5
- `natural` × 2
- `environments` × 2
- `preserving` × 1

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
