# Word Count Report: https://www.docquity.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en, id, th, vi, ja (primary: `en`)
- **translated:** 0
- **total_word_count:** 21,426
- **env_word_count:** 10
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://docquity.com/en-ph/](https://docquity.com/en-ph/)
- `id` → [https://docquity.com/id/](https://docquity.com/id/)
- `th` → [https://docquity.com/th/](https://docquity.com/th/)
- `vi` → [https://docquity.com/vi/](https://docquity.com/vi/)
- `ja` → [https://docquity.com/ja/](https://docquity.com/ja/)

## Sources cited (pages crawled)

1. [https://docquity.com/](https://docquity.com/) — `en`, 2,035 tokens, 1 env hits — keywords: `waste`×1
2. [https://docquity.com/about](https://docquity.com/about) — `en`, 1,448 tokens, 3 env hits — keywords: `environment`×1, `environmental`×1, `sustainability`×1
3. [https://docquity.com/about-2](https://docquity.com/about-2) — `en`, 1,266 tokens, 1 env hits — keywords: `environment`×1
4. [https://docquity.com/en-my/about](https://docquity.com/en-my/about) — `en`, 1,466 tokens, 1 env hits — keywords: `environment`×1
5. [https://docquity.com/en-ph/about](https://docquity.com/en-ph/about) — `en`, 1,373 tokens, 1 env hits — keywords: `environment`×1
6. [https://docquity.com/id/about](https://docquity.com/id/about) — `id`, 1,332 tokens, 0 env hits
7. [https://docquity.com/th/about](https://docquity.com/th/about) — `th`, 705 tokens, 0 env hits
8. [https://docquity.com/vi/about](https://docquity.com/vi/about) — `vi`, 1,243 tokens, 2 env hits — keywords: `môi trường`×1, `nước`×1
9. [https://docquity.com/ja/about](https://docquity.com/ja/about) — `en`, 698 tokens, 0 env hits
10. [https://docquity.com/wall-of-love](https://docquity.com/wall-of-love) — `en`, 2,989 tokens, 1 env hits — keywords: `environment`×1
11. [https://docquity.com/all-articles](https://docquity.com/all-articles) — `?`, 0 tokens, 0 env hits
12. [https://docquity.com/id](https://docquity.com/id) — `id`, 1,922 tokens, 0 env hits
13. [https://docquity.com/ja](https://docquity.com/ja) — `mixed`, 1,065 tokens, 0 env hits
14. [https://docquity.com/en-my](https://docquity.com/en-my) — `en`, 1,942 tokens, 0 env hits
15. [https://docquity.com/en-ph](https://docquity.com/en-ph) — `en`, 1,942 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 5
- `waste` × 1
- `environmental` × 1
- `sustainability` × 1
- `môi trường` × 1
- `nước` × 1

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
