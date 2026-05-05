# Word Count Report: https://www.b1.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,087
- **env_word_count:** 13
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://b1.com/](https://b1.com/)

## Sources cited (pages crawled)

1. [https://b1.com/](https://b1.com/) — `en`, 336 tokens, 2 env hits — keywords: `environmentally`×1, `sustainable`×1
2. [https://b1.com/about](https://b1.com/about) — `en`, 279 tokens, 1 env hits — keywords: `environment`×1
3. [https://b1.com/press](https://b1.com/press) — `en`, 68 tokens, 0 env hits
4. [https://b1.com/portfolio](https://b1.com/portfolio) — `en`, 267 tokens, 0 env hits
5. [https://b1.com/team](https://b1.com/team) — `en`, 418 tokens, 0 env hits
6. [https://b1.com/press/blockone-to-begin-voting-for-eos-public-blockchain-upgrades](https://b1.com/press/blockone-to-begin-voting-for-eos-public-blockchain-upgrades) — `en`, 775 tokens, 2 env hits — keywords: `environmentally`×1, `energy`×1
7. [https://b1.com/important-notice](https://b1.com/important-notice) — `en`, 994 tokens, 1 env hits — keywords: `environment`×1
8. [https://b1.com/press/block-one-opens-us-headquarters-in-arlington](https://b1.com/press/block-one-opens-us-headquarters-in-arlington) — `en`, 1,033 tokens, 1 env hits — keywords: `environment`×1
9. [https://b1.com/press/block-one-announces-settlement-with-us-securities-and-exchange-commission](https://b1.com/press/block-one-announces-settlement-with-us-securities-and-exchange-commission) — `en`, 1,078 tokens, 2 env hits — keywords: `environment`×2
10. [https://b1.com/press/lessons-blockone-learned-from-tech-girls](https://b1.com/press/lessons-blockone-learned-from-tech-girls) — `en`, 834 tokens, 0 env hits
11. [https://b1.com/press/science-technology-careers-for-girls](https://b1.com/press/science-technology-careers-for-girls) — `en`, 865 tokens, 0 env hits
12. [https://b1.com/press/eddie-schwartz-block-one-chief-information-security-officer](https://b1.com/press/eddie-schwartz-block-one-chief-information-security-officer) — `en`, 543 tokens, 0 env hits
13. [https://b1.com/press/blockchain-solution-to-the-insecurity-of-passwords](https://b1.com/press/blockchain-solution-to-the-insecurity-of-passwords) — `en`, 1,034 tokens, 2 env hits — keywords: `environment`×1, `preserving`×1
14. [https://b1.com/press/eosio-1-0-release](https://b1.com/press/eosio-1-0-release) — `en`, 664 tokens, 1 env hits — keywords: `environments`×1
15. [https://b1.com/press/voice-the-road-to-beta](https://b1.com/press/voice-the-road-to-beta) — `en`, 899 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `environment` × 7
- `environmentally` × 2
- `sustainable` × 1
- `energy` × 1
- `preserving` × 1
- `environments` × 1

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
