# Word Count Report: https://www.avracap.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 47,993
- **env_word_count:** 16
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://avracap.com/](https://avracap.com/)

## Sources cited (pages crawled)

1. [https://avracap.com/](https://avracap.com/) — `en`, 14 tokens, 0 env hits
2. [https://avracap.com/about](https://avracap.com/about) — `en`, 105 tokens, 0 env hits
3. [https://avracap.com/avra-wiki](https://avracap.com/avra-wiki) — `en`, 4,758 tokens, 0 env hits
4. [https://avracap.com/session-insights/zip-and-clay-on-mission-strategy-and-metrics](https://avracap.com/session-insights/zip-and-clay-on-mission-strategy-and-metrics) — `en`, 10,701 tokens, 7 env hits — keywords: `energy`×2, `preserved`×1, `wasting`×1, `environment`×1, `waste`×1, `preserves`×1
5. [https://avracap.com/session-insights/whatnot-and-zip-on-mission-strategy-metrics](https://avracap.com/session-insights/whatnot-and-zip-on-mission-strategy-metrics) — `en`, 3,735 tokens, 1 env hits — keywords: `energy`×1
6. [https://avracap.com/session-insights/applied-intuition-and-brex-on-mission-strategy-and-metrics](https://avracap.com/session-insights/applied-intuition-and-brex-on-mission-strategy-and-metrics) — `en`, 3,961 tokens, 4 env hits — keywords: `environment`×2, `erode`×1, `energy`×1
7. [https://avracap.com/session-insights/athelas-and-zip-on-mission-strategy-and-metrics](https://avracap.com/session-insights/athelas-and-zip-on-mission-strategy-and-metrics) — `en`, 4,592 tokens, 1 env hits — keywords: `natural`×1
8. [https://avracap.com/session-insights/whatnot-segment-on-mission-strategy-and-metrics](https://avracap.com/session-insights/whatnot-segment-on-mission-strategy-and-metrics) — `en`, 4,871 tokens, 1 env hits — keywords: `wasting`×1
9. [https://avracap.com/avra-wiki/mission-strategy-and-metrics](https://avracap.com/avra-wiki/mission-strategy-and-metrics) — `en`, 6,554 tokens, 1 env hits — keywords: `erodes`×1
10. [https://avracap.com/session-insights/whatnot-and-zip-on-mission-strategy-metrics?highlight=Defining+Metrics+for+New+Bets](https://avracap.com/session-insights/whatnot-and-zip-on-mission-strategy-metrics?highlight=Defining+Metrics+for+New+Bets) — `en`, 3,735 tokens, 1 env hits — keywords: `energy`×1
11. [https://avracap.com/favorites](https://avracap.com/favorites) — `en`, 1,727 tokens, 0 env hits
12. [https://avracap.com/companies](https://avracap.com/companies) — `en`, 1,039 tokens, 0 env hits
13. [https://avracap.com/alumni-sessions](https://avracap.com/alumni-sessions) — `en`, 222 tokens, 0 env hits
14. [https://avracap.com/podcast-member](https://avracap.com/podcast-member) — `en`, 185 tokens, 0 env hits
15. [https://avracap.com/avra-directory](https://avracap.com/avra-directory) — `en`, 1,794 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 5
- `environment` × 3
- `wasting` × 2
- `preserved` × 1
- `waste` × 1
- `preserves` × 1
- `erode` × 1
- `natural` × 1
- `erodes` × 1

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
