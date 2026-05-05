# Word Count Report: https://www.anchorage.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 17,232
- **env_word_count:** 1
- **env_orientation_raw:** 0.01%

## Multi-language alternates declared by site

- `en` → [https://anchorage.com/](https://anchorage.com/)

## Sources cited (pages crawled)

1. [https://anchorage.com/](https://anchorage.com/) — `en`, 2,710 tokens, 1 env hits — keywords: `natural`×1
2. [https://anchorage.com/about](https://anchorage.com/about) — `en`, 910 tokens, 0 env hits
3. [https://anchorage.com/platform/stablecoin-solutions-for-banks](https://anchorage.com/platform/stablecoin-solutions-for-banks) — `en`, 1,222 tokens, 0 env hits
4. [https://anchorage.com/platform/self-custody](https://anchorage.com/platform/self-custody) — `en`, 2,800 tokens, 0 env hits
5. [https://anchorage.com/platform/tge](https://anchorage.com/platform/tge) — `en`, 840 tokens, 0 env hits
6. [https://anchorage.com/platform/banking](https://anchorage.com/platform/banking) — `en`, 1,083 tokens, 0 env hits
7. [https://anchorage.com/platform/settlement](https://anchorage.com/platform/settlement) — `en`, 1,111 tokens, 0 env hits
8. [https://anchorage.com/platform/staking](https://anchorage.com/platform/staking) — `en`, 568 tokens, 0 env hits
9. [https://anchorage.com/platform/trading](https://anchorage.com/platform/trading) — `en`, 836 tokens, 0 env hits
10. [https://anchorage.com/platform/custody](https://anchorage.com/platform/custody) — `en`, 1,047 tokens, 0 env hits
11. [https://anchorage.com/platform/stablecoin-rewards](https://anchorage.com/platform/stablecoin-rewards) — `en`, 870 tokens, 0 env hits
12. [https://anchorage.com/platform/transparency-stablecoin-reserves](https://anchorage.com/platform/transparency-stablecoin-reserves) — `en`, 531 tokens, 0 env hits
13. [https://anchorage.com/platform/prime](https://anchorage.com/platform/prime) — `en`, 1,060 tokens, 0 env hits
14. [https://anchorage.com/platform/stablecoin-issuance](https://anchorage.com/platform/stablecoin-issuance) — `en`, 1,019 tokens, 0 env hits
15. [https://anchorage.com/who-we-serve/hedge-funds](https://anchorage.com/who-we-serve/hedge-funds) — `en`, 625 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 1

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
