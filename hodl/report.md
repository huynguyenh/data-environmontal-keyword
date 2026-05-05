# Word Count Report: https://www.hodl.nl

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** nl
- **languages_available:** nl, en (primary: `nl`)
- **translated:** 0
- **total_word_count:** 20,636
- **env_word_count:** 4
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `nl` → [https://www.hodl.nl/](https://www.hodl.nl/)
- `en` → [https://www.hodlgroup.com/](https://www.hodlgroup.com/)

## Sources cited (pages crawled)

1. [https://hodl.nl/](https://hodl.nl/) — `nl`, 1,108 tokens, 0 env hits
2. [https://hodl.nl/fondsen/consensus-fund](https://hodl.nl/fondsen/consensus-fund) — `nl`, 1,517 tokens, 1 env hits — keywords: `watermark`×1
3. [https://hodl.nl/funds/crypto-fonds-of-traditoneel-beleggingsfonds](https://hodl.nl/funds/crypto-fonds-of-traditoneel-beleggingsfonds) — `nl`, 1,824 tokens, 0 env hits
4. [https://hodl.nl/kennisbank/artikelen/zk-series](https://hodl.nl/kennisbank/artikelen/zk-series) — `nl`, 768 tokens, 0 env hits
5. [https://hodl.nl/nieuws/weekly/weekly-update-24-april-2026](https://hodl.nl/nieuws/weekly/weekly-update-24-april-2026) — `nl`, 1,353 tokens, 0 env hits
6. [https://hodl.nl/funds](https://hodl.nl/funds) — `nl`, 1,058 tokens, 0 env hits
7. [https://hodl.nl/nieuws/weekly/weekly-update-17-april-2026](https://hodl.nl/nieuws/weekly/weekly-update-17-april-2026) — `nl`, 1,629 tokens, 1 env hits — keywords: `waterkrachtenergie`×1
8. [https://hodl.nl/fondsen/oracle-fund](https://hodl.nl/fondsen/oracle-fund) — `nl`, 1,521 tokens, 1 env hits — keywords: `watermark`×1
9. [https://hodl.nl/funds/investeren-in-crypto-welke-cryptomunten-kies-je](https://hodl.nl/funds/investeren-in-crypto-welke-cryptomunten-kies-je) — `nl`, 2,224 tokens, 0 env hits
10. [https://hodl.nl/funds/over-ons](https://hodl.nl/funds/over-ons) — `nl`, 1,426 tokens, 0 env hits
11. [https://hodl.nl/kennisbank/artikelen](https://hodl.nl/kennisbank/artikelen) — `nl`, 1,187 tokens, 0 env hits
12. [https://hodl.nl/kennisbank/artikelen/artikelen/de-impact-van-de-komende-vermogensoverdracht-op-crypto](https://hodl.nl/kennisbank/artikelen/artikelen/de-impact-van-de-komende-vermogensoverdracht-op-crypto) — `nl`, 1,795 tokens, 0 env hits
13. [https://hodl.nl/fondsen](https://hodl.nl/fondsen) — `nl`, 894 tokens, 0 env hits
14. [https://hodl.nl/ventures](https://hodl.nl/ventures) — `nl`, 914 tokens, 0 env hits
15. [https://hodl.nl/nieuws/weekly/weekly-update-1-mei-2026](https://hodl.nl/nieuws/weekly/weekly-update-1-mei-2026) — `nl`, 1,418 tokens, 1 env hits — keywords: `energy`×1

## Env-word breakdown (matched, in original language)

- `watermark` × 2
- `waterkrachtenergie` × 1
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
