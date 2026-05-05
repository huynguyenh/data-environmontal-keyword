# Word Count Report: https://www.cic.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, nl, de, ja, pl (primary: `en`)
- **translated:** 0
- **total_word_count:** 16,255
- **env_word_count:** 34
- **env_orientation_raw:** 0.21%

## Multi-language alternates declared by site

- `en` → [https://cic.com/](https://cic.com/)
- `nl` → [https://cic.com/nl/](https://cic.com/nl/)
- `de` → [https://cic.com/de/](https://cic.com/de/)
- `ja` → [https://cic.com/ja/](https://cic.com/ja/)
- `pl` → [https://cic.com/pl/](https://cic.com/pl/)

## Sources cited (pages crawled)

1. [https://cic.com/](https://cic.com/) — `en`, 668 tokens, 3 env hits — keywords: `climate`×3
2. [https://cic.com/about](https://cic.com/about) — `en`, 1,226 tokens, 2 env hits — keywords: `environment`×1, `environments`×1
3. [https://cic.com/catalyst/about](https://cic.com/catalyst/about) — `en`, 1,601 tokens, 5 env hits — keywords: `sustainable`×2, `environments`×2, `energy`×1
4. [https://cic.com/nl/cohort-sociale-impact-massachusetts](https://cic.com/nl/cohort-sociale-impact-massachusetts) — `nl`, 2,174 tokens, 0 env hits
5. [https://cic.com/nl/cohort-sociale-impact-philadelphia](https://cic.com/nl/cohort-sociale-impact-philadelphia) — `nl`, 394 tokens, 0 env hits
6. [https://cic.com/nl/cohort-sociale-impact-st-louis](https://cic.com/nl/cohort-sociale-impact-st-louis) — `nl`, 2,483 tokens, 1 env hits — keywords: `sustainability`×1
7. [https://cic.com/programs/social-impact-cohort/massachusetts](https://cic.com/programs/social-impact-cohort/massachusetts) — `en`, 2,586 tokens, 14 env hits — keywords: `sustainable`×5, `climate`×2, `sustainability`×1, `water`×1, `pollution`×1, `waste`×1, `eco-friendly`×1, `natural`×1, `environment`×1
8. [https://cic.com/programs/social-impact-cohort/philadelphia](https://cic.com/programs/social-impact-cohort/philadelphia) — `en`, 1,001 tokens, 1 env hits — keywords: `environment`×1
9. [https://cic.com/programs/social-impact-cohort/st-louis](https://cic.com/programs/social-impact-cohort/st-louis) — `en`, 1,115 tokens, 1 env hits — keywords: `environment`×1
10. [https://cic.com/solutions/labs](https://cic.com/solutions/labs) — `en`, 614 tokens, 1 env hits — keywords: `waste`×1
11. [https://cic.com/solutions/consulting](https://cic.com/solutions/consulting) — `en`, 279 tokens, 1 env hits — keywords: `environments`×1
12. [https://cic.com/solutions/event-space](https://cic.com/solutions/event-space) — `en`, 132 tokens, 0 env hits
13. [https://cic.com/solutions/office-space](https://cic.com/solutions/office-space) — `en`, 353 tokens, 2 env hits — keywords: `environment`×2
14. [https://cic.com/providence/meeting-rooms](https://cic.com/providence/meeting-rooms) — `en`, 819 tokens, 0 env hits
15. [https://cic.com/partnerships](https://cic.com/partnerships) — `en`, 810 tokens, 3 env hits — keywords: `preserves`×2, `environments`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 7
- `environment` × 6
- `climate` × 5
- `environments` × 5
- `sustainability` × 2
- `waste` × 2
- `preserves` × 2
- `energy` × 1
- `water` × 1
- `pollution` × 1
- `eco-friendly` × 1
- `natural` × 1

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
