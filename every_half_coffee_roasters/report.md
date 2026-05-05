# Word Count Report: https://www.everyhalf.vn

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** vi
- **languages_available:** vi (primary: `vi`)
- **translated:** 0
- **total_word_count:** 5,367
- **env_word_count:** 20
- **env_orientation_raw:** 0.37%

## Multi-language alternates declared by site

- `vi` → [https://www.everyhalf.vn/](https://www.everyhalf.vn/)

## Sources cited (pages crawled)

1. [https://everyhalf.vn/](https://everyhalf.vn/) — `vi`, 951 tokens, 8 env hits — keywords: `tự nhiên`×2, `nước`×2, `làm sạch`×1, `bền vững`×1, `khí hậu`×1, `bảo tồn`×1
2. [https://everyhalf.vn/library/categories/sustainable-coffee](https://everyhalf.vn/library/categories/sustainable-coffee) — `vi`, 288 tokens, 8 env hits — keywords: `bền vững`×6, `khí hậu`×1, `nước`×1
3. [https://everyhalf.vn/library/categories/sustainable-people](https://everyhalf.vn/library/categories/sustainable-people) — `vi`, 345 tokens, 4 env hits — keywords: `bền vững`×2, `khí hậu`×1, `nước`×1
4. [https://everyhalf.vn/product-page/midnight-chocolate](https://everyhalf.vn/product-page/midnight-chocolate) — `vi`, 233 tokens, 0 env hits
5. [https://everyhalf.vn/product-page/túi-tote-crop-of-belief](https://everyhalf.vn/product-page/túi-tote-crop-of-belief) — `vi`, 258 tokens, 0 env hits
6. [https://everyhalf.vn/product-page/proud-of-viet-nam-blend](https://everyhalf.vn/product-page/proud-of-viet-nam-blend) — `vi`, 394 tokens, 0 env hits
7. [https://everyhalf.vn/product-page/specialty-dripbag-đưng-k-nớ](https://everyhalf.vn/product-page/specialty-dripbag-đưng-k-nớ) — `vi`, 235 tokens, 0 env hits
8. [https://everyhalf.vn/product-page/fine-robusta-cư-m-gar](https://everyhalf.vn/product-page/fine-robusta-cư-m-gar) — `vi`, 485 tokens, 0 env hits
9. [https://everyhalf.vn/product-page/the-little-prince-s-love](https://everyhalf.vn/product-page/the-little-prince-s-love) — `vi`, 687 tokens, 0 env hits
10. [https://everyhalf.vn/product-page/orange-juice](https://everyhalf.vn/product-page/orange-juice) — `vi`, 226 tokens, 0 env hits
11. [https://everyhalf.vn/product-page/specialty-drip-bag](https://everyhalf.vn/product-page/specialty-drip-bag) — `vi`, 243 tokens, 0 env hits
12. [https://everyhalf.vn/product-page/khăn-bandana-crop-of-belief](https://everyhalf.vn/product-page/khăn-bandana-crop-of-belief) — `vi`, 231 tokens, 0 env hits
13. [https://everyhalf.vn/product-page/specialty-drip-bag-costa-rica](https://everyhalf.vn/product-page/specialty-drip-bag-costa-rica) — `vi`, 331 tokens, 0 env hits
14. [https://everyhalf.vn/product-page/drip-bag](https://everyhalf.vn/product-page/drip-bag) — `vi`, 322 tokens, 0 env hits
15. [https://everyhalf.vn/phương-thức-thanh-toán](https://everyhalf.vn/phương-thức-thanh-toán) — `vi`, 138 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `bền vững` × 9
- `nước` × 4
- `khí hậu` × 3
- `tự nhiên` × 2
- `làm sạch` × 1
- `bảo tồn` × 1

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
