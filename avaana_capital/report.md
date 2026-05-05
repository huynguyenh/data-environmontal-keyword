# Word Count Report: https://www.avaanacapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,633
- **env_word_count:** 107
- **env_orientation_raw:** 1.90%

## Multi-language alternates declared by site

- `en` → [https://avaanacapital.com/](https://avaanacapital.com/)

## Sources cited (pages crawled)

1. [https://avaanacapital.com/](https://avaanacapital.com/) — `en`, 1,023 tokens, 12 env hits — keywords: `energy`×8, `solar`×2, `climate`×2
2. [https://avaanacapital.com/pages/team](https://avaanacapital.com/pages/team) — `en`, 318 tokens, 3 env hits — keywords: `energy`×3
3. [https://avaanacapital.com/pages/green-grahi](https://avaanacapital.com/pages/green-grahi) — `en`, 393 tokens, 11 env hits — keywords: `sustainable`×4, `water`×2, `waste`×2, `environmental`×2, `energy`×1
4. [https://avaanacapital.com/pages/eeki](https://avaanacapital.com/pages/eeki) — `en`, 301 tokens, 5 env hits — keywords: `environments`×2, `environmental`×2, `energy`×1
5. [https://avaanacapital.com/pages/kazam](https://avaanacapital.com/pages/kazam) — `en`, 377 tokens, 8 env hits — keywords: `energy`×8
6. [https://avaanacapital.com/pages/turno](https://avaanacapital.com/pages/turno) — `en`, 387 tokens, 3 env hits — keywords: `climate`×2, `energy`×1
7. [https://avaanacapital.com/pages/eggoz](https://avaanacapital.com/pages/eggoz) — `en`, 429 tokens, 1 env hits — keywords: `energy`×1
8. [https://avaanacapital.com/pages/sentra-world](https://avaanacapital.com/pages/sentra-world) — `en`, 387 tokens, 9 env hits — keywords: `emissions`×4, `carbon`×3, `energy`×1, `emission`×1
9. [https://avaanacapital.com/pages/amperhour](https://avaanacapital.com/pages/amperhour) — `en`, 424 tokens, 12 env hits — keywords: `energy`×12
10. [https://avaanacapital.com/pages/farmart](https://avaanacapital.com/pages/farmart) — `en`, 461 tokens, 2 env hits — keywords: `energy`×2
11. [https://avaanacapital.com/pages/wastelink](https://avaanacapital.com/pages/wastelink) — `en`, 396 tokens, 23 env hits — keywords: `wastelink`×14, `waste`×8, `energy`×1
12. [https://avaanacapital.com/search](https://avaanacapital.com/search) — `en`, 41 tokens, 1 env hits — keywords: `energy`×1
13. [https://avaanacapital.com/pages/agriculture-and-food-systems](https://avaanacapital.com/pages/agriculture-and-food-systems) — `en`, 187 tokens, 6 env hits — keywords: `climate`×3, `waste`×2, `energy`×1
14. [https://avaanacapital.com/pages/equilibrium](https://avaanacapital.com/pages/equilibrium) — `en`, 344 tokens, 9 env hits — keywords: `sustainable`×4, `ecological`×2, `waste-to-value`×2, `energy`×1
15. [https://avaanacapital.com/pages/advanced-materials](https://avaanacapital.com/pages/advanced-materials) — `en`, 165 tokens, 2 env hits — keywords: `energy`×1, `sustainability`×1

## Env-word breakdown (matched, in original language)

- `energy` × 43
- `wastelink` × 14
- `waste` × 12
- `sustainable` × 8
- `climate` × 7
- `environmental` × 4
- `emissions` × 4
- `carbon` × 3
- `solar` × 2
- `water` × 2
- `environments` × 2
- `ecological` × 2
- `waste-to-value` × 2
- `emission` × 1
- `sustainability` × 1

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
