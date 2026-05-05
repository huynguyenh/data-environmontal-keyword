# Word Count Report: https://www.watchtowr.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,834
- **env_word_count:** 15
- **env_orientation_raw:** 0.26%

## Multi-language alternates declared by site

- `en` → [https://watchtowr.com/](https://watchtowr.com/)

## Sources cited (pages crawled)

1. [https://watchtowr.com/](https://watchtowr.com/) — `en`, 851 tokens, 0 env hits
2. [https://watchtowr.com/about-us](https://watchtowr.com/about-us) — `en`, 149 tokens, 0 env hits
3. [https://watchtowr.com/use-cases/mergers-acquisitions](https://watchtowr.com/use-cases/mergers-acquisitions) — `en`, 384 tokens, 1 env hits — keywords: `environments`×1
4. [https://watchtowr.com/platform/attack-surface-visibility](https://watchtowr.com/platform/attack-surface-visibility) — `en`, 567 tokens, 3 env hits — keywords: `environments`×3
5. [https://watchtowr.com/use-cases/incident-response](https://watchtowr.com/use-cases/incident-response) — `en`, 422 tokens, 0 env hits
6. [https://watchtowr.com/use-cases/rapid-reaction](https://watchtowr.com/use-cases/rapid-reaction) — `en`, 426 tokens, 0 env hits
7. [https://watchtowr.com/use-cases](https://watchtowr.com/use-cases) — `en`, 153 tokens, 1 env hits — keywords: `environment`×1
8. [https://watchtowr.com/platform/watchtowr-intel](https://watchtowr.com/platform/watchtowr-intel) — `en`, 535 tokens, 1 env hits — keywords: `environments`×1
9. [https://watchtowr.com/platform/integrations](https://watchtowr.com/platform/integrations) — `en`, 93 tokens, 0 env hits
10. [https://watchtowr.com/platform/active-defense](https://watchtowr.com/platform/active-defense) — `en`, 453 tokens, 2 env hits — keywords: `sustainable`×2
11. [https://watchtowr.com/platform](https://watchtowr.com/platform) — `en`, 619 tokens, 4 env hits — keywords: `environments`×3, `sustainable`×1
12. [https://watchtowr.com/company](https://watchtowr.com/company) — `en`, 149 tokens, 0 env hits
13. [https://watchtowr.com/platform/rapid-reaction](https://watchtowr.com/platform/rapid-reaction) — `en`, 437 tokens, 1 env hits — keywords: `environments`×1
14. [https://watchtowr.com/platform/continuous-security-testing](https://watchtowr.com/platform/continuous-security-testing) — `en`, 394 tokens, 2 env hits — keywords: `environment`×1, `environments`×1
15. [https://watchtowr.com/unauthorized-activity-report](https://watchtowr.com/unauthorized-activity-report) — `en`, 202 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 10
- `sustainable` × 3
- `environment` × 2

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
