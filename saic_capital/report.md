# Word Count Report: https://www.saicvc.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,883
- **env_word_count:** 28
- **env_orientation_raw:** 0.57%

## Multi-language alternates declared by site

- `en` → [https://saicvc.com/](https://saicvc.com/)

## Sources cited (pages crawled)

1. [https://saicvc.com/](https://saicvc.com/) — `en`, 122 tokens, 2 env hits — keywords: `sustainable`×1, `energy`×1
2. [https://saicvc.com/about-2](https://saicvc.com/about-2) — `en`, 818 tokens, 0 env hits
3. [https://saicvc.com/team-use-this](https://saicvc.com/team-use-this) — `en`, 29 tokens, 0 env hits
4. [https://saicvc.com/news-page-test](https://saicvc.com/news-page-test) — `en`, 758 tokens, 6 env hits — keywords: `energy`×5, `rechargeable`×1
5. [https://saicvc.com/portfolio-use-this](https://saicvc.com/portfolio-use-this) — `en`, 210 tokens, 3 env hits — keywords: `energy`×3
6. [https://saicvc.com/2025/06/05/saic-portfolio-company-circle-successfully-goes-public](https://saicvc.com/2025/06/05/saic-portfolio-company-circle-successfully-goes-public) — `en`, 346 tokens, 2 env hits — keywords: `energy`×2
7. [https://saicvc.com/services](https://saicvc.com/services) — `en`, 570 tokens, 0 env hits
8. [https://saicvc.com/2022/03/25/kura-technologies-won-two-ces-innovation-awards](https://saicvc.com/2022/03/25/kura-technologies-won-two-ces-innovation-awards) — `en`, 316 tokens, 2 env hits — keywords: `environment`×1, `energy`×1
9. [https://saicvc.com/2022/03/25/grubmarket-gobbles-up-120m-at-a-1b-pre-money-valuation-to-take-on-the-food-supply-chain](https://saicvc.com/2022/03/25/grubmarket-gobbles-up-120m-at-a-1b-pre-money-valuation-to-take-on-the-food-supply-chain) — `en`, 314 tokens, 1 env hits — keywords: `energy`×1
10. [https://saicvc.com/2022/03/25/battery-startup-ses-debuts-on-nyse](https://saicvc.com/2022/03/25/battery-startup-ses-debuts-on-nyse) — `en`, 313 tokens, 3 env hits — keywords: `energy`×2, `rechargeable`×1
11. [https://saicvc.com/2022/07/31/893](https://saicvc.com/2022/07/31/893) — `en`, 193 tokens, 1 env hits — keywords: `energy`×1
12. [https://saicvc.com/2022/10/31/897](https://saicvc.com/2022/10/31/897) — `en`, 182 tokens, 1 env hits — keywords: `energy`×1
13. [https://saicvc.com/2023/05/31/enervenue](https://saicvc.com/2023/05/31/enervenue) — `en`, 194 tokens, 2 env hits — keywords: `energy`×2
14. [https://saicvc.com/2023/05/31/h2u-technologies](https://saicvc.com/2023/05/31/h2u-technologies) — `en`, 187 tokens, 2 env hits — keywords: `energy`×2
15. [https://saicvc.com/2025/01/08/googe-successfully-listed-on-the-shenzhen-stock-exchange-chinext](https://saicvc.com/2025/01/08/googe-successfully-listed-on-the-shenzhen-stock-exchange-chinext) — `en`, 331 tokens, 3 env hits — keywords: `energy`×3

## Env-word breakdown (matched, in original language)

- `energy` × 24
- `rechargeable` × 2
- `sustainable` × 1
- `environment` × 1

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
