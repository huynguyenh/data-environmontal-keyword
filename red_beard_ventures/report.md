# Word Count Report: https://redbeard.ventures

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,366
- **env_word_count:** 4
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://redbeard.ventures/](https://redbeard.ventures/)

## Sources cited (pages crawled)

1. [https://redbeard.ventures/](https://redbeard.ventures/) — `en`, 141 tokens, 0 env hits
2. [https://redbeard.ventures/red-beard-radio](https://redbeard.ventures/red-beard-radio) — `en`, 128 tokens, 0 env hits
3. [https://redbeard.ventures/general-inquiries](https://redbeard.ventures/general-inquiries) — `en`, 40 tokens, 0 env hits
4. [https://redbeard.ventures/syndicate](https://redbeard.ventures/syndicate) — `en`, 191 tokens, 2 env hits — keywords: `climate`×1, `sustainable`×1
5. [https://redbeard.ventures/fund](https://redbeard.ventures/fund) — `en`, 197 tokens, 0 env hits
6. [https://redbeard.ventures/ecosystem](https://redbeard.ventures/ecosystem) — `en`, 24 tokens, 0 env hits
7. [https://redbeard.ventures/our-events](https://redbeard.ventures/our-events) — `en`, 173 tokens, 0 env hits
8. [https://redbeard.ventures/portfolio](https://redbeard.ventures/portfolio) — `en`, 2,503 tokens, 2 env hits — keywords: `sustainable`×2
9. [https://redbeard.ventures/team](https://redbeard.ventures/team) — `en`, 56 tokens, 0 env hits
10. [https://redbeard.ventures/our-story](https://redbeard.ventures/our-story) — `en`, 340 tokens, 0 env hits
11. [https://redbeard.ventures/metaverse-brands-are-creating-newsworthy-products](https://redbeard.ventures/metaverse-brands-are-creating-newsworthy-products) — `en`, 125 tokens, 0 env hits
12. [https://redbeard.ventures/latest](https://redbeard.ventures/latest) — `en`, 81 tokens, 0 env hits
13. [https://redbeard.ventures/blockade-games-raises-5m-at-23m](https://redbeard.ventures/blockade-games-raises-5m-at-23m) — `en`, 120 tokens, 0 env hits
14. [https://redbeard.ventures/gary-vaynerchuk-nft-basketball-game](https://redbeard.ventures/gary-vaynerchuk-nft-basketball-game) — `en`, 124 tokens, 0 env hits
15. [https://redbeard.ventures/web3-startup-calaxy-raises-26m](https://redbeard.ventures/web3-startup-calaxy-raises-26m) — `en`, 123 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 3
- `climate` × 1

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
