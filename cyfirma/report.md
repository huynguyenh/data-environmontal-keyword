# Word Count Report: https://www.cyfirma.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, ja (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,954
- **env_word_count:** 16
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://www.cyfirma.com/](https://www.cyfirma.com/)
- `ja` → [https://www.cyfirma.com/jp/](https://www.cyfirma.com/jp/)

## Sources cited (pages crawled)

1. [https://cyfirma.com/](https://cyfirma.com/) — `en`, 1,717 tokens, 1 env hits — keywords: `environment`×1
2. [https://cyfirma.com/blogs/a-new-world-order-in-the-making-observations-on-the-latest-geopolitical-development-and-the-impact-on-cybersecurity](https://cyfirma.com/blogs/a-new-world-order-in-the-making-observations-on-the-latest-geopolitical-development-and-the-impact-on-cybersecurity) — `en`, 1,725 tokens, 2 env hits — keywords: `solarwinds`×1, `solarwinds-hack-explained-everything-you-need-to-know`×1
3. [https://cyfirma.com/about-us](https://cyfirma.com/about-us) — `en`, 156 tokens, 0 env hits
4. [https://cyfirma.com/research/breaking-the-barrier-the-impact-of-unauthorized-access-to-powerful-ai-language-models-like-chatgpt](https://cyfirma.com/research/breaking-the-barrier-the-impact-of-unauthorized-access-to-powerful-ai-language-models-like-chatgpt) — `en`, 1,148 tokens, 1 env hits — keywords: `natural`×1
5. [https://cyfirma.com/research/mission2025-recent-trends-report-31-05-2021](https://cyfirma.com/research/mission2025-recent-trends-report-31-05-2021) — `en`, 2,179 tokens, 6 env hits — keywords: `energy`×3, `environment`×2, `environmental`×1
6. [https://cyfirma.com/research/unveiling-deltaboys-interview-about-their-past-and-motivation](https://cyfirma.com/research/unveiling-deltaboys-interview-about-their-past-and-motivation) — `en`, 1,374 tokens, 1 env hits — keywords: `natural`×1
7. [https://cyfirma.com/research/mini-cyber-conflict-leaving-impact-on-small-businesses-and-governments-sector](https://cyfirma.com/research/mini-cyber-conflict-leaving-impact-on-small-businesses-and-governments-sector) — `en`, 1,602 tokens, 0 env hits
8. [https://cyfirma.com/research/lumma-stealer-tactics-impact-and-defense-strategies](https://cyfirma.com/research/lumma-stealer-tactics-impact-and-defense-strategies) — `en`, 2,716 tokens, 4 env hits — keywords: `environment`×4
9. [https://cyfirma.com/research/apt-profile-mission2025](https://cyfirma.com/research/apt-profile-mission2025) — `en`, 1,156 tokens, 1 env hits — keywords: `environments`×1
10. [https://cyfirma.com/values](https://cyfirma.com/values) — `en`, 71 tokens, 0 env hits
11. [https://cyfirma.com/values/multi-layered-intelligence](https://cyfirma.com/values/multi-layered-intelligence) — `en`, 24 tokens, 0 env hits
12. [https://cyfirma.com/values/cyber-awareness-culture](https://cyfirma.com/values/cyber-awareness-culture) — `en`, 25 tokens, 0 env hits
13. [https://cyfirma.com/values/quality](https://cyfirma.com/values/quality) — `en`, 22 tokens, 0 env hits
14. [https://cyfirma.com/values/contextual](https://cyfirma.com/values/contextual) — `en`, 23 tokens, 0 env hits
15. [https://cyfirma.com/values/quality-intelligence](https://cyfirma.com/values/quality-intelligence) — `en`, 16 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 7
- `energy` × 3
- `natural` × 2
- `solarwinds` × 1
- `solarwinds-hack-explained-everything-you-need-to-know` × 1
- `environmental` × 1
- `environments` × 1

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
