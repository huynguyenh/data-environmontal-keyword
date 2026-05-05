# Word Count Report: https://www.topfund.nl

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** nl
- **languages_available:** nl (primary: `nl`)
- **translated:** 0
- **total_word_count:** 4,412
- **env_word_count:** 5
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `nl` → [https://topfund.nl/](https://topfund.nl/)

## Sources cited (pages crawled)

1. [https://topfund.nl/](https://topfund.nl/) — `nl`, 901 tokens, 2 env hits — keywords: `sustainable`×2
2. [https://topfund.nl/arbitrage-fonds-mededeling](https://topfund.nl/arbitrage-fonds-mededeling) — `nl`, 382 tokens, 0 env hits
3. [https://topfund.nl/hybride-fonds/fondskosten](https://topfund.nl/hybride-fonds/fondskosten) — `nl`, 68 tokens, 0 env hits
4. [https://topfund.nl/duurzaamheid-co2](https://topfund.nl/duurzaamheid-co2) — `nl`, 71 tokens, 0 env hits
5. [https://topfund.nl/samenwerkingen](https://topfund.nl/samenwerkingen) — `mixed`, 60 tokens, 0 env hits
6. [https://topfund.nl/crypto-fonds/fondsdocumenten](https://topfund.nl/crypto-fonds/fondsdocumenten) — `nl`, 400 tokens, 0 env hits
7. [https://topfund.nl/pers](https://topfund.nl/pers) — `nl`, 133 tokens, 0 env hits
8. [https://topfund.nl/hybride-fonds](https://topfund.nl/hybride-fonds) — `nl`, 433 tokens, 0 env hits
9. [https://topfund.nl/insights](https://topfund.nl/insights) — `nl`, 295 tokens, 1 env hits — keywords: `carbon`×1
10. [https://topfund.nl/crypto-know-how](https://topfund.nl/crypto-know-how) — `nl`, 255 tokens, 0 env hits
11. [https://topfund.nl/co2-fonds](https://topfund.nl/co2-fonds) — `nl`, 518 tokens, 2 env hits — keywords: `emissions`×1, `emission`×1
12. [https://topfund.nl/hybride-fonds/participeren](https://topfund.nl/hybride-fonds/participeren) — `mixed`, 62 tokens, 0 env hits
13. [https://topfund.nl/arbitrage-fonds/informatie-aanvragen](https://topfund.nl/arbitrage-fonds/informatie-aanvragen) — `nl`, 158 tokens, 0 env hits
14. [https://topfund.nl/co2-fonds/fondsstructuur](https://topfund.nl/co2-fonds/fondsstructuur) — `nl`, 291 tokens, 0 env hits
15. [https://topfund.nl/co2-fonds/fondsdocumenten](https://topfund.nl/co2-fonds/fondsdocumenten) — `nl`, 385 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2
- `carbon` × 1
- `emissions` × 1
- `emission` × 1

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
