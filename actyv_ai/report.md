# Word Count Report: https://www.actyv.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 15,110
- **env_word_count:** 27
- **env_orientation_raw:** 0.18%

## Multi-language alternates declared by site

- `en` → [https://actyv.ai/](https://actyv.ai/)

## Sources cited (pages crawled)

1. [https://actyv.ai/](https://actyv.ai/) — `en`, 553 tokens, 2 env hits — keywords: `environments`×1, `waste`×1
2. [https://actyv.ai/about-us](https://actyv.ai/about-us) — `en`, 473 tokens, 1 env hits — keywords: `environments`×1
3. [https://actyv.ai/technology-optimization](https://actyv.ai/technology-optimization) — `en`, 672 tokens, 2 env hits — keywords: `waste`×2
4. [https://actyv.ai/agentic-ai-capabilities](https://actyv.ai/agentic-ai-capabilities) — `en`, 655 tokens, 2 env hits — keywords: `environment`×1, `waste`×1
5. [https://actyv.ai/index](https://actyv.ai/index) — `en`, 553 tokens, 2 env hits — keywords: `environments`×1, `waste`×1
6. [https://actyv.ai/order-management](https://actyv.ai/order-management) — `en`, 1,561 tokens, 2 env hits — keywords: `environments`×1, `environment`×1
7. [https://actyv.ai/supply-chain](https://actyv.ai/supply-chain) — `en`, 1,490 tokens, 3 env hits — keywords: `environments`×2, `environment`×1
8. [https://actyv.ai/it](https://actyv.ai/it) — `en`, 1,548 tokens, 2 env hits — keywords: `environments`×1, `environment`×1
9. [https://actyv.ai/ai-maturity-assessment](https://actyv.ai/ai-maturity-assessment) — `en`, 704 tokens, 2 env hits — keywords: `waste`×2
10. [https://actyv.ai/workforce-optimization](https://actyv.ai/workforce-optimization) — `en`, 670 tokens, 0 env hits
11. [https://actyv.ai/finance-accounting](https://actyv.ai/finance-accounting) — `en`, 1,491 tokens, 2 env hits — keywords: `environments`×1, `environment`×1
12. [https://actyv.ai/ipo](https://actyv.ai/ipo) — `en`, 1,598 tokens, 2 env hits — keywords: `environments`×1, `environment`×1
13. [https://actyv.ai/banking](https://actyv.ai/banking) — `en`, 1,545 tokens, 3 env hits — keywords: `environments`×2, `environment`×1
14. [https://actyv.ai/hr](https://actyv.ai/hr) — `en`, 1,456 tokens, 2 env hits — keywords: `environments`×1, `environment`×1
15. [https://actyv.ai/insights](https://actyv.ai/insights) — `en`, 141 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 12
- `environment` × 8
- `waste` × 7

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
