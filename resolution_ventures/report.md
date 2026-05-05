# Word Count Report: https://www.resolution.ventures

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,747
- **env_word_count:** 4
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://resolution.ventures/](https://resolution.ventures/)

## Sources cited (pages crawled)

1. [https://resolution.ventures/](https://resolution.ventures/) — `en`, 200 tokens, 0 env hits
2. [https://resolution.ventures/news](https://resolution.ventures/news) — `en`, 321 tokens, 0 env hits
3. [https://resolution.ventures/portfolio](https://resolution.ventures/portfolio) — `en`, 248 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://resolution.ventures/attribution](https://resolution.ventures/attribution) — `en`, 85 tokens, 0 env hits
5. [https://resolution.ventures/our-team](https://resolution.ventures/our-team) — `en`, 852 tokens, 0 env hits
6. [https://resolution.ventures/homepage](https://resolution.ventures/homepage) — `en`, 200 tokens, 0 env hits
7. [https://resolution.ventures/stemly-raises-usd2-5m-from-leading-investors-in-sea](https://resolution.ventures/stemly-raises-usd2-5m-from-leading-investors-in-sea) — `en`, 243 tokens, 0 env hits
8. [https://resolution.ventures/oraan-raises-usd3m-to-increase-financial-inclusion-among-pakistani-women](https://resolution.ventures/oraan-raises-usd3m-to-increase-financial-inclusion-among-pakistani-women) — `en`, 516 tokens, 0 env hits
9. [https://resolution.ventures/gimo-raises-usd1-9m-to-help-workers-in-vietnam-get-faster-access-to-wages](https://resolution.ventures/gimo-raises-usd1-9m-to-help-workers-in-vietnam-get-faster-access-to-wages) — `en`, 483 tokens, 0 env hits
10. [https://resolution.ventures/dropee-raises-usd7m](https://resolution.ventures/dropee-raises-usd7m) — `en`, 423 tokens, 0 env hits
11. [https://resolution.ventures/ipid-raises-usd3-3-million-to-create-a-new-standard-for-international-payments](https://resolution.ventures/ipid-raises-usd3-3-million-to-create-a-new-standard-for-international-payments) — `en`, 563 tokens, 0 env hits
12. [https://resolution.ventures/mayar-closes-funding-round-to-expedite-the-digitalization-of-payments-processes-for-msmes-in-indonesia](https://resolution.ventures/mayar-closes-funding-round-to-expedite-the-digitalization-of-payments-processes-for-msmes-in-indonesia) — `en`, 459 tokens, 0 env hits
13. [https://resolution.ventures/pasarmikro-raises-usd2-5-million](https://resolution.ventures/pasarmikro-raises-usd2-5-million) — `en`, 610 tokens, 1 env hits — keywords: `sustainable`×1
14. [https://resolution.ventures/stag-raises-initial-seed-funding-to-bring-financial-education-and-inclusion-to-millions-of-vietnamese](https://resolution.ventures/stag-raises-initial-seed-funding-to-bring-financial-education-and-inclusion-to-millions-of-vietnamese) — `en`, 326 tokens, 1 env hits — keywords: `sustainable`×1
15. [https://resolution.ventures/glider-raises-seed-round-to-advance-payment-communications-for-enterprises](https://resolution.ventures/glider-raises-seed-round-to-advance-payment-communications-for-enterprises) — `en`, 218 tokens, 1 env hits — keywords: `natural`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 3
- `natural` × 1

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
