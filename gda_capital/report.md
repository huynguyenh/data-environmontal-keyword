# Word Count Report: https://gda.group

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,277
- **env_word_count:** 7
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://gda.group/](https://gda.group/)

## Sources cited (pages crawled)

1. [https://gda.group/](https://gda.group/) — `en`, 604 tokens, 0 env hits
2. [https://gda.group/about](https://gda.group/about) — `en`, 515 tokens, 0 env hits
3. [https://gda.group/3-things-you-need-to-know-about-the-bitfinex-hacking-scandal](https://gda.group/3-things-you-need-to-know-about-the-bitfinex-hacking-scandal) — `en`, 448 tokens, 0 env hits
4. [https://gda.group/defi-defi-defi-a-bubble-about-to-burst](https://gda.group/defi-defi-defi-a-bubble-about-to-burst) — `en`, 1,118 tokens, 2 env hits — keywords: `environmental`×1, `energy`×1
5. [https://gda.group/ukraines-impact-will-the-global-financial-system-split-in-3-this-year](https://gda.group/ukraines-impact-will-the-global-financial-system-split-in-3-this-year) — `en`, 546 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://gda.group/crypto-for-good-how-digital-assets-are-having-an-impact](https://gda.group/crypto-for-good-how-digital-assets-are-having-an-impact) — `en`, 536 tokens, 0 env hits
7. [https://gda.group/top-3-online-courses-to-learn-about-crypto](https://gda.group/top-3-online-courses-to-learn-about-crypto) — `en`, 474 tokens, 0 env hits
8. [https://gda.group/the-impact-of-bitcoin-minings-difficulty-plunge](https://gda.group/the-impact-of-bitcoin-minings-difficulty-plunge) — `en`, 526 tokens, 3 env hits — keywords: `environmental`×1, `energy`×1, `sustainable`×1
9. [https://gda.group/defi-a-bubble-about-to-burst](https://gda.group/defi-a-bubble-about-to-burst) — `en`, 217 tokens, 0 env hits
10. [https://gda.group/library-of-resources](https://gda.group/library-of-resources) — `en`, 137 tokens, 0 env hits
11. [https://gda.group/?e-page-54ff6e8=3](https://gda.group/?e-page-54ff6e8=3) — `en`, 584 tokens, 0 env hits
12. [https://gda.group/innovation](https://gda.group/innovation) — `en`, 402 tokens, 0 env hits
13. [https://gda.group/digital-asset-digest](https://gda.group/digital-asset-digest) — `en`, 161 tokens, 0 env hits
14. [https://gda.group/?e-page-75e2f68=3](https://gda.group/?e-page-75e2f68=3) — `en`, 596 tokens, 0 env hits
15. [https://gda.group/investments](https://gda.group/investments) — `en`, 413 tokens, 1 env hits — keywords: `sustainable`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 3
- `environmental` × 2
- `energy` × 2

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
