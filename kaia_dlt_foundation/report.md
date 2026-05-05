# Word Count Report: https://www.kaia.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, ja, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,922
- **env_word_count:** 6
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://www.kaia.io](https://www.kaia.io)
- `ja` → [https://www.kaia.io/ja](https://www.kaia.io/ja)
- `zh` → [https://www.kaia.io/zh](https://www.kaia.io/zh)

## Sources cited (pages crawled)

1. [https://kaia.io/](https://kaia.io/) — `en`, 809 tokens, 2 env hits — keywords: `sustainable`×1, `environments`×1
2. [https://kaia.io/project-submission](https://kaia.io/project-submission) — `en`, 205 tokens, 0 env hits
3. [https://kaia.io/about](https://kaia.io/about) — `en`, 464 tokens, 0 env hits
4. [https://kaia.io/iok-submission](https://kaia.io/iok-submission) — `en`, 174 tokens, 0 env hits
5. [https://kaia.io/partners/crypto-golf-impact](https://kaia.io/partners/crypto-golf-impact) — `en`, 237 tokens, 0 env hits
6. [https://kaia.io/ecosystem](https://kaia.io/ecosystem) — `en`, 585 tokens, 0 env hits
7. [https://kaia.io/developers](https://kaia.io/developers) — `en`, 1,037 tokens, 2 env hits — keywords: `sustainable`×1, `environments`×1
8. [https://kaia.io/faucet](https://kaia.io/faucet) — `en`, 288 tokens, 0 env hits
9. [https://kaia.io/usdt](https://kaia.io/usdt) — `en`, 380 tokens, 0 env hits
10. [https://kaia.io/institutions](https://kaia.io/institutions) — `en`, 974 tokens, 0 env hits
11. [https://kaia.io/token](https://kaia.io/token) — `en`, 436 tokens, 2 env hits — keywords: `emissions`×1, `emission`×1
12. [https://kaia.io/media-center](https://kaia.io/media-center) — `en`, 355 tokens, 0 env hits
13. [https://kaia.io/events](https://kaia.io/events) — `en`, 307 tokens, 0 env hits
14. [https://kaia.io/bounties](https://kaia.io/bounties) — `en`, 302 tokens, 0 env hits
15. [https://kaia.io/governance](https://kaia.io/governance) — `en`, 369 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2
- `environments` × 2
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
