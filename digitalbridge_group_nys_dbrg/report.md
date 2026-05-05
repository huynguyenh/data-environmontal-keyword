# Word Count Report: https://www.digitalbridge.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 45,108
- **env_word_count:** 58
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://digitalbridge.com/](https://digitalbridge.com/)

## Sources cited (pages crawled)

1. [https://digitalbridge.com/](https://digitalbridge.com/) — `en`, 513 tokens, 0 env hits
2. [https://digitalbridge.com/about](https://digitalbridge.com/about) — `en`, 18,185 tokens, 25 env hits — keywords: `energy`×14, `climate`×3, `sustainability`×2, `environments`×2, `solar`×1, `waterloo`×1, `sustainable`×1, `natural`×1
3. [https://digitalbridge.com/about/leadership](https://digitalbridge.com/about/leadership) — `en`, 17,826 tokens, 25 env hits — keywords: `energy`×14, `climate`×3, `sustainability`×2, `environments`×2, `waterloo`×1, `sustainable`×1, `natural`×1, `solar`×1
4. [https://digitalbridge.com/news](https://digitalbridge.com/news) — `en`, 531 tokens, 0 env hits
5. [https://digitalbridge.com/business/index](https://digitalbridge.com/business/index) — `en`, 482 tokens, 0 env hits
6. [https://digitalbridge.com/business/digital-equity](https://digitalbridge.com/business/digital-equity) — `en`, 1,864 tokens, 3 env hits — keywords: `environment`×1, `environments`×1, `sustainable`×1
7. [https://digitalbridge.com/public-shareholders/index](https://digitalbridge.com/public-shareholders/index) — `?`, 0 tokens, 0 env hits
8. [https://digitalbridge.com/business/digital-credit](https://digitalbridge.com/business/digital-credit) — `en`, 1,659 tokens, 0 env hits
9. [https://digitalbridge.com/private-investors](https://digitalbridge.com/private-investors) — `mixed`, 3 tokens, 0 env hits
10. [https://digitalbridge.com/business/ventures](https://digitalbridge.com/business/ventures) — `en`, 699 tokens, 0 env hits
11. [https://digitalbridge.com/business/liquid-strategies](https://digitalbridge.com/business/liquid-strategies) — `en`, 148 tokens, 0 env hits
12. [https://digitalbridge.com/business/core-plus](https://digitalbridge.com/business/core-plus) — `en`, 600 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://digitalbridge.com/business](https://digitalbridge.com/business) — `en`, 482 tokens, 0 env hits
14. [https://digitalbridge.com/investor-day](https://digitalbridge.com/investor-day) — `en`, 512 tokens, 1 env hits — keywords: `environment`×1
15. [https://digitalbridge.com/portfolio](https://digitalbridge.com/portfolio) — `en`, 1,604 tokens, 3 env hits — keywords: `environment`×1, `environments`×1, `sustainable`×1

## Env-word breakdown (matched, in original language)

- `energy` × 28
- `climate` × 6
- `environments` × 6
- `sustainable` × 5
- `sustainability` × 4
- `environment` × 3
- `solar` × 2
- `waterloo` × 2
- `natural` × 2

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
