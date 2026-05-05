# Word Count Report: https://www.sinovationventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,854
- **env_word_count:** 33
- **env_orientation_raw:** 0.42%

## Multi-language alternates declared by site

- `en` → [https://sinovationventures.com/](https://sinovationventures.com/)

## Sources cited (pages crawled)

1. [https://sinovationventures.com/](https://sinovationventures.com/) — `en`, 239 tokens, 0 env hits
2. [https://sinovationventures.com/esg](https://sinovationventures.com/esg) — `en`, 642 tokens, 5 env hits — keywords: `environmental`×3, `sustainable`×1, `environment`×1
3. [https://sinovationventures.com/service](https://sinovationventures.com/service) — `en`, 286 tokens, 0 env hits
4. [https://sinovationventures.com/team](https://sinovationventures.com/team) — `en`, 408 tokens, 0 env hits
5. [https://sinovationventures.com/investment](https://sinovationventures.com/investment) — `en`, 151 tokens, 0 env hits
6. [https://sinovationventures.com/news](https://sinovationventures.com/news) — `en`, 216 tokens, 1 env hits — keywords: `energy`×1
7. [https://sinovationventures.com/ai](https://sinovationventures.com/ai) — `en`, 347 tokens, 0 env hits
8. [https://sinovationventures.com/blog/chengrui-tech-secures-series-b-strategic-funding-speeds-up](https://sinovationventures.com/blog/chengrui-tech-secures-series-b-strategic-funding-speeds-up) — `en`, 371 tokens, 2 env hits — keywords: `energy`×2
9. [https://sinovationventures.com/_blog](https://sinovationventures.com/_blog) — `en`, 238 tokens, 0 env hits
10. [https://sinovationventures.com/blog/sinovation-ventures-early-stage-4paradigm-lists-on-hkex](https://sinovationventures.com/blog/sinovation-ventures-early-stage-4paradigm-lists-on-hkex) — `en`, 433 tokens, 0 env hits
11. [https://sinovationventures.com/blog/zvision-closed-a-series-c-funding-round-of-tens-of-millions-of-dollars](https://sinovationventures.com/blog/zvision-closed-a-series-c-funding-round-of-tens-of-millions-of-dollars) — `en`, 769 tokens, 0 env hits
12. [https://sinovationventures.com/blog/zhonglilists-on-sse-main-board-electric-forklift-market-eyes-new-opportunities](https://sinovationventures.com/blog/zhonglilists-on-sse-main-board-electric-forklift-market-eyes-new-opportunities) — `en`, 353 tokens, 0 env hits
13. [https://sinovationventures.com/blog/synerontech-secures-multi-million-dollar-pre-a-round-speeding-up-synthetic](https://sinovationventures.com/blog/synerontech-secures-multi-million-dollar-pre-a-round-speeding-up-synthetic) — `en`, 429 tokens, 0 env hits
14. [https://sinovationventures.com/blog/sewingtech-completes-its-angel-round-investment](https://sinovationventures.com/blog/sewingtech-completes-its-angel-round-investment) — `en`, 1,305 tokens, 1 env hits — keywords: `energy`×1
15. [https://sinovationventures.com/blog/photon-crystal-energy-raises-angel-round-funding-of-rmb-30-million](https://sinovationventures.com/blog/photon-crystal-energy-raises-angel-round-funding-of-rmb-30-million) — `en`, 1,667 tokens, 24 env hits — keywords: `energy`×14, `solar`×7, `carbon`×2, `environment`×1

## Env-word breakdown (matched, in original language)

- `energy` × 18
- `solar` × 7
- `environmental` × 3
- `environment` × 2
- `carbon` × 2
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
