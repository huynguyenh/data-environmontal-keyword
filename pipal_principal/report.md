# Word Count Report: https://www.pipalprincipal.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 7
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,371
- **env_word_count:** 34
- **env_orientation_raw:** 1.01%

## Multi-language alternates declared by site

- `en` → [https://www.pipalprincipal.com/en/](https://www.pipalprincipal.com/en/)

## Sources cited (pages crawled)

1. [https://pipalprincipal.com/en](https://pipalprincipal.com/en) — `en`, 50 tokens, 0 env hits
2. [https://pipalprincipal.com/en/about](https://pipalprincipal.com/en/about) — `en`, 85 tokens, 0 env hits
3. [https://pipalprincipal.com/en/insights](https://pipalprincipal.com/en/insights) — `en`, 1,589 tokens, 30 env hits — keywords: `energy`×7, `carbon`×5, `climate`×4, `solar`×3, `sustainable`×3, `emissions`×2, `environmental`×2, `water`×1, `waste`×1, `sustainability`×1, `environments`×1
4. [https://pipalprincipal.com/en/investment](https://pipalprincipal.com/en/investment) — `en`, 431 tokens, 4 env hits — keywords: `sustainable`×2, `energy`×1, `climate`×1
5. [https://pipalprincipal.com/en/news](https://pipalprincipal.com/en/news) — `en`, 396 tokens, 0 env hits
6. [https://pipalprincipal.com/en/news/1](https://pipalprincipal.com/en/news/1) — `en`, 410 tokens, 0 env hits
7. [https://pipalprincipal.com/en/news/1?back=f9f1d939ee393d212d86cc7cb9d8afd1](https://pipalprincipal.com/en/news/1?back=f9f1d939ee393d212d86cc7cb9d8afd1) — `en`, 410 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 8
- `carbon` × 5
- `sustainable` × 5
- `climate` × 5
- `solar` × 3
- `emissions` × 2
- `environmental` × 2
- `water` × 1
- `waste` × 1
- `sustainability` × 1
- `environments` × 1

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
