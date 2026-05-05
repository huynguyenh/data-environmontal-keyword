# Word Count Report: https://www.mpower-partners.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 21,279
- **env_word_count:** 92
- **env_orientation_raw:** 0.43%

## Multi-language alternates declared by site

- `en` → [https://mpower-partners.com/](https://mpower-partners.com/)

## Sources cited (pages crawled)

1. [https://mpower-partners.com/](https://mpower-partners.com/) — `en`, 1,783 tokens, 11 env hits — keywords: `sustainability`×7, `energy-efficient`×4
2. [https://mpower-partners.com/about](https://mpower-partners.com/about) — `en`, 579 tokens, 2 env hits — keywords: `sustainable`×2
3. [https://mpower-partners.com/jp/about](https://mpower-partners.com/jp/about) — `pt`, 424 tokens, 0 env hits
4. [https://mpower-partners.com/team](https://mpower-partners.com/team) — `en`, 692 tokens, 1 env hits — keywords: `sustainable`×1
5. [https://mpower-partners.com/news](https://mpower-partners.com/news) — `en`, 809 tokens, 3 env hits — keywords: `energy-efficient`×3
6. [https://mpower-partners.com/jp/home](https://mpower-partners.com/jp/home) — `pt`, 1,391 tokens, 0 env hits
7. [https://mpower-partners.com/blog](https://mpower-partners.com/blog) — `en`, 1,023 tokens, 11 env hits — keywords: `sustainability`×8, `environmental`×3
8. [https://mpower-partners.com/portfolio](https://mpower-partners.com/portfolio) — `en`, 1,752 tokens, 33 env hits — keywords: `climate`×11, `energy`×8, `recycling`×2, `air`×2, `pollution`×2, `waste`×2, `sustainability`×2, `sustainable`×2, `energy-efficient`×2
9. [https://mpower-partners.com/wpower](https://mpower-partners.com/wpower) — `pt`, 1,363 tokens, 0 env hits
10. [https://mpower-partners.com/policies](https://mpower-partners.com/policies) — `en`, 4,389 tokens, 13 env hits — keywords: `environment`×4, `environmental`×3, `sustainable`×2, `emissions`×2, `carbon`×1, `erosion`×1
11. [https://mpower-partners.com/jp/blog](https://mpower-partners.com/jp/blog) — `pt`, 893 tokens, 0 env hits
12. [https://mpower-partners.com/jp/news](https://mpower-partners.com/jp/news) — `pt`, 770 tokens, 0 env hits
13. [https://mpower-partners.com/jp/portfolio](https://mpower-partners.com/jp/portfolio) — `pt`, 1,667 tokens, 15 env hits — keywords: `climate`×9, `energy`×6
14. [https://mpower-partners.com/jp/team](https://mpower-partners.com/jp/team) — `pt`, 523 tokens, 0 env hits
15. [https://mpower-partners.com/jp/policies](https://mpower-partners.com/jp/policies) — `pt`, 3,221 tokens, 3 env hits — keywords: `environmental`×2, `emissions`×1

## Env-word breakdown (matched, in original language)

- `climate` × 20
- `sustainability` × 17
- `energy` × 14
- `energy-efficient` × 9
- `environmental` × 8
- `sustainable` × 7
- `environment` × 4
- `emissions` × 3
- `recycling` × 2
- `air` × 2
- `pollution` × 2
- `waste` × 2
- `carbon` × 1
- `erosion` × 1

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
