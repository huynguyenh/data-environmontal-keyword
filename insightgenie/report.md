# Word Count Report: https://www.insightgenie.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,293
- **env_word_count:** 3
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://insightgenie.ai/](https://insightgenie.ai/)

## Sources cited (pages crawled)

1. [https://insightgenie.ai/](https://insightgenie.ai/) — `en`, 794 tokens, 0 env hits
2. [https://insightgenie.ai/tailored-solutions](https://insightgenie.ai/tailored-solutions) — `en`, 400 tokens, 0 env hits
3. [https://insightgenie.ai/who-we-are](https://insightgenie.ai/who-we-are) — `en`, 155 tokens, 0 env hits
4. [https://insightgenie.ai/dev-ekyc-and-fraud](https://insightgenie.ai/dev-ekyc-and-fraud) — `en`, 264 tokens, 0 env hits
5. [https://insightgenie.ai/customer-stories](https://insightgenie.ai/customer-stories) — `en`, 164 tokens, 0 env hits
6. [https://insightgenie.ai/dev-video](https://insightgenie.ai/dev-video) — `en`, 485 tokens, 0 env hits
7. [https://insightgenie.ai/banking-the-unbanked-using-ai-data-aggregators-and-insights](https://insightgenie.ai/banking-the-unbanked-using-ai-data-aggregators-and-insights) — `en`, 580 tokens, 0 env hits
8. [https://insightgenie.ai/finance](https://insightgenie.ai/finance) — `en`, 742 tokens, 0 env hits
9. [https://insightgenie.ai/transforming-hiring-and-reducing-churn-with-voice-analytics](https://insightgenie.ai/transforming-hiring-and-reducing-churn-with-voice-analytics) — `en`, 678 tokens, 2 env hits — keywords: `carbon`×1, `waterproofing`×1
10. [https://insightgenie.ai/newsroom](https://insightgenie.ai/newsroom) — `en`, 322 tokens, 0 env hits
11. [https://insightgenie.ai/dev-smes](https://insightgenie.ai/dev-smes) — `en`, 545 tokens, 0 env hits
12. [https://insightgenie.ai/pricing-plan](https://insightgenie.ai/pricing-plan) — `en`, 697 tokens, 0 env hits
13. [https://insightgenie.ai/our-team](https://insightgenie.ai/our-team) — `en`, 193 tokens, 1 env hits — keywords: `sustainable`×1
14. [https://insightgenie.ai/dev-individual](https://insightgenie.ai/dev-individual) — `en`, 736 tokens, 0 env hits
15. [https://insightgenie.ai/personalising-insurance-with-ai-driven-risk-assessment](https://insightgenie.ai/personalising-insurance-with-ai-driven-risk-assessment) — `en`, 538 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `carbon` × 1
- `waterproofing` × 1
- `sustainable` × 1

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
