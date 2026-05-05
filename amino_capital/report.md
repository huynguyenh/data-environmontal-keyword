# Word Count Report: https://www.aminocapital.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 6,071
- **env_word_count:** 5
- **env_orientation_raw:** 0.08%

## Sources cited (pages crawled)

1. [https://aminocapital.com/](https://aminocapital.com/) — `en`, 1,444 tokens, 2 env hits — keywords: `climate`×2
2. [https://aminocapital.com/sillicon-valley-trend/gpt-5-2-debuts-as-model-capabilities-continue-to-intensify-competition-h200-approved-for-entry-into-china-with-limited-impact-the-united-states-seeks-to-set-the-tone-for-ai-through-unified-regulation](https://aminocapital.com/sillicon-valley-trend/gpt-5-2-debuts-as-model-capabilities-continue-to-intensify-competition-h200-approved-for-entry-into-china-with-limited-impact-the-united-states-seeks-to-set-the-tone-for-ai-through-unified-regulation) — `en`, 1,225 tokens, 0 env hits
3. [https://aminocapital.com/cn](https://aminocapital.com/cn) — `?`, 0 tokens, 0 env hits
4. [https://aminocapital.com/r2d2](https://aminocapital.com/r2d2) — `?`, 0 tokens, 0 env hits
5. [https://aminocapital.com/team](https://aminocapital.com/team) — `en`, 115 tokens, 0 env hits
6. [https://aminocapital.com/blog](https://aminocapital.com/blog) — `en`, 266 tokens, 0 env hits
7. [https://aminocapital.com/portfolio](https://aminocapital.com/portfolio) — `en`, 191 tokens, 0 env hits
8. [https://aminocapital.com/newsletters/ai-innovation-security-and-talent-shaping-global-technology-landscape](https://aminocapital.com/newsletters/ai-innovation-security-and-talent-shaping-global-technology-landscape) — `en`, 307 tokens, 0 env hits
9. [https://aminocapital.com/newsletters/ipo-momentum-ai-investment-strategies-and-product-adoption-accelerate](https://aminocapital.com/newsletters/ipo-momentum-ai-investment-strategies-and-product-adoption-accelerate) — `en`, 364 tokens, 0 env hits
10. [https://aminocapital.com/sillicon-valley-trend/in-2026-ai-moves-toward-product-implementation-ces-ai-realization-expo-apple-joins-hands-with-google](https://aminocapital.com/sillicon-valley-trend/in-2026-ai-moves-toward-product-implementation-ces-ai-realization-expo-apple-joins-hands-with-google) — `en`, 1,134 tokens, 2 env hits — keywords: `natural`×2
11. [https://aminocapital.com/newsletters/ai-investment-insights-product-breakthroughs-and-scaling-infrastructure-worldwide](https://aminocapital.com/newsletters/ai-investment-insights-product-breakthroughs-and-scaling-infrastructure-worldwide) — `en`, 364 tokens, 0 env hits
12. [https://aminocapital.com/newsletter-amino-capital](https://aminocapital.com/newsletter-amino-capital) — `en`, 135 tokens, 0 env hits
13. [https://aminocapital.com/untitled](https://aminocapital.com/untitled) — `en`, 1 tokens, 0 env hits
14. [https://aminocapital.com/biog/newsletters](https://aminocapital.com/biog/newsletters) — `en`, 151 tokens, 0 env hits
15. [https://aminocapital.com/newsletters/driving-ai-innovation-through-partnerships-deep-tech-and-global-momentum](https://aminocapital.com/newsletters/driving-ai-innovation-through-partnerships-deep-tech-and-global-momentum) — `en`, 374 tokens, 1 env hits — keywords: `energy`×1

## Env-word breakdown (matched, in original language)

- `climate` × 2
- `natural` × 2
- `energy` × 1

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
