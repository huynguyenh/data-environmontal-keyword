# Word Count Report: https://www.majinx.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 17,480
- **env_word_count:** 6
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://majinx.io/](https://majinx.io/)

## Sources cited (pages crawled)

1. [https://majinx.io/](https://majinx.io/) — `en`, 279 tokens, 0 env hits
2. [https://majinx.io/blog](https://majinx.io/blog) — `en`, 100 tokens, 0 env hits
3. [https://majinx.io/portfolio](https://majinx.io/portfolio) — `en`, 250 tokens, 0 env hits
4. [https://majinx.io/blog-category/investment-stage](https://majinx.io/blog-category/investment-stage) — `en`, 5,885 tokens, 1 env hits — keywords: `environment`×1
5. [https://majinx.io/blog-category/web3-ecosystem](https://majinx.io/blog-category/web3-ecosystem) — `en`, 587 tokens, 2 env hits — keywords: `environment`×2
6. [https://majinx.io/blog-category/web3-investors-list](https://majinx.io/blog-category/web3-investors-list) — `en`, 1,232 tokens, 0 env hits
7. [https://majinx.io/blog/web3-investors-the-most-active-european-vcs-in-2024](https://majinx.io/blog/web3-investors-the-most-active-european-vcs-in-2024) — `en`, 1,227 tokens, 0 env hits
8. [https://majinx.io/blog/pre-seed-vs-seed-funding-what-are-key-differences](https://majinx.io/blog/pre-seed-vs-seed-funding-what-are-key-differences) — `en`, 1,305 tokens, 0 env hits
9. [https://majinx.io/blog/what-is-seed-funding-a-guide-you-need-to-know](https://majinx.io/blog/what-is-seed-funding-a-guide-you-need-to-know) — `en`, 3,197 tokens, 1 env hits — keywords: `environment`×1
10. [https://majinx.io/blog/early-stage-investing-how-to-make-it-successful](https://majinx.io/blog/early-stage-investing-how-to-make-it-successful) — `en`, 1,453 tokens, 0 env hits
11. [https://majinx.io/blog/rwa-investments-in-2024-is-there-potential-and-is-it-worth-investing](https://majinx.io/blog/rwa-investments-in-2024-is-there-potential-and-is-it-worth-investing) — `en`, 1,384 tokens, 0 env hits
12. [https://majinx.io/blog/ukraine-a-future-hub-for-web3-innovation](https://majinx.io/blog/ukraine-a-future-hub-for-web3-innovation) — `en`, 581 tokens, 2 env hits — keywords: `environment`×2

## Env-word breakdown (matched, in original language)

- `environment` × 6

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
