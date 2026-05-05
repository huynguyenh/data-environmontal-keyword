# Word Count Report: https://www.sentinelglobal.xyz

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 25,596
- **env_word_count:** 1
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://sentinelglobal.xyz/](https://sentinelglobal.xyz/)

## Sources cited (pages crawled)

1. [https://sentinelglobal.xyz/](https://sentinelglobal.xyz/) — `en`, 1,167 tokens, 0 env hits
2. [https://sentinelglobal.xyz/blog](https://sentinelglobal.xyz/blog) — `en`, 2,009 tokens, 0 env hits
3. [https://sentinelglobal.xyz/sentinel-labs/categories/sentinel-info](https://sentinelglobal.xyz/sentinel-labs/categories/sentinel-info) — `en`, 2,001 tokens, 0 env hits
4. [https://sentinelglobal.xyz/post/the-botpower-equation-a-universal-measure-for-tomorrow-s-productivity](https://sentinelglobal.xyz/post/the-botpower-equation-a-universal-measure-for-tomorrow-s-productivity) — `en`, 1,351 tokens, 0 env hits
5. [https://sentinelglobal.xyz/post/investing-in-the-quantum-future-why-we-are-backing-quamcore-s-million-qubit-vision](https://sentinelglobal.xyz/post/investing-in-the-quantum-future-why-we-are-backing-quamcore-s-million-qubit-vision) — `en`, 627 tokens, 0 env hits
6. [https://sentinelglobal.xyz/sentinel-labs/categories/interoperable-commerce](https://sentinelglobal.xyz/sentinel-labs/categories/interoperable-commerce) — `en`, 1,994 tokens, 0 env hits
7. [https://sentinelglobal.xyz/sentinel-labs/categories/enterprise](https://sentinelglobal.xyz/sentinel-labs/categories/enterprise) — `en`, 2,011 tokens, 0 env hits
8. [https://sentinelglobal.xyz/sentinel-labs/categories/press-release](https://sentinelglobal.xyz/sentinel-labs/categories/press-release) — `en`, 1,939 tokens, 0 env hits
9. [https://sentinelglobal.xyz/sentinel-labs/categories/research](https://sentinelglobal.xyz/sentinel-labs/categories/research) — `en`, 1,991 tokens, 0 env hits
10. [https://sentinelglobal.xyz/sentinel-labs/categories/interview](https://sentinelglobal.xyz/sentinel-labs/categories/interview) — `en`, 1,942 tokens, 0 env hits
11. [https://sentinelglobal.xyz/sentinel-labs/categories/interviews](https://sentinelglobal.xyz/sentinel-labs/categories/interviews) — `en`, 1,967 tokens, 0 env hits
12. [https://sentinelglobal.xyz/sentinel-labs](https://sentinelglobal.xyz/sentinel-labs) — `en`, 2,009 tokens, 0 env hits
13. [https://sentinelglobal.xyz/sentinel-labs/categories/blog-posts](https://sentinelglobal.xyz/sentinel-labs/categories/blog-posts) — `en`, 1,995 tokens, 0 env hits
14. [https://sentinelglobal.xyz/sentinel-labs/categories/finternet](https://sentinelglobal.xyz/sentinel-labs/categories/finternet) — `en`, 1,984 tokens, 0 env hits
15. [https://sentinelglobal.xyz/post/interoperable-commerce-101-an-intro](https://sentinelglobal.xyz/post/interoperable-commerce-101-an-intro) — `en`, 609 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `environment` × 1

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
