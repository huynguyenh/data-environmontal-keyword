# Word Count Report: https://www.k-id.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, zh, ko, ja (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,459
- **env_word_count:** 8
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://k-id.com/](https://k-id.com/)
- `zh` → [https://k-id.com/zh-cn](https://k-id.com/zh-cn)
- `ko` → [https://k-id.com/ko-kr](https://k-id.com/ko-kr)
- `ja` → [https://k-id.com/ja-jp](https://k-id.com/ja-jp)

## Sources cited (pages crawled)

1. [https://k-id.com/](https://k-id.com/) — `en`, 1,410 tokens, 0 env hits
2. [https://k-id.com/about](https://k-id.com/about) — `en`, 623 tokens, 0 env hits
3. [https://k-id.com/zh-cn/about](https://k-id.com/zh-cn/about) — `en`, 424 tokens, 0 env hits
4. [https://k-id.com/ko-kr/about](https://k-id.com/ko-kr/about) — `en`, 573 tokens, 0 env hits
5. [https://k-id.com/ja-jp/about](https://k-id.com/ja-jp/about) — `en`, 577 tokens, 0 env hits
6. [https://k-id.com/zh-cn/about-v2](https://k-id.com/zh-cn/about-v2) — `vi`, 135 tokens, 0 env hits
7. [https://k-id.com/ko-kr/about-v2](https://k-id.com/ko-kr/about-v2) — `en`, 357 tokens, 0 env hits
8. [https://k-id.com/ja-jp/about-v2](https://k-id.com/ja-jp/about-v2) — `en`, 361 tokens, 0 env hits
9. [https://k-id.com/about-v2](https://k-id.com/about-v2) — `en`, 407 tokens, 0 env hits
10. [https://k-id.com/products/neimo](https://k-id.com/products/neimo) — `en`, 1,008 tokens, 1 env hits — keywords: `natural`×1
11. [https://k-id.com/products/agekit](https://k-id.com/products/agekit) — `en`, 953 tokens, 1 env hits — keywords: `preserving`×1
12. [https://k-id.com/products/agekit-plus](https://k-id.com/products/agekit-plus) — `en`, 943 tokens, 6 env hits — keywords: `waterfall`×4, `preserve`×1, `environments`×1
13. [https://k-id.com/products/agekey](https://k-id.com/products/agekey) — `en`, 963 tokens, 0 env hits
14. [https://k-id.com/products/cdk](https://k-id.com/products/cdk) — `en`, 1,498 tokens, 0 env hits
15. [https://k-id.com/family-connect](https://k-id.com/family-connect) — `en`, 227 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waterfall` × 4
- `natural` × 1
- `preserving` × 1
- `preserve` × 1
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
