# Word Count Report: https://aureliaventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 14,241
- **env_word_count:** 19
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://aureliaventures.com/](https://aureliaventures.com/)

## Sources cited (pages crawled)

1. [https://aureliaventures.com/](https://aureliaventures.com/) — `en`, 1,373 tokens, 3 env hits — keywords: `waste`×2, `environment`×1
2. [https://aureliaventures.com/about](https://aureliaventures.com/about) — `en`, 443 tokens, 0 env hits
3. [https://aureliaventures.com/partners/microsoft](https://aureliaventures.com/partners/microsoft) — `en`, 622 tokens, 0 env hits
4. [https://aureliaventures.com/partners/loom](https://aureliaventures.com/partners/loom) — `en`, 462 tokens, 0 env hits
5. [https://aureliaventures.com/partners/mongodb](https://aureliaventures.com/partners/mongodb) — `en`, 477 tokens, 1 env hits — keywords: `environments`×1
6. [https://aureliaventures.com/people](https://aureliaventures.com/people) — `en`, 496 tokens, 0 env hits
7. [https://aureliaventures.com/partners/sendgrid](https://aureliaventures.com/partners/sendgrid) — `en`, 456 tokens, 0 env hits
8. [https://aureliaventures.com/program](https://aureliaventures.com/program) — `en`, 2,191 tokens, 4 env hits — keywords: `wasting`×1, `environment`×1, `waste`×1, `waters`×1
9. [https://aureliaventures.com/knowledge](https://aureliaventures.com/knowledge) — `en`, 505 tokens, 0 env hits
10. [https://aureliaventures.com/invest-in-a-fund](https://aureliaventures.com/invest-in-a-fund) — `en`, 1,373 tokens, 3 env hits — keywords: `waste`×2, `environment`×1
11. [https://aureliaventures.com/partners/hubspot](https://aureliaventures.com/partners/hubspot) — `en`, 625 tokens, 0 env hits
12. [https://aureliaventures.com/investment](https://aureliaventures.com/investment) — `en`, 364 tokens, 0 env hits
13. [https://aureliaventures.com/partners/mixpanel](https://aureliaventures.com/partners/mixpanel) — `en`, 472 tokens, 0 env hits
14. [https://aureliaventures.com/startup-accelerator-programs](https://aureliaventures.com/startup-accelerator-programs) — `en`, 2,191 tokens, 4 env hits — keywords: `wasting`×1, `environment`×1, `waste`×1, `waters`×1
15. [https://aureliaventures.com/programs](https://aureliaventures.com/programs) — `en`, 2,191 tokens, 4 env hits — keywords: `wasting`×1, `environment`×1, `waste`×1, `waters`×1

## Env-word breakdown (matched, in original language)

- `waste` × 7
- `environment` × 5
- `wasting` × 3
- `waters` × 3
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
