# Word Count Report: https://www.twoplusfertility.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 15,236
- **env_word_count:** 28
- **env_orientation_raw:** 0.18%

## Multi-language alternates declared by site

- `en` → [https://twoplusfertility.com/en-my](https://twoplusfertility.com/en-my)

## Sources cited (pages crawled)

1. [https://twoplusfertility.com/](https://twoplusfertility.com/) — `en`, 1,140 tokens, 0 env hits
2. [https://twoplusfertility.com/pages/about-us](https://twoplusfertility.com/pages/about-us) — `en`, 758 tokens, 3 env hits — keywords: `fertilization`×2, `natural`×1
3. [https://twoplusfertility.com/products/ovulation-test-kit](https://twoplusfertility.com/products/ovulation-test-kit) — `en`, 1,103 tokens, 0 env hits
4. [https://twoplusfertility.com/products/applicator](https://twoplusfertility.com/products/applicator) — `en`, 1,709 tokens, 4 env hits — keywords: `fertilisaton`×1, `waste`×1, `energy`×1, `water`×1
5. [https://twoplusfertility.com/products/fertility-complete-for-her](https://twoplusfertility.com/products/fertility-complete-for-her) — `en`, 1,907 tokens, 4 env hits — keywords: `natural`×1, `fertilization`×1, `fertilize`×1, `preservatives`×1
6. [https://twoplusfertility.com/products/pregnancy-test-kit](https://twoplusfertility.com/products/pregnancy-test-kit) — `en`, 1,143 tokens, 2 env hits — keywords: `fertilisation`×1, `water`×1
7. [https://twoplusfertility.com/products/applicator-malaysia](https://twoplusfertility.com/products/applicator-malaysia) — `en`, 1,140 tokens, 0 env hits
8. [https://twoplusfertility.com/products/conceiveplus-fertility-lubricant](https://twoplusfertility.com/products/conceiveplus-fertility-lubricant) — `en`, 1,000 tokens, 8 env hits — keywords: `environment`×3, `water`×3, `natural`×1, `fertilisation`×1
9. [https://twoplusfertility.com/products/fertility-complete-for-him](https://twoplusfertility.com/products/fertility-complete-for-him) — `en`, 1,225 tokens, 2 env hits — keywords: `energy`×1, `preservatives`×1
10. [https://twoplusfertility.com/products/sperm-guide](https://twoplusfertility.com/products/sperm-guide) — `en`, 2,704 tokens, 5 env hits — keywords: `environment`×3, `fertilization`×1, `fertilize`×1
11. [https://twoplusfertility.com/collections/fertility-essentials](https://twoplusfertility.com/collections/fertility-essentials) — `en`, 208 tokens, 0 env hits
12. [https://twoplusfertility.com/collections/fertility-aid](https://twoplusfertility.com/collections/fertility-aid) — `en`, 166 tokens, 0 env hits
13. [https://twoplusfertility.com/collections/all](https://twoplusfertility.com/collections/all) — `en`, 249 tokens, 0 env hits
14. [https://twoplusfertility.com/account](https://twoplusfertility.com/account) — `en`, 117 tokens, 0 env hits
15. [https://twoplusfertility.com/pages/loyalty-program](https://twoplusfertility.com/pages/loyalty-program) — `en`, 667 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 6
- `water` × 5
- `fertilization` × 4
- `natural` × 3
- `energy` × 2
- `fertilize` × 2
- `preservatives` × 2
- `fertilisation` × 2
- `fertilisaton` × 1
- `waste` × 1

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
