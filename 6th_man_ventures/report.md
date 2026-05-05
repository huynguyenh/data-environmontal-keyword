# Word Count Report: https://www.6thman.ventures

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 17,391
- **env_word_count:** 11
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://6thman.ventures/](https://6thman.ventures/)

## Sources cited (pages crawled)

1. [https://6thman.ventures/](https://6thman.ventures/) — `en`, 304 tokens, 0 env hits
2. [https://6thman.ventures/writing/opinion-markets.html](https://6thman.ventures/writing/opinion-markets.html) — `en`, 57 tokens, 0 env hits
3. [https://6thman.ventures/writing.html](https://6thman.ventures/writing.html) — `en`, 394 tokens, 0 env hits
4. [https://6thman.ventures/writing/tokenized-collectibles-markets.html](https://6thman.ventures/writing/tokenized-collectibles-markets.html) — `en`, 2,430 tokens, 0 env hits
5. [https://6thman.ventures/team.html](https://6thman.ventures/team.html) — `en`, 58 tokens, 0 env hits
6. [https://6thman.ventures/writing/agentic-venture-capital.html](https://6thman.ventures/writing/agentic-venture-capital.html) — `en`, 1,694 tokens, 0 env hits
7. [https://6thman.ventures/index.html](https://6thman.ventures/index.html) — `en`, 304 tokens, 0 env hits
8. [https://6thman.ventures/writing/depin-evaluation-framework.html](https://6thman.ventures/writing/depin-evaluation-framework.html) — `en`, 1,660 tokens, 3 env hits — keywords: `energy`×1, `preserving`×1, `natural`×1
9. [https://6thman.ventures/portfolio.html](https://6thman.ventures/portfolio.html) — `en`, 410 tokens, 0 env hits
10. [https://6thman.ventures/writing/gaming-and-crypto.html](https://6thman.ventures/writing/gaming-and-crypto.html) — `en`, 1,181 tokens, 1 env hits — keywords: `environment`×1
11. [https://6thman.ventures/writing/composability.html](https://6thman.ventures/writing/composability.html) — `en`, 2,591 tokens, 1 env hits — keywords: `preserved`×1
12. [https://6thman.ventures/writing/airdrops-analysis.html](https://6thman.ventures/writing/airdrops-analysis.html) — `en`, 1,818 tokens, 1 env hits — keywords: `environments`×1
13. [https://6thman.ventures/writing/ethereum-validator.html](https://6thman.ventures/writing/ethereum-validator.html) — `en`, 1,368 tokens, 2 env hits — keywords: `environment`×2
14. [https://6thman.ventures/writing/depin-infrastructure.html](https://6thman.ventures/writing/depin-infrastructure.html) — `en`, 2,127 tokens, 1 env hits — keywords: `energy`×1
15. [https://6thman.ventures/writing/paypal-stablecoin.html](https://6thman.ventures/writing/paypal-stablecoin.html) — `en`, 995 tokens, 2 env hits — keywords: `watershed`×1, `environments`×1

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `energy` × 2
- `environments` × 2
- `preserving` × 1
- `natural` × 1
- `preserved` × 1
- `watershed` × 1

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
