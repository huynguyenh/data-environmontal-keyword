# Word Count Report: https://www.ovo.id

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 38,933
- **env_word_count:** 1
- **env_orientation_raw:** 0.00%

## Sources cited (pages crawled)

1. [https://ovo.id/](https://ovo.id/) — `id`, 205 tokens, 0 env hits
2. [https://ovo.id/about](https://ovo.id/about) — `id`, 124 tokens, 0 env hits
3. [https://ovo.id/features](https://ovo.id/features) — `id`, 171 tokens, 0 env hits
4. [https://ovo.id/kebijakan-privasi](https://ovo.id/kebijakan-privasi) — `en`, 11,864 tokens, 0 env hits
5. [https://ovo.id/deals/view/41777](https://ovo.id/deals/view/41777) — `id`, 429 tokens, 0 env hits
6. [https://ovo.id/news](https://ovo.id/news) — `id`, 301 tokens, 0 env hits
7. [https://ovo.id/gebuk-judol](https://ovo.id/gebuk-judol) — `id`, 1,733 tokens, 0 env hits
8. [https://ovo.id/merchant-registration-policy](https://ovo.id/merchant-registration-policy) — `en`, 3,093 tokens, 0 env hits
9. [https://ovo.id/information](https://ovo.id/information) — `id`, 1,010 tokens, 0 env hits
10. [https://ovo.id/partnership](https://ovo.id/partnership) — `en`, 798 tokens, 0 env hits
11. [https://ovo.id/deals/view/42230](https://ovo.id/deals/view/42230) — `id`, 424 tokens, 0 env hits
12. [https://ovo.id/deals/view/31318](https://ovo.id/deals/view/31318) — `id`, 409 tokens, 0 env hits
13. [https://ovo.id/deals](https://ovo.id/deals) — `id`, 18 tokens, 0 env hits
14. [https://ovo.id/howtotopup](https://ovo.id/howtotopup) — `id`, 2,990 tokens, 0 env hits
15. [https://ovo.id/merchanttermscondition](https://ovo.id/merchanttermscondition) — `en`, 15,364 tokens, 1 env hits — keywords: `natural`×1

## Env-word breakdown (matched, in original language)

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
