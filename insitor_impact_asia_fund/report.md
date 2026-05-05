# Word Count Report: https://www.insitorpartners.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 9
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,713
- **env_word_count:** 28
- **env_orientation_raw:** 0.59%

## Multi-language alternates declared by site

- `en` → [https://insitorpartners.com/](https://insitorpartners.com/)

## Sources cited (pages crawled)

1. [https://insitorpartners.com/](https://insitorpartners.com/) — `en`, 96 tokens, 0 env hits
2. [https://insitorpartners.com/our-values](https://insitorpartners.com/our-values) — `en`, 355 tokens, 7 env hits — keywords: `sustainable`×4, `sustainability`×1, `water`×1, `energy`×1
3. [https://insitorpartners.com/our-portfolio](https://insitorpartners.com/our-portfolio) — `en`, 115 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://insitorpartners.com/our-team](https://insitorpartners.com/our-team) — `?`, 0 tokens, 0 env hits
5. [https://insitorpartners.com/insitor-legal](https://insitorpartners.com/insitor-legal) — `en`, 1,116 tokens, 1 env hits — keywords: `environment`×1
6. [https://insitorpartners.com/ourwork](https://insitorpartners.com/ourwork) — `en`, 673 tokens, 0 env hits
7. [https://insitorpartners.com/insitor-team](https://insitorpartners.com/insitor-team) — `en`, 164 tokens, 0 env hits
8. [https://insitorpartners.com/home](https://insitorpartners.com/home) — `en`, 96 tokens, 0 env hits
9. [https://insitorpartners.com/insitor-portfolio](https://insitorpartners.com/insitor-portfolio) — `en`, 2,005 tokens, 19 env hits — keywords: `water`×6, `energy`×4, `solar`×2, `carbon`×2, `purifiers`×1, `emissions`×1, `climate`×1, `waste`×1, `sustainability`×1
10. [https://insitorpartners.com/insitor-opim](https://insitorpartners.com/insitor-opim) — `en`, 93 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 7
- `sustainable` × 5
- `energy` × 5
- `sustainability` × 2
- `solar` × 2
- `carbon` × 2
- `environment` × 1
- `purifiers` × 1
- `emissions` × 1
- `climate` × 1
- `waste` × 1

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
