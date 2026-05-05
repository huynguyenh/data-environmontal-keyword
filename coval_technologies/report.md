# Word Count Report: https://www.covaltechnologies.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 41,050
- **env_word_count:** 249
- **env_orientation_raw:** 0.61%

## Multi-language alternates declared by site

- `en` → [https://covaltechnologies.com/](https://covaltechnologies.com/)

## Sources cited (pages crawled)

1. [https://covaltechnologies.com/](https://covaltechnologies.com/) — `en`, 3,723 tokens, 30 env hits — keywords: `natural`×14, `energy`×5, `sustainable`×3, `ecological`×3, `environmentally`×2, `waste`×2, `waterproof`×1
2. [https://covaltechnologies.com/about](https://covaltechnologies.com/about) — `en`, 2,837 tokens, 19 env hits — keywords: `natural`×13, `sustainability`×2, `environmental`×2, `sustainable`×1, `waste`×1
3. [https://covaltechnologies.com/sprayers](https://covaltechnologies.com/sprayers) — `en`, 3,174 tokens, 18 env hits — keywords: `natural`×13, `air`×5
4. [https://covaltechnologies.com/vinyl](https://covaltechnologies.com/vinyl) — `en`, 2,555 tokens, 14 env hits — keywords: `natural`×13, `preservation`×1
5. [https://covaltechnologies.com/utc](https://covaltechnologies.com/utc) — `en`, 2,615 tokens, 15 env hits — keywords: `natural`×13, `waste`×1, `environmental`×1
6. [https://covaltechnologies.com/polished-concrete-sealer](https://covaltechnologies.com/polished-concrete-sealer) — `en`, 2,610 tokens, 13 env hits — keywords: `natural`×13
7. [https://covaltechnologies.com/anti-graffiti](https://covaltechnologies.com/anti-graffiti) — `en`, 2,546 tokens, 14 env hits — keywords: `natural`×13, `waste`×1
8. [https://covaltechnologies.com/matting-agent](https://covaltechnologies.com/matting-agent) — `en`, 2,896 tokens, 14 env hits — keywords: `natural`×13, `environment`×1
9. [https://covaltechnologies.com/concrete](https://covaltechnologies.com/concrete) — `en`, 2,677 tokens, 13 env hits — keywords: `natural`×13
10. [https://covaltechnologies.com/metal](https://covaltechnologies.com/metal) — `en`, 2,661 tokens, 15 env hits — keywords: `natural`×13, `environments`×1, `water`×1
11. [https://covaltechnologies.com/stone](https://covaltechnologies.com/stone) — `en`, 2,606 tokens, 17 env hits — keywords: `natural`×16, `sustainable`×1
12. [https://covaltechnologies.com/map](https://covaltechnologies.com/map) — `en`, 2,379 tokens, 13 env hits — keywords: `natural`×13
13. [https://covaltechnologies.com/coval-sprayer-giveaway](https://covaltechnologies.com/coval-sprayer-giveaway) — `en`, 2,580 tokens, 13 env hits — keywords: `natural`×13
14. [https://covaltechnologies.com/news](https://covaltechnologies.com/news) — `en`, 2,605 tokens, 14 env hits — keywords: `natural`×13, `sustainable`×1
15. [https://covaltechnologies.com/natural-look-sealer](https://covaltechnologies.com/natural-look-sealer) — `en`, 2,586 tokens, 27 env hits — keywords: `natural`×22, `water`×2, `water-based`×1, `sustainable`×1, `waterproof`×1

## Env-word breakdown (matched, in original language)

- `natural` × 208
- `sustainable` × 7
- `energy` × 5
- `waste` × 5
- `air` × 5
- `ecological` × 3
- `environmental` × 3
- `water` × 3
- `waterproof` × 2
- `environmentally` × 2
- `sustainability` × 2
- `preservation` × 1
- `environment` × 1
- `environments` × 1
- `water-based` × 1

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
