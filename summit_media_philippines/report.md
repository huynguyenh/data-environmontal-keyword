# Word Count Report: https://www.summitmedia.com.ph

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,604
- **env_word_count:** 1
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://summitmedia.com.ph/](https://summitmedia.com.ph/)

## Sources cited (pages crawled)

1. [https://summitmedia.com.ph/](https://summitmedia.com.ph/) — `en`, 736 tokens, 0 env hits
2. [https://summitmedia.com.ph/spot](https://summitmedia.com.ph/spot) — `en`, 501 tokens, 0 env hits
3. [https://summitmedia.com.ph/smartparenting](https://summitmedia.com.ph/smartparenting) — `en`, 428 tokens, 0 env hits
4. [https://summitmedia.com.ph/news](https://summitmedia.com.ph/news) — `en`, 381 tokens, 0 env hits
5. [https://summitmedia.com.ph/spin](https://summitmedia.com.ph/spin) — `en`, 408 tokens, 0 env hits
6. [https://summitmedia.com.ph/cosmopolitan](https://summitmedia.com.ph/cosmopolitan) — `en`, 516 tokens, 0 env hits
7. [https://summitmedia.com.ph/femalenetwork](https://summitmedia.com.ph/femalenetwork) — `en`, 425 tokens, 0 env hits
8. [https://summitmedia.com.ph/realliving](https://summitmedia.com.ph/realliving) — `en`, 372 tokens, 0 env hits
9. [https://summitmedia.com.ph/pep](https://summitmedia.com.ph/pep) — `en`, 397 tokens, 0 env hits
10. [https://summitmedia.com.ph/esquire](https://summitmedia.com.ph/esquire) — `en`, 490 tokens, 0 env hits
11. [https://summitmedia.com.ph/yummy](https://summitmedia.com.ph/yummy) — `en`, 306 tokens, 0 env hits
12. [https://summitmedia.com.ph/preview](https://summitmedia.com.ph/preview) — `en`, 298 tokens, 0 env hits
13. [https://summitmedia.com.ph/candy](https://summitmedia.com.ph/candy) — `en`, 428 tokens, 0 env hits
14. [https://summitmedia.com.ph/yes-pep](https://summitmedia.com.ph/yes-pep) — `en`, 397 tokens, 0 env hits
15. [https://summitmedia.com.ph/news/digicon-2025](https://summitmedia.com.ph/news/digicon-2025) — `en`, 521 tokens, 1 env hits — keywords: `energy`×1

## Env-word breakdown (matched, in original language)

- `energy` × 1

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
