# Word Count Report: https://www.gopluslabs.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, zh, ja (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,521
- **env_word_count:** 3
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://gopluslabs.io/en](https://gopluslabs.io/en)
- `zh` → [https://gopluslabs.io/zh](https://gopluslabs.io/zh)
- `ja` → [https://gopluslabs.io/ja](https://gopluslabs.io/ja)

## Sources cited (pages crawled)

1. [https://gopluslabs.io/en](https://gopluslabs.io/en) — `en`, 836 tokens, 0 env hits
2. [https://gopluslabs.io/en/about](https://gopluslabs.io/en/about) — `en`, 525 tokens, 1 env hits — keywords: `environment`×1
3. [https://gopluslabs.io/zh/about](https://gopluslabs.io/zh/about) — `no`, 158 tokens, 0 env hits
4. [https://gopluslabs.io/ja/about](https://gopluslabs.io/ja/about) — `en`, 517 tokens, 1 env hits — keywords: `environment`×1
5. [https://gopluslabs.io/en/use-case](https://gopluslabs.io/en/use-case) — `en`, 930 tokens, 0 env hits
6. [https://gopluslabs.io/security-api](https://gopluslabs.io/security-api) — `en`, 872 tokens, 0 env hits
7. [https://gopluslabs.io/en/micar-whitepaper](https://gopluslabs.io/en/micar-whitepaper) — `en`, 27 tokens, 0 env hits
8. [https://gopluslabs.io/en/media-kit](https://gopluslabs.io/en/media-kit) — `en`, 382 tokens, 0 env hits
9. [https://gopluslabs.io/en/research](https://gopluslabs.io/en/research) — `en`, 393 tokens, 1 env hits — keywords: `environment`×1
10. [https://gopluslabs.io/en/security-api](https://gopluslabs.io/en/security-api) — `en`, 872 tokens, 0 env hits
11. [https://gopluslabs.io/](https://gopluslabs.io/) — `en`, 836 tokens, 0 env hits
12. [https://gopluslabs.io/en/safe-token-protocol](https://gopluslabs.io/en/safe-token-protocol) — `en`, 693 tokens, 0 env hits
13. [https://gopluslabs.io/zh/use-case](https://gopluslabs.io/zh/use-case) — `mixed`, 300 tokens, 0 env hits
14. [https://gopluslabs.io/ja/use-case](https://gopluslabs.io/ja/use-case) — `en`, 924 tokens, 0 env hits
15. [https://gopluslabs.io/zh](https://gopluslabs.io/zh) — `no`, 256 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 3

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
