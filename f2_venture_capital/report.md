# Word Count Report: https://www.f2vc.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,414
- **env_word_count:** 2
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://f2vc.com/](https://f2vc.com/)

## Sources cited (pages crawled)

1. [https://f2vc.com/](https://f2vc.com/) — `en`, 395 tokens, 0 env hits
2. [https://f2vc.com/insights](https://f2vc.com/insights) — `en`, 1,613 tokens, 0 env hits
3. [https://f2vc.com/our-ethos](https://f2vc.com/our-ethos) — `en`, 236 tokens, 1 env hits — keywords: `waters`×1
4. [https://f2vc.com/companies](https://f2vc.com/companies) — `en`, 1,006 tokens, 1 env hits — keywords: `energy`×1
5. [https://f2vc.com/team](https://f2vc.com/team) — `en`, 93 tokens, 0 env hits
6. [https://f2vc.com/operators](https://f2vc.com/operators) — `en`, 1,284 tokens, 0 env hits
7. [https://f2vc.com/events/agm-2025-rsvp](https://f2vc.com/events/agm-2025-rsvp) — `en`, 267 tokens, 0 env hits
8. [https://f2vc.com/events/f2-vc-agm-2026](https://f2vc.com/events/f2-vc-agm-2026) — `en`, 114 tokens, 0 env hits
9. [https://f2vc.com/delete-later](https://f2vc.com/delete-later) — `it`, 5 tokens, 0 env hits
10. [https://f2vc.com/insights/why-f2-vc-invested-in-lema-ai](https://f2vc.com/insights/why-f2-vc-invested-in-lema-ai) — `en`, 59 tokens, 0 env hits
11. [https://f2vc.com/insights/why-we-invested-in-doti](https://f2vc.com/insights/why-we-invested-in-doti) — `en`, 57 tokens, 0 env hits
12. [https://f2vc.com/faq](https://f2vc.com/faq) — `en`, 817 tokens, 0 env hits
13. [https://f2vc.com/insights/israels-early-stage-investors-on-2024-takeaways-expectations-for-2025](https://f2vc.com/insights/israels-early-stage-investors-on-2024-takeaways-expectations-for-2025) — `en`, 63 tokens, 0 env hits
14. [https://f2vc.com/insights/kady-srinivasan-on-the-underlying-frameworks-of-successful-marketing](https://f2vc.com/insights/kady-srinivasan-on-the-underlying-frameworks-of-successful-marketing) — `en`, 63 tokens, 0 env hits
15. [https://f2vc.com/team/barak-rabinowitz](https://f2vc.com/team/barak-rabinowitz) — `en`, 342 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waters` × 1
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
