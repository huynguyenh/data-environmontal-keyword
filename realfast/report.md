# Word Count Report: https://www.realfast.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,271
- **env_word_count:** 9
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://realfast.ai/](https://realfast.ai/)

## Sources cited (pages crawled)

1. [https://realfast.ai/](https://realfast.ai/) — `en`, 459 tokens, 1 env hits — keywords: `environment`×1
2. [https://realfast.ai/about](https://realfast.ai/about) — `en`, 486 tokens, 2 env hits — keywords: `energy`×1, `environment`×1
3. [https://realfast.ai/industries/retail-ecommerce-agents](https://realfast.ai/industries/retail-ecommerce-agents) — `en`, 234 tokens, 0 env hits
4. [https://realfast.ai/industries/real-estate-agents](https://realfast.ai/industries/real-estate-agents) — `en`, 193 tokens, 0 env hits
5. [https://realfast.ai/industries](https://realfast.ai/industries) — `en`, 131 tokens, 0 env hits
6. [https://realfast.ai/services](https://realfast.ai/services) — `en`, 543 tokens, 0 env hits
7. [https://realfast.ai/industries/professional-services-agents](https://realfast.ai/industries/professional-services-agents) — `en`, 427 tokens, 0 env hits
8. [https://realfast.ai/platform](https://realfast.ai/platform) — `en`, 479 tokens, 2 env hits — keywords: `environment`×1, `environments`×1
9. [https://realfast.ai/industries/healthcare-agents](https://realfast.ai/industries/healthcare-agents) — `en`, 219 tokens, 0 env hits
10. [https://realfast.ai/industries/financial-agents](https://realfast.ai/industries/financial-agents) — `en`, 407 tokens, 0 env hits
11. [https://realfast.ai/security](https://realfast.ai/security) — `en`, 1,564 tokens, 4 env hits — keywords: `environment`×3, `environments`×1
12. [https://realfast.ai/people](https://realfast.ai/people) — `en`, 700 tokens, 0 env hits
13. [https://realfast.ai/blog](https://realfast.ai/blog) — `en`, 212 tokens, 0 env hits
14. [https://realfast.ai/blog/what-happens-when-you-deploy-ai-agents-without-restructuring](https://realfast.ai/blog/what-happens-when-you-deploy-ai-agents-without-restructuring) — `en`, 927 tokens, 0 env hits
15. [https://realfast.ai/case-studies/tasc-outsourcing](https://realfast.ai/case-studies/tasc-outsourcing) — `en`, 290 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 6
- `environments` × 2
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
