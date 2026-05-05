# Word Count Report: https://www.doral-tech.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 18,997
- **env_word_count:** 188
- **env_orientation_raw:** 0.99%

## Multi-language alternates declared by site

- `en` → [https://doral-tech.com/](https://doral-tech.com/)

## Sources cited (pages crawled)

1. [https://doral-tech.com/](https://doral-tech.com/) — `en`, 1,991 tokens, 9 env hits — keywords: `energy`×3, `climate`×3, `sustainable`×2, `environmental`×1
2. [https://doral-tech.com/about](https://doral-tech.com/about) — `en`, 2,109 tokens, 17 env hits — keywords: `energy`×11, `sustainability`×2, `sustainable`×1, `biogas`×1, `climate`×1, `solar`×1
3. [https://doral-tech.com/news](https://doral-tech.com/news) — `en`, 1,847 tokens, 8 env hits — keywords: `energy`×5, `climate`×3
4. [https://doral-tech.com/portfolio](https://doral-tech.com/portfolio) — `en`, 2,399 tokens, 53 env hits — keywords: `energy`×29, `carbon`×4, `sustainable`×2, `environmental`×2, `waste`×2, `emissions`×2, `air`×2, `solar`×2, `water`×2, `recycling`×1, `rechargeable`×1, `eco-friendly`×1, `energy-efficient`×1, `biogas`×1, `sustainability`×1
5. [https://doral-tech.com/Portfolio](https://doral-tech.com/Portfolio) — `en`, 2,399 tokens, 53 env hits — keywords: `energy`×29, `carbon`×4, `sustainable`×2, `environmental`×2, `waste`×2, `emissions`×2, `air`×2, `solar`×2, `water`×2, `recycling`×1, `rechargeable`×1, `eco-friendly`×1, `energy-efficient`×1, `biogas`×1, `sustainability`×1
6. [https://doral-tech.com/jet-popup/roee](https://doral-tech.com/jet-popup/roee) — `en`, 131 tokens, 6 env hits — keywords: `energy`×4, `sustainability`×1, `climate`×1
7. [https://doral-tech.com/jet-popup/roee-cloned-532](https://doral-tech.com/jet-popup/roee-cloned-532) — `en`, 75 tokens, 1 env hits — keywords: `energy`×1
8. [https://doral-tech.com/jet-popup/sara](https://doral-tech.com/jet-popup/sara) — `en`, 82 tokens, 5 env hits — keywords: `energy`×4, `solar`×1
9. [https://doral-tech.com/?jet-theme-core=header](https://doral-tech.com/?jet-theme-core=header) — `en`, 1,991 tokens, 9 env hits — keywords: `energy`×3, `climate`×3, `sustainable`×2, `environmental`×1
10. [https://doral-tech.com/?jet-theme-core=footer](https://doral-tech.com/?jet-theme-core=footer) — `en`, 1,991 tokens, 9 env hits — keywords: `energy`×3, `climate`×3, `sustainable`×2, `environmental`×1
11. [https://doral-tech.com/?jet-theme-core=404](https://doral-tech.com/?jet-theme-core=404) — `en`, 1,991 tokens, 9 env hits — keywords: `energy`×3, `climate`×3, `sustainable`×2, `environmental`×1
12. [https://doral-tech.com/?jet-theme-core=header-2](https://doral-tech.com/?jet-theme-core=header-2) — `en`, 1,991 tokens, 9 env hits — keywords: `energy`×3, `climate`×3, `sustainable`×2, `environmental`×1

## Env-word breakdown (matched, in original language)

- `energy` × 98
- `climate` × 20
- `sustainable` × 15
- `environmental` × 9
- `carbon` × 8
- `solar` × 6
- `sustainability` × 5
- `waste` × 4
- `emissions` × 4
- `air` × 4
- `water` × 4
- `biogas` × 3
- `recycling` × 2
- `rechargeable` × 2
- `eco-friendly` × 2
- `energy-efficient` × 2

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
