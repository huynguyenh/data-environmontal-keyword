# Word Count Report: https://www.cuc-jpn.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ja
- **languages_available:** ja (primary: `ja`)
- **translated:** 0
- **total_word_count:** 4,321
- **env_word_count:** 64
- **env_orientation_raw:** 1.48%

## Multi-language alternates declared by site

- `ja` → [https://cuc-jpn.com/](https://cuc-jpn.com/)

## Sources cited (pages crawled)

1. [https://cuc-jpn.com/](https://cuc-jpn.com/) — `ja`, 577 tokens, 1 env hits — keywords: `sustainability`×1
2. [https://cuc-jpn.com/sustainability](https://cuc-jpn.com/sustainability) — `ja`, 50 tokens, 1 env hits — keywords: `sustainability`×1
3. [https://cuc-jpn.com/sustainability/management](https://cuc-jpn.com/sustainability/management) — `ja`, 40 tokens, 1 env hits — keywords: `sustainability`×1
4. [https://cuc-jpn.com/sustainability/materiality01_environment](https://cuc-jpn.com/sustainability/materiality01_environment) — `ja`, 74 tokens, 4 env hits — keywords: `environment`×2, `sustainability`×2
5. [https://cuc-jpn.com/sustainability/materiality02_wellbeing](https://cuc-jpn.com/sustainability/materiality02_wellbeing) — `ja`, 152 tokens, 0 env hits
6. [https://cuc-jpn.com/sustainability/materiality03_innovation](https://cuc-jpn.com/sustainability/materiality03_innovation) — `ja`, 88 tokens, 0 env hits
7. [https://cuc-jpn.com/sustainability/materiality04_safety](https://cuc-jpn.com/sustainability/materiality04_safety) — `ja`, 40 tokens, 0 env hits
8. [https://cuc-jpn.com/sustainability/materiality05_compliance](https://cuc-jpn.com/sustainability/materiality05_compliance) — `ja`, 21 tokens, 0 env hits
9. [https://cuc-jpn.com/sustainability/highlight](https://cuc-jpn.com/sustainability/highlight) — `ja`, 92 tokens, 1 env hits — keywords: `sustainability`×1
10. [https://cuc-jpn.com/sustainability/egs-data](https://cuc-jpn.com/sustainability/egs-data) — `ko`, 1,353 tokens, 0 env hits
11. [https://cuc-jpn.com/en/sustainability](https://cuc-jpn.com/en/sustainability) — `en`, 285 tokens, 15 env hits — keywords: `sustainability`×10, `sustainable`×2, `environmental`×2, `environmentally`×1
12. [https://cuc-jpn.com/en/sustainability/materiality01_environment](https://cuc-jpn.com/en/sustainability/materiality01_environment) — `en`, 269 tokens, 26 env hits — keywords: `environmentally`×6, `environment`×4, `sustainable`×4, `emissions`×3, `energy`×2, `environmental`×2, `sustainability`×2, `natural`×1, `waste`×1, `climate`×1
13. [https://cuc-jpn.com/en/sustainability/materiality02_wellbeing](https://cuc-jpn.com/en/sustainability/materiality02_wellbeing) — `mixed`, 601 tokens, 2 env hits — keywords: `environmentally`×1, `sustainable`×1
14. [https://cuc-jpn.com/en/sustainability/materiality03_innovation](https://cuc-jpn.com/en/sustainability/materiality03_innovation) — `en`, 326 tokens, 7 env hits — keywords: `sustainable`×6, `environmentally`×1
15. [https://cuc-jpn.com/en/sustainability/materiality04_safety](https://cuc-jpn.com/en/sustainability/materiality04_safety) — `en`, 353 tokens, 6 env hits — keywords: `sustainable`×3, `natural`×1, `water-related`×1, `environmentally`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 18
- `sustainable` × 16
- `environmentally` × 10
- `environment` × 6
- `environmental` × 4
- `emissions` × 3
- `natural` × 2
- `energy` × 2
- `waste` × 1
- `climate` × 1
- `water-related` × 1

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
