# Word Count Report: https://www.lionsbot.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,494
- **env_word_count:** 89
- **env_orientation_raw:** 0.85%

## Multi-language alternates declared by site

- `en` → [https://lionsbot.com/](https://lionsbot.com/)

## Sources cited (pages crawled)

1. [https://lionsbot.com/](https://lionsbot.com/) — `en`, 645 tokens, 4 env hits — keywords: `sustainability`×3, `water`×1
2. [https://lionsbot.com/about-us](https://lionsbot.com/about-us) — `en`, 1,117 tokens, 6 env hits — keywords: `sustainability`×4, `water`×1, `wasted`×1
3. [https://lionsbot.com/sustainability](https://lionsbot.com/sustainability) — `en`, 582 tokens, 14 env hits — keywords: `water`×6, `sustainability`×4, `energy`×2, `carbon`×2
4. [https://lionsbot.com/sustainable-and-efficient](https://lionsbot.com/sustainable-and-efficient) — `en`, 403 tokens, 5 env hits — keywords: `sustainability`×3, `sustainable`×2
5. [https://lionsbot.com/technology-old](https://lionsbot.com/technology-old) — `en`, 1,074 tokens, 12 env hits — keywords: `sustainability`×4, `water`×4, `pollution`×1, `wastage`×1, `recyclable`×1, `energy`×1
6. [https://lionsbot.com/technology](https://lionsbot.com/technology) — `en`, 956 tokens, 4 env hits — keywords: `sustainability`×3, `water`×1
7. [https://lionsbot.com/r5-professional-cleaning-robot](https://lionsbot.com/r5-professional-cleaning-robot) — `en`, 1,134 tokens, 9 env hits — keywords: `sustainability`×6, `environments`×1, `environmental`×1, `environment`×1
8. [https://lionsbot.com/the-r12-rex](https://lionsbot.com/the-r12-rex) — `en`, 751 tokens, 8 env hits — keywords: `water`×3, `sustainability`×3, `recharges`×1, `waste`×1
9. [https://lionsbot.com/support-warranty](https://lionsbot.com/support-warranty) — `en`, 593 tokens, 3 env hits — keywords: `sustainability`×3
10. [https://lionsbot.com/r5-scrub-profess…l-cleaning-robot](https://lionsbot.com/r5-scrub-profess…l-cleaning-robot) — `?`, 0 tokens, 0 env hits
11. [https://lionsbot.com/why-lionsbot](https://lionsbot.com/why-lionsbot) — `en`, 787 tokens, 11 env hits — keywords: `energy`×3, `water`×3, `sustainability`×3, `environment`×1, `waste`×1
12. [https://lionsbot.com/success-plan](https://lionsbot.com/success-plan) — `en`, 608 tokens, 3 env hits — keywords: `sustainability`×3
13. [https://lionsbot.com/our-bots](https://lionsbot.com/our-bots) — `en`, 372 tokens, 3 env hits — keywords: `sustainability`×3
14. [https://lionsbot.com/news](https://lionsbot.com/news) — `en`, 788 tokens, 3 env hits — keywords: `sustainability`×3
15. [https://lionsbot.com/r3-vac](https://lionsbot.com/r3-vac) — `en`, 684 tokens, 4 env hits — keywords: `sustainability`×3, `recharges`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 48
- `water` × 19
- `energy` × 6
- `carbon` × 2
- `sustainable` × 2
- `environment` × 2
- `recharges` × 2
- `waste` × 2
- `wasted` × 1
- `pollution` × 1
- `wastage` × 1
- `recyclable` × 1
- `environments` × 1
- `environmental` × 1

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
