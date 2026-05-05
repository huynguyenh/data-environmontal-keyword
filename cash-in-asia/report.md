# Word Count Report: https://www.cashinasia.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,706
- **env_word_count:** 10
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `en` → [https://cashinasia.com/sg](https://cashinasia.com/sg)

## Sources cited (pages crawled)

1. [https://cashinasia.com/sg](https://cashinasia.com/sg) — `en`, 591 tokens, 3 env hits — keywords: `sustainable`×2, `environment`×1
2. [https://cashinasia.com/sg/about-us](https://cashinasia.com/sg/about-us) — `en`, 172 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://cashinasia.com/sg/blog](https://cashinasia.com/sg/blog) — `en`, 2 tokens, 0 env hits
4. [https://cashinasia.com/sg/refer](https://cashinasia.com/sg/refer) — `en`, 17 tokens, 0 env hits
5. [https://cashinasia.com/sg/working-capital-loan](https://cashinasia.com/sg/working-capital-loan) — `en`, 205 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://cashinasia.com/business-loan](https://cashinasia.com/business-loan) — `en`, 716 tokens, 2 env hits — keywords: `sustainable`×1, `environment`×1
7. [https://cashinasia.com/sg/3-ways-to-financial-assitance-during-covid](https://cashinasia.com/sg/3-ways-to-financial-assitance-during-covid) — `en`, 874 tokens, 0 env hits
8. [https://cashinasia.com/sg/fast-cash-loan](https://cashinasia.com/sg/fast-cash-loan) — `en`, 239 tokens, 0 env hits
9. [https://cashinasia.com/sg/singapore-business-loan-interest-rate-guide-to-best-sme-loans-for-small-business-singapore-2021](https://cashinasia.com/sg/singapore-business-loan-interest-rate-guide-to-best-sme-loans-for-small-business-singapore-2021) — `en`, 2,148 tokens, 0 env hits
10. [https://cashinasia.com/sg/the-sme-loan-that-matters-grow-your-small-business-with-the-business-cash-line-from-cash-in-asia](https://cashinasia.com/sg/the-sme-loan-that-matters-grow-your-small-business-with-the-business-cash-line-from-cash-in-asia) — `en`, 706 tokens, 0 env hits
11. [https://cashinasia.com/](https://cashinasia.com/) — `en`, 591 tokens, 3 env hits — keywords: `sustainable`×2, `environment`×1
12. [https://cashinasia.com/sg/help-center](https://cashinasia.com/sg/help-center) — `en`, 445 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 7
- `environment` × 3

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
