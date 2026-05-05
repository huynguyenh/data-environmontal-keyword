# Word Count Report: https://www.founderpartners.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,039
- **env_word_count:** 6
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://founderpartners.co/](https://founderpartners.co/)

## Sources cited (pages crawled)

1. [https://founderpartners.co/](https://founderpartners.co/) — `en`, 819 tokens, 0 env hits
2. [https://founderpartners.co/how-a-buyer-values-your-company](https://founderpartners.co/how-a-buyer-values-your-company) — `en`, 2,682 tokens, 0 env hits
3. [https://founderpartners.co/our-approach](https://founderpartners.co/our-approach) — `en`, 487 tokens, 0 env hits
4. [https://founderpartners.co/building-companies](https://founderpartners.co/building-companies) — `en`, 262 tokens, 0 env hits
5. [https://founderpartners.co/articles](https://founderpartners.co/articles) — `en`, 949 tokens, 0 env hits
6. [https://founderpartners.co/exit-stories](https://founderpartners.co/exit-stories) — `en`, 300 tokens, 1 env hits — keywords: `waters`×1
7. [https://founderpartners.co/testimonials](https://founderpartners.co/testimonials) — `en`, 774 tokens, 0 env hits
8. [https://founderpartners.co/team](https://founderpartners.co/team) — `en`, 595 tokens, 0 env hits
9. [https://founderpartners.co/track-record](https://founderpartners.co/track-record) — `en`, 323 tokens, 1 env hits — keywords: `environment`×1
10. [https://founderpartners.co/companies](https://founderpartners.co/companies) — `en`, 332 tokens, 0 env hits
11. [https://founderpartners.co/selling-companies](https://founderpartners.co/selling-companies) — `en`, 308 tokens, 0 env hits
12. [https://founderpartners.co/cleanshelf-building-a-big-saas-company](https://founderpartners.co/cleanshelf-building-a-big-saas-company) — `en`, 458 tokens, 0 env hits
13. [https://founderpartners.co/the-founderpartners-approach](https://founderpartners.co/the-founderpartners-approach) — `en`, 1,356 tokens, 4 env hits — keywords: `environment`×2, `energy`×1, `sustainable`×1
14. [https://founderpartners.co/items/this-is-a-title-03](https://founderpartners.co/items/this-is-a-title-03) — `en`, 197 tokens, 0 env hits
15. [https://founderpartners.co/items/this-is-a-title-02](https://founderpartners.co/items/this-is-a-title-02) — `en`, 197 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `waters` × 1
- `energy` × 1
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
