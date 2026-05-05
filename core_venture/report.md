# Word Count Report: https://www.corechain.ventures

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,340
- **env_word_count:** 8
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://corechain.ventures/](https://corechain.ventures/)

## Sources cited (pages crawled)

1. [https://corechain.ventures/](https://corechain.ventures/) — `en`, 114 tokens, 0 env hits
2. [https://corechain.ventures/portfolio](https://corechain.ventures/portfolio) — `en`, 97 tokens, 0 env hits
3. [https://corechain.ventures/accelerator](https://corechain.ventures/accelerator) — `en`, 572 tokens, 0 env hits
4. [https://corechain.ventures/mentors](https://corechain.ventures/mentors) — `en`, 179 tokens, 0 env hits
5. [https://corechain.ventures/team](https://corechain.ventures/team) — `en`, 220 tokens, 0 env hits
6. [https://corechain.ventures/core-cartel](https://corechain.ventures/core-cartel) — `en`, 457 tokens, 0 env hits
7. [https://corechain.ventures/writing](https://corechain.ventures/writing) — `en`, 428 tokens, 1 env hits — keywords: `emissions`×1
8. [https://corechain.ventures/post/core-ventures-incubates-nawa-finance-to-launch-first-sharia-compliant-bitcoin-yield-platform-in-the-gcc](https://corechain.ventures/post/core-ventures-incubates-nawa-finance-to-launch-first-sharia-compliant-bitcoin-yield-platform-in-the-gcc) — `en`, 506 tokens, 1 env hits — keywords: `preservation`×1
9. [https://corechain.ventures/post/how-incubators-give-web3-builders-real-lift-off](https://corechain.ventures/post/how-incubators-give-web3-builders-real-lift-off) — `en`, 879 tokens, 0 env hits
10. [https://corechain.ventures/post/core-ventures-launches-btc-fi-accelerator-to-empower-the-next-wave-of-bitcoin-defi-builders](https://corechain.ventures/post/core-ventures-launches-btc-fi-accelerator-to-empower-the-next-wave-of-bitcoin-defi-builders) — `en`, 1,996 tokens, 3 env hits — keywords: `sustainable`×2, `sustainability`×1
11. [https://corechain.ventures/post/core-ventures-signals-from-the-bitcoin-economy-2](https://corechain.ventures/post/core-ventures-signals-from-the-bitcoin-economy-2) — `en`, 716 tokens, 0 env hits
12. [https://corechain.ventures/post/signals-from-the-bitcoin-economy](https://corechain.ventures/post/signals-from-the-bitcoin-economy) — `en`, 1,200 tokens, 1 env hits — keywords: `air`×1
13. [https://corechain.ventures/post/core-ventures-signals-from-the-bitcoin-economy](https://corechain.ventures/post/core-ventures-signals-from-the-bitcoin-economy) — `en`, 1,464 tokens, 1 env hits — keywords: `emissions`×1
14. [https://corechain.ventures/post/core-ventures-backs-bits-unlocking-institutional-grade-bitcoin-yield](https://corechain.ventures/post/core-ventures-backs-bits-unlocking-institutional-grade-bitcoin-yield) — `en`, 478 tokens, 1 env hits — keywords: `emissions`×1
15. [https://corechain.ventures/post/core-ventures-may-signals-from-the-bitcoin-economy](https://corechain.ventures/post/core-ventures-may-signals-from-the-bitcoin-economy) — `en`, 1,034 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `emissions` × 3
- `sustainable` × 2
- `preservation` × 1
- `sustainability` × 1
- `air` × 1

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
