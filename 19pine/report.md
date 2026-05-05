# Word Count Report: https://www.19pine.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, es, fr, ja, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,393
- **env_word_count:** 2
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://www.19pine.ai/](https://www.19pine.ai/)
- `es` → [https://www.19pine.ai/es](https://www.19pine.ai/es)
- `fr` → [https://www.19pine.ai/fr](https://www.19pine.ai/fr)
- `ja` → [https://www.19pine.ai/ja](https://www.19pine.ai/ja)
- `zh` → [https://www.19pine.ai/zh](https://www.19pine.ai/zh)

## Sources cited (pages crawled)

1. [https://19pine.ai/](https://19pine.ai/) — `en`, 439 tokens, 0 env hits
2. [https://19pine.ai/about-us](https://19pine.ai/about-us) — `en`, 493 tokens, 0 env hits
3. [https://19pine.ai/es/about-us](https://19pine.ai/es/about-us) — `es`, 532 tokens, 0 env hits
4. [https://19pine.ai/fr/about-us](https://19pine.ai/fr/about-us) — `fr`, 581 tokens, 0 env hits
5. [https://19pine.ai/ja/about-us](https://19pine.ai/ja/about-us) — `ja`, 44 tokens, 0 env hits
6. [https://19pine.ai/zh/about-us](https://19pine.ai/zh/about-us) — `en`, 248 tokens, 0 env hits
7. [https://19pine.ai/customer-service](https://19pine.ai/customer-service) — `en`, 107 tokens, 0 env hits
8. [https://19pine.ai/trust-center](https://19pine.ai/trust-center) — `en`, 473 tokens, 0 env hits
9. [https://19pine.ai/zh](https://19pine.ai/zh) — `zh-cn`, 40 tokens, 0 env hits
10. [https://19pine.ai/dispute-parking-ticket](https://19pine.ai/dispute-parking-ticket) — `en`, 1,322 tokens, 0 env hits
11. [https://19pine.ai/bill-calculator](https://19pine.ai/bill-calculator) — `en`, 99 tokens, 0 env hits
12. [https://19pine.ai/cancel-subscription](https://19pine.ai/cancel-subscription) — `en`, 847 tokens, 1 env hits — keywords: `wasting`×1
13. [https://19pine.ai/why-pine](https://19pine.ai/why-pine) — `en`, 387 tokens, 1 env hits — keywords: `wastes`×1
14. [https://19pine.ai/compensation-and-refunds](https://19pine.ai/compensation-and-refunds) — `en`, 294 tokens, 0 env hits
15. [https://19pine.ai/send-a-message](https://19pine.ai/send-a-message) — `en`, 487 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `wasting` × 1
- `wastes` × 1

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
