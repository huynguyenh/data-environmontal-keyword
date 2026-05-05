# Word Count Report: https://www.datakrew.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,245
- **env_word_count:** 37
- **env_orientation_raw:** 0.36%

## Multi-language alternates declared by site

- `en` → [http://localhost:3000/home](http://localhost:3000/home)

## Sources cited (pages crawled)

1. [https://datakrew.com/](https://datakrew.com/) — `en`, 647 tokens, 5 env hits — keywords: `sustainable`×2, `environment`×1, `environments`×1, `wasted`×1
2. [https://datakrew.com/about-us](https://datakrew.com/about-us) — `en`, 830 tokens, 3 env hits — keywords: `water`×1, `energy`×1, `sustainable`×1
3. [https://datakrew.com/use-case/mixed-fleet-management](https://datakrew.com/use-case/mixed-fleet-management) — `en`, 790 tokens, 4 env hits — keywords: `energy`×2, `wasted`×1, `sustainable`×1
4. [https://datakrew.com/use-case/predictive-maintenance](https://datakrew.com/use-case/predictive-maintenance) — `en`, 697 tokens, 2 env hits — keywords: `wasted`×1, `sustainable`×1
5. [https://datakrew.com/use-case/ev-battery-intelligence](https://datakrew.com/use-case/ev-battery-intelligence) — `en`, 732 tokens, 2 env hits — keywords: `wasted`×1, `sustainable`×1
6. [https://datakrew.com/tech-stack/ai-solution/ask-ox](https://datakrew.com/tech-stack/ai-solution/ask-ox) — `en`, 683 tokens, 0 env hits
7. [https://datakrew.com/use-case/route-optimisation](https://datakrew.com/use-case/route-optimisation) — `en`, 704 tokens, 5 env hits — keywords: `energy`×3, `wasted`×1, `sustainable`×1
8. [https://datakrew.com/tech-stack/ai-solution/guardian-ai](https://datakrew.com/tech-stack/ai-solution/guardian-ai) — `en`, 726 tokens, 2 env hits — keywords: `energy`×1, `sustainable`×1
9. [https://datakrew.com/use-case/driver-behaviour](https://datakrew.com/use-case/driver-behaviour) — `en`, 721 tokens, 2 env hits — keywords: `wasted`×1, `sustainable`×1
10. [https://datakrew.com/use-case/charging-optimisation](https://datakrew.com/use-case/charging-optimisation) — `en`, 668 tokens, 3 env hits — keywords: `energy`×1, `wasted`×1, `sustainable`×1
11. [https://datakrew.com/industry/public-transport-schools](https://datakrew.com/industry/public-transport-schools) — `en`, 801 tokens, 0 env hits
12. [https://datakrew.com/resources/oem-compatibility](https://datakrew.com/resources/oem-compatibility) — `en`, 138 tokens, 0 env hits
13. [https://datakrew.com/tech-stack/software/oxred-myfleet](https://datakrew.com/tech-stack/software/oxred-myfleet) — `en`, 777 tokens, 2 env hits — keywords: `energy`×1, `sustainable`×1
14. [https://datakrew.com/tech-stack](https://datakrew.com/tech-stack) — `en`, 578 tokens, 2 env hits — keywords: `preserves`×1, `sustainable`×1
15. [https://datakrew.com/industry/construction-mining](https://datakrew.com/industry/construction-mining) — `en`, 753 tokens, 5 env hits — keywords: `environments`×4, `wasted`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 12
- `energy` × 9
- `wasted` × 8
- `environments` × 5
- `environment` × 1
- `water` × 1
- `preserves` × 1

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
