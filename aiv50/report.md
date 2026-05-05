# Word Count Report: https://www.aiv50.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,152
- **env_word_count:** 18
- **env_orientation_raw:** 0.20%

## Multi-language alternates declared by site

- `en` → [https://aiv50.com/](https://aiv50.com/)

## Sources cited (pages crawled)

1. [https://aiv50.com/](https://aiv50.com/) — `en`, 509 tokens, 3 env hits — keywords: `sustainable`×2, `natural`×1
2. [https://aiv50.com/about-us](https://aiv50.com/about-us) — `en`, 138 tokens, 3 env hits — keywords: `sustainable`×2, `sustainability`×1
3. [https://aiv50.com/2022/07/the-eu-ai-act-will-have-global-impact-but-a-limited-brussels-effect](https://aiv50.com/2022/07/the-eu-ai-act-will-have-global-impact-but-a-limited-brussels-effect) — `en`, 4,103 tokens, 0 env hits
4. [https://aiv50.com/2022/08/gender-diversification-strategy-brings-positive-impact-to-ai-venture-group](https://aiv50.com/2022/08/gender-diversification-strategy-brings-positive-impact-to-ai-venture-group) — `en`, 1,604 tokens, 5 env hits — keywords: `sustainable`×3, `environmental`×1, `sustainability`×1
5. [https://aiv50.com/2022/07/leapfrog-ai-adoption-for-immediate-impact](https://aiv50.com/2022/07/leapfrog-ai-adoption-for-immediate-impact) — `en`, 269 tokens, 0 env hits
6. [https://aiv50.com/learning-impact-for-trainees](https://aiv50.com/learning-impact-for-trainees) — `en`, 43 tokens, 0 env hits
7. [https://aiv50.com/learning-impact-for-employees](https://aiv50.com/learning-impact-for-employees) — `en`, 30 tokens, 0 env hits
8. [https://aiv50.com/impact-assessment-using-ai-neural-network-imann](https://aiv50.com/impact-assessment-using-ai-neural-network-imann) — `en`, 35 tokens, 0 env hits
9. [https://aiv50.com/our-portfolio](https://aiv50.com/our-portfolio) — `en`, 1,183 tokens, 5 env hits — keywords: `climate`×2, `waters`×1, `preserve`×1, `carbon`×1
10. [https://aiv50.com/value-add](https://aiv50.com/value-add) — `en`, 103 tokens, 0 env hits
11. [https://aiv50.com/insights](https://aiv50.com/insights) — `en`, 577 tokens, 2 env hits — keywords: `carbon`×1, `climate`×1
12. [https://aiv50.com/aiv50-merger-checklist](https://aiv50.com/aiv50-merger-checklist) — `en`, 25 tokens, 0 env hits
13. [https://aiv50.com/our-story](https://aiv50.com/our-story) — `en`, 156 tokens, 0 env hits
14. [https://aiv50.com/centre-advisors](https://aiv50.com/centre-advisors) — `en`, 40 tokens, 0 env hits
15. [https://aiv50.com/announcements](https://aiv50.com/announcements) — `en`, 337 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 7
- `climate` × 3
- `sustainability` × 2
- `carbon` × 2
- `natural` × 1
- `environmental` × 1
- `waters` × 1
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
