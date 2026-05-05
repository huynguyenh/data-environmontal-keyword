# Word Count Report: https://hexxion.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,724
- **env_word_count:** 12
- **env_orientation_raw:** 0.21%

## Multi-language alternates declared by site

- `en` → [https://hexxion.com/](https://hexxion.com/)

## Sources cited (pages crawled)

1. [https://hexxion.com/](https://hexxion.com/) — `en`, 33 tokens, 0 env hits
2. [https://hexxion.com/about-us](https://hexxion.com/about-us) — `en`, 417 tokens, 1 env hits — keywords: `natural`×1
3. [https://hexxion.com/portfolio](https://hexxion.com/portfolio) — `en`, 60 tokens, 0 env hits
4. [https://hexxion.com/blog](https://hexxion.com/blog) — `en`, 253 tokens, 0 env hits
5. [https://hexxion.com/discover-the-mysteries-of-bitcoin-technology](https://hexxion.com/discover-the-mysteries-of-bitcoin-technology) — `en`, 929 tokens, 5 env hits — keywords: `sustainability`×2, `preserve`×1, `environment`×1, `energy`×1
6. [https://hexxion.com/blockchain-technology-potential-in-various-industries](https://hexxion.com/blockchain-technology-potential-in-various-industries) — `en`, 904 tokens, 1 env hits — keywords: `energy`×1
7. [https://hexxion.com/unveiling-future-quantum-computing-and-cryptography](https://hexxion.com/unveiling-future-quantum-computing-and-cryptography) — `en`, 1,024 tokens, 1 env hits — keywords: `natural`×1
8. [https://hexxion.com/understanding-web-3-0](https://hexxion.com/understanding-web-3-0) — `en`, 1,123 tokens, 1 env hits — keywords: `energy`×1
9. [https://hexxion.com/news](https://hexxion.com/news) — `en`, 9 tokens, 0 env hits
10. [https://hexxion.com/digital-marketing-executive](https://hexxion.com/digital-marketing-executive) — `en`, 366 tokens, 2 env hits — keywords: `environment`×2
11. [https://hexxion.com/digital-marketing-executive22](https://hexxion.com/digital-marketing-executive22) — `en`, 404 tokens, 1 env hits — keywords: `environment`×1
12. [https://hexxion.com/venture-capital-firms-in-dubai](https://hexxion.com/venture-capital-firms-in-dubai) — `en`, 48 tokens, 0 env hits
13. [https://hexxion.com/nft-investment-firms-in-dubai](https://hexxion.com/nft-investment-firms-in-dubai) — `en`, 41 tokens, 0 env hits
14. [https://hexxion.com/loadmore](https://hexxion.com/loadmore) — `en`, 5 tokens, 0 env hits
15. [https://hexxion.com/portfolio/cosplay](https://hexxion.com/portfolio/cosplay) — `en`, 108 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 4
- `energy` × 3
- `natural` × 2
- `sustainability` × 2
- `preserve` × 1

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
