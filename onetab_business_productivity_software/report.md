# Word Count Report: https://www.onetab.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,911
- **env_word_count:** 7
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://onetab.ai/](https://onetab.ai/)

## Sources cited (pages crawled)

1. [https://onetab.ai/](https://onetab.ai/) — `en`, 492 tokens, 0 env hits
2. [https://onetab.ai/building-a-better-tomorrow-why-ethical-ai-development-matters](https://onetab.ai/building-a-better-tomorrow-why-ethical-ai-development-matters) — `en`, 598 tokens, 1 env hits — keywords: `natural`×1
3. [https://onetab.ai/industries/real-estate](https://onetab.ai/industries/real-estate) — `en`, 269 tokens, 0 env hits
4. [https://onetab.ai/solutions/marketing](https://onetab.ai/solutions/marketing) — `en`, 250 tokens, 0 env hits
5. [https://onetab.ai/features](https://onetab.ai/features) — `en`, 684 tokens, 2 env hits — keywords: `environments`×2
6. [https://onetab.ai/industries/insurance](https://onetab.ai/industries/insurance) — `en`, 241 tokens, 0 env hits
7. [https://onetab.ai/what-can-an-ai-agent-actually-do-real-use-cases-that-work](https://onetab.ai/what-can-an-ai-agent-actually-do-real-use-cases-that-work) — `en`, 825 tokens, 1 env hits — keywords: `environments`×1
8. [https://onetab.ai/industries/financial-audit](https://onetab.ai/industries/financial-audit) — `en`, 245 tokens, 0 env hits
9. [https://onetab.ai/solutions/customer-service](https://onetab.ai/solutions/customer-service) — `en`, 256 tokens, 0 env hits
10. [https://onetab.ai/industries/retail-analytics](https://onetab.ai/industries/retail-analytics) — `en`, 254 tokens, 1 env hits — keywords: `natural`×1
11. [https://onetab.ai/solutions/it](https://onetab.ai/solutions/it) — `en`, 249 tokens, 0 env hits
12. [https://onetab.ai/solutions/hr-staffing](https://onetab.ai/solutions/hr-staffing) — `en`, 1,035 tokens, 2 env hits — keywords: `natural`×2
13. [https://onetab.ai/solutions/sales](https://onetab.ai/solutions/sales) — `en`, 263 tokens, 0 env hits
14. [https://onetab.ai/prompt-library](https://onetab.ai/prompt-library) — `en`, 45 tokens, 0 env hits
15. [https://onetab.ai/download](https://onetab.ai/download) — `en`, 205 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 4
- `environments` × 3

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
