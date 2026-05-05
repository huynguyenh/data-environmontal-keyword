# Word Count Report: https://www.crane.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,056
- **env_word_count:** 24
- **env_orientation_raw:** 0.20%

## Multi-language alternates declared by site

- `en` → [https://crane.vc/](https://crane.vc/)

## Sources cited (pages crawled)

1. [https://crane.vc/](https://crane.vc/) — `en`, 219 tokens, 1 env hits — keywords: `natural`×1
2. [https://crane.vc/our-story](https://crane.vc/our-story) — `en`, 920 tokens, 0 env hits
3. [https://crane.vc/updates](https://crane.vc/updates) — `en`, 552 tokens, 0 env hits
4. [https://crane.vc/portfolio](https://crane.vc/portfolio) — `en`, 3,104 tokens, 15 env hits — keywords: `environments`×4, `waste`×2, `carbon`×2, `climate`×2, `recycling`×1, `sustainability`×1, `energy`×1, `natural`×1, `emissions`×1
5. [https://crane.vc/people](https://crane.vc/people) — `en`, 1,932 tokens, 0 env hits
6. [https://crane.vc/crane-leads-gables-series-a-not-just-a-product-a-movement](https://crane.vc/crane-leads-gables-series-a-not-just-a-product-a-movement) — `en`, 590 tokens, 0 env hits
7. [https://crane.vc/fill-in-the-blank-2025-enterprise-technology-survey-report](https://crane.vc/fill-in-the-blank-2025-enterprise-technology-survey-report) — `en`, 357 tokens, 1 env hits — keywords: `environments`×1
8. [https://crane.vc/enterprise-technology-survey-report-download](https://crane.vc/enterprise-technology-survey-report-download) — `en`, 7 tokens, 0 env hits
9. [https://crane.vc/enterprise-technology-survey-report](https://crane.vc/enterprise-technology-survey-report) — `en`, 7 tokens, 0 env hits
10. [https://crane.vc/the-future-of-data-infrastructure-and-our-investment-in-kurrent](https://crane.vc/the-future-of-data-infrastructure-and-our-investment-in-kurrent) — `en`, 598 tokens, 0 env hits
11. [https://crane.vc/identity-is-everything-welcoming-icite-to-the-crane-herd](https://crane.vc/identity-is-everything-welcoming-icite-to-the-crane-herd) — `en`, 524 tokens, 1 env hits — keywords: `environments`×1
12. [https://crane.vc/announcing-confighub-solving-infrastructures-configuration-crisis](https://crane.vc/announcing-confighub-solving-infrastructures-configuration-crisis) — `en`, 384 tokens, 1 env hits — keywords: `environments`×1
13. [https://crane.vc/welcoming-pyannoteai-speaker-intelligence-the-next-frontier-in-voice-ai](https://crane.vc/welcoming-pyannoteai-speaker-intelligence-the-next-frontier-in-voice-ai) — `en`, 895 tokens, 2 env hits — keywords: `natural`×1, `preserve`×1
14. [https://crane.vc/meet-ardent-your-data-engineering-team](https://crane.vc/meet-ardent-your-data-engineering-team) — `en`, 966 tokens, 0 env hits
15. [https://crane.vc/sre-ai-automating-the-devops-layer-for-enterprise-operating-systems](https://crane.vc/sre-ai-automating-the-devops-layer-for-enterprise-operating-systems) — `en`, 1,001 tokens, 3 env hits — keywords: `environments`×3

## Env-word breakdown (matched, in original language)

- `environments` × 10
- `natural` × 3
- `waste` × 2
- `carbon` × 2
- `climate` × 2
- `recycling` × 1
- `sustainability` × 1
- `energy` × 1
- `emissions` × 1
- `preserve` × 1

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
