# Word Count Report: https://www.sbxcapital.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 2,462
- **env_word_count:** 2
- **env_orientation_raw:** 0.08%

## Sources cited (pages crawled)

1. [https://sbxcapital.co/](https://sbxcapital.co/) — `en`, 499 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://sbxcapital.co/investments](https://sbxcapital.co/investments) — `en`, 636 tokens, 0 env hits
3. [https://sbxcapital.co/%d8%b3%d8%aa%d8%a7%d9%83%d8%b3-%d8%aa%d9%85%d9%83%d9%8a%d9%86-%d8%a7%d9%84%d8%a8%d9%8a%d8%aa%d9%83%d9%88%d9%8a%d9%86-%d9%84%d8%a7%d8%b3%d8%aa%d9%8a%d8%b9%d8%a7%d8%a8-%d9%82%d8%af%d8%b1%d8%aa%d9%87](https://sbxcapital.co/%d8%b3%d8%aa%d8%a7%d9%83%d8%b3-%d8%aa%d9%85%d9%83%d9%8a%d9%86-%d8%a7%d9%84%d8%a8%d9%8a%d8%aa%d9%83%d9%88%d9%8a%d9%86-%d9%84%d8%a7%d8%b3%d8%aa%d9%8a%d8%b9%d8%a7%d8%a8-%d9%82%d8%af%d8%b1%d8%aa%d9%87) — `ar`, 52 tokens, 0 env hits
4. [https://sbxcapital.co/bitcoin-belarabi](https://sbxcapital.co/bitcoin-belarabi) — `ar`, 15 tokens, 0 env hits
5. [https://sbxcapital.co/company/braintrust](https://sbxcapital.co/company/braintrust) — `en`, 186 tokens, 0 env hits
6. [https://sbxcapital.co/company/ajar](https://sbxcapital.co/company/ajar) — `en`, 112 tokens, 0 env hits
7. [https://sbxcapital.co/company/amun](https://sbxcapital.co/company/amun) — `en`, 150 tokens, 0 env hits
8. [https://sbxcapital.co/company/circuit](https://sbxcapital.co/company/circuit) — `en`, 127 tokens, 0 env hits
9. [https://sbxcapital.co/company/east-chain-co](https://sbxcapital.co/company/east-chain-co) — `en`, 177 tokens, 0 env hits
10. [https://sbxcapital.co/company/foundersmedia](https://sbxcapital.co/company/foundersmedia) — `en`, 71 tokens, 0 env hits
11. [https://sbxcapital.co/company/waya](https://sbxcapital.co/company/waya) — `en`, 72 tokens, 0 env hits
12. [https://sbxcapital.co/company/lavaai](https://sbxcapital.co/company/lavaai) — `en`, 179 tokens, 0 env hits
13. [https://sbxcapital.co/company/republic](https://sbxcapital.co/company/republic) — `en`, 156 tokens, 1 env hits — keywords: `sustainable`×1
14. [https://sbxcapital.co/company/blockfi](https://sbxcapital.co/company/blockfi) — `en`, 15 tokens, 0 env hits
15. [https://sbxcapital.co/company/miamicoin](https://sbxcapital.co/company/miamicoin) — `en`, 15 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2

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
