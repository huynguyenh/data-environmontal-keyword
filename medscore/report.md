# Word Count Report: https://www.med.holdings

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,088
- **env_word_count:** 5
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://med.holdings/](https://med.holdings/)

## Sources cited (pages crawled)

1. [https://med.holdings/](https://med.holdings/) — `en`, 396 tokens, 1 env hits — keywords: `sustainability`×1
2. [https://med.holdings/about-us](https://med.holdings/about-us) — `en`, 232 tokens, 0 env hits
3. [https://med.holdings/sustainability](https://med.holdings/sustainability) — `en`, 48 tokens, 2 env hits — keywords: `sustainability`×1, `waste`×1
4. [https://med.holdings/post/scalable-impact-hope-to-indonesian-cancer-patients](https://med.holdings/post/scalable-impact-hope-to-indonesian-cancer-patients) — `en`, 244 tokens, 0 env hits
5. [https://med.holdings/products](https://med.holdings/products) — `en`, 182 tokens, 0 env hits
6. [https://med.holdings/investors](https://med.holdings/investors) — `en`, 213 tokens, 0 env hits
7. [https://med.holdings/post/redefining-copayment-for-real-world-care](https://med.holdings/post/redefining-copayment-for-real-world-care) — `en`, 385 tokens, 1 env hits — keywords: `environments`×1
8. [https://med.holdings/post/the-last-mile-specialist-and-access-co-architect](https://med.holdings/post/the-last-mile-specialist-and-access-co-architect) — `en`, 248 tokens, 0 env hits
9. [https://med.holdings/post/300-patient-growth-learnings-from-med-s-market-access-model](https://med.holdings/post/300-patient-growth-learnings-from-med-s-market-access-model) — `en`, 392 tokens, 0 env hits
10. [https://med.holdings/newsroom](https://med.holdings/newsroom) — `en`, 648 tokens, 0 env hits
11. [https://med.holdings/blog](https://med.holdings/blog) — `en`, 786 tokens, 0 env hits
12. [https://med.holdings/post/vietnam-ministry-of-health-approved-patient-access-program-across-the-country](https://med.holdings/post/vietnam-ministry-of-health-approved-patient-access-program-across-the-country) — `en`, 302 tokens, 0 env hits
13. [https://med.holdings/post/copy-of-vietnam-ministry-of-health-approved-patient-access-program-across-the-country](https://med.holdings/post/copy-of-vietnam-ministry-of-health-approved-patient-access-program-across-the-country) — `en`, 251 tokens, 0 env hits
14. [https://med.holdings/post/medscore-officially-expands-market-to-indonesia](https://med.holdings/post/medscore-officially-expands-market-to-indonesia) — `en`, 445 tokens, 0 env hits
15. [https://med.holdings/post/medscore-at-psmo-convention-2025-where-science-meets-humanity](https://med.holdings/post/medscore-at-psmo-convention-2025-where-science-meets-humanity) — `en`, 316 tokens, 1 env hits — keywords: `sustainable`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 2
- `waste` × 1
- `environments` × 1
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
