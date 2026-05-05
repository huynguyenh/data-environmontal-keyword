# Word Count Report: https://www.airboxr.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 16,027
- **env_word_count:** 31
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `en` → [https://airboxr.com/](https://airboxr.com/)

## Sources cited (pages crawled)

1. [https://airboxr.com/](https://airboxr.com/) — `en`, 1,243 tokens, 0 env hits
2. [https://airboxr.com/calculators/tariff-impact](https://airboxr.com/calculators/tariff-impact) — `en`, 269 tokens, 0 env hits
3. [https://airboxr.com/calculators/tariff-impact/schedule](https://airboxr.com/calculators/tariff-impact/schedule) — `en`, 61 tokens, 0 env hits
4. [https://airboxr.com/post/how-e-commerce-brands-can-optimize-marketing-and-operations-for-sustainable-growth](https://airboxr.com/post/how-e-commerce-brands-can-optimize-marketing-and-operations-for-sustainable-growth) — `en`, 2,492 tokens, 21 env hits — keywords: `sustainable`×18, `wasting`×1, `waste`×1, `sustainability`×1
5. [https://airboxr.com/post/rothy-s-how-a-billion-dollar-sustainable-shoe-company-uses-data-to-guide-growth](https://airboxr.com/post/rothy-s-how-a-billion-dollar-sustainable-shoe-company-uses-data-to-guide-growth) — `en`, 1,459 tokens, 9 env hits — keywords: `sustainable`×3, `eco-friendly`×2, `recycled`×1, `sustainability`×1, `environmentally-conscious`×1, `recycle`×1
6. [https://airboxr.com/solutions/agency](https://airboxr.com/solutions/agency) — `en`, 403 tokens, 0 env hits
7. [https://airboxr.com/platform](https://airboxr.com/platform) — `en`, 1,815 tokens, 0 env hits
8. [https://airboxr.com/platform/murphy-ai](https://airboxr.com/platform/murphy-ai) — `en`, 1,547 tokens, 0 env hits
9. [https://airboxr.com/hops](https://airboxr.com/hops) — `en`, 4,045 tokens, 0 env hits
10. [https://airboxr.com/calculators/brand-valuation](https://airboxr.com/calculators/brand-valuation) — `en`, 250 tokens, 0 env hits
11. [https://airboxr.com/clients](https://airboxr.com/clients) — `en`, 1,019 tokens, 1 env hits — keywords: `air`×1
12. [https://airboxr.com/resource/inventory-forecasting](https://airboxr.com/resource/inventory-forecasting) — `en`, 70 tokens, 0 env hits
13. [https://airboxr.com/calculators/unit-economics](https://airboxr.com/calculators/unit-economics) — `en`, 123 tokens, 0 env hits
14. [https://airboxr.com/post](https://airboxr.com/post) — `en`, 1,143 tokens, 0 env hits
15. [https://airboxr.com/whitepapers/data-study](https://airboxr.com/whitepapers/data-study) — `en`, 88 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 21
- `sustainability` × 2
- `eco-friendly` × 2
- `wasting` × 1
- `waste` × 1
- `recycled` × 1
- `environmentally-conscious` × 1
- `recycle` × 1
- `air` × 1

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
