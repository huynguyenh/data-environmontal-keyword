# Word Count Report: https://www.sanyo-trading.co.jp

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ja
- **languages_available:** ja (primary: `ja`)
- **translated:** 0
- **total_word_count:** 4,386
- **env_word_count:** 143
- **env_orientation_raw:** 3.26%

## Multi-language alternates declared by site

- `ja` → [https://sanyo-trading.co.jp/](https://sanyo-trading.co.jp/)

## Sources cited (pages crawled)

1. [https://sanyo-trading.co.jp/](https://sanyo-trading.co.jp/) — `ja`, 142 tokens, 1 env hits — keywords: `sustainability`×1
2. [https://sanyo-trading.co.jp/company/values](https://sanyo-trading.co.jp/company/values) — `ja`, 7 tokens, 0 env hits
3. [https://sanyo-trading.co.jp/company/about](https://sanyo-trading.co.jp/company/about) — `ja`, 148 tokens, 0 env hits
4. [https://sanyo-trading.co.jp/sustainability/sanyo_sustainability](https://sanyo-trading.co.jp/sustainability/sanyo_sustainability) — `ja`, 20 tokens, 0 env hits
5. [https://sanyo-trading.co.jp/sustainability](https://sanyo-trading.co.jp/sustainability) — `ja`, 15 tokens, 3 env hits — keywords: `sustainability`×2, `environment`×1
6. [https://sanyo-trading.co.jp/sustainability/activities](https://sanyo-trading.co.jp/sustainability/activities) — `ja`, 58 tokens, 0 env hits
7. [https://sanyo-trading.co.jp/sustainability/governance](https://sanyo-trading.co.jp/sustainability/governance) — `ja`, 164 tokens, 0 env hits
8. [https://sanyo-trading.co.jp/sustainability/environment](https://sanyo-trading.co.jp/sustainability/environment) — `ja`, 69 tokens, 0 env hits
9. [https://sanyo-trading.co.jp/sanyo_sustainability](https://sanyo-trading.co.jp/sanyo_sustainability) — `en`, 759 tokens, 31 env hits — keywords: `sustainability`×18, `sustainable`×5, `environmental`×4, `climate`×2, `energy`×1, `environment-friendly`×1
10. [https://sanyo-trading.co.jp/environment](https://sanyo-trading.co.jp/environment) — `ja`, 69 tokens, 0 env hits
11. [https://sanyo-trading.co.jp/eng/company/values](https://sanyo-trading.co.jp/eng/company/values) — `en`, 266 tokens, 1 env hits — keywords: `sustainable`×1
12. [https://sanyo-trading.co.jp/eng/company/about](https://sanyo-trading.co.jp/eng/company/about) — `en`, 924 tokens, 2 env hits — keywords: `energy`×2
13. [https://sanyo-trading.co.jp/eng/sustainability](https://sanyo-trading.co.jp/eng/sustainability) — `en`, 153 tokens, 13 env hits — keywords: `sustainability`×7, `environmental`×4, `sustainable`×1, `climate`×1
14. [https://sanyo-trading.co.jp/eng/sustainability/sanyo_sustainability](https://sanyo-trading.co.jp/eng/sustainability/sanyo_sustainability) — `en`, 759 tokens, 31 env hits — keywords: `sustainability`×18, `sustainable`×5, `environmental`×4, `climate`×2, `energy`×1, `environment-friendly`×1
15. [https://sanyo-trading.co.jp/eng/sustainability/environment](https://sanyo-trading.co.jp/eng/sustainability/environment) — `en`, 833 tokens, 61 env hits — keywords: `environmental`×25, `climate`×5, `sustainability`×4, `environmentally`×4, `conservation`×3, `recycling`×3, `energy`×3, `environment`×2, `waste`×2, `emissions`×2, `carbon`×2, `recycling-oriented`×2, `sustainable`×1, `pollution`×1, `natural`×1, `recycled`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 50
- `environmental` × 37
- `sustainable` × 13
- `climate` × 10
- `energy` × 7
- `environmentally` × 4
- `environment` × 3
- `conservation` × 3
- `recycling` × 3
- `environment-friendly` × 2
- `waste` × 2
- `emissions` × 2
- `carbon` × 2
- `recycling-oriented` × 2
- `pollution` × 1
- `natural` × 1
- `recycled` × 1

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
