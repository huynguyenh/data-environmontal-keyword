# Word Count Report: https://www.mrhb.network

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,825
- **env_word_count:** 37
- **env_orientation_raw:** 0.97%

## Multi-language alternates declared by site

- `en` → [https://mrhb.network/](https://mrhb.network/)

## Sources cited (pages crawled)

1. [https://mrhb.network/](https://mrhb.network/) — `en`, 5 tokens, 0 env hits
2. [https://mrhb.network/about](https://mrhb.network/about) — `en`, 5 tokens, 0 env hits
3. [https://mrhb.network/buy](https://mrhb.network/buy) — `en`, 5 tokens, 0 env hits
4. [https://mrhb.network/security](https://mrhb.network/security) — `en`, 5 tokens, 0 env hits
5. [https://mrhb.network/nft](https://mrhb.network/nft) — `en`, 5 tokens, 0 env hits
6. [https://mrhb.network/goldsilver](https://mrhb.network/goldsilver) — `en`, 5 tokens, 0 env hits
7. [https://mrhb.network/web3](https://mrhb.network/web3) — `en`, 5 tokens, 0 env hits
8. [https://mrhb.network/miro](https://mrhb.network/miro) — `en`, 5 tokens, 0 env hits
9. [https://mrhb.network/tools](https://mrhb.network/tools) — `en`, 5 tokens, 0 env hits
10. [https://mrhb.network/sahal-earn](https://mrhb.network/sahal-earn) — `en`, 5 tokens, 0 env hits
11. [https://mrhb.network/sahal-give](https://mrhb.network/sahal-give) — `en`, 5 tokens, 0 env hits
12. [https://mrhb.network/shariah-advisory](https://mrhb.network/shariah-advisory) — `en`, 5 tokens, 0 env hits
13. [https://mrhb.network/blogs](https://mrhb.network/blogs) — `en`, 1,445 tokens, 2 env hits — keywords: `sustainable`×2
14. [https://mrhb.network/blogs/halal-fintech-3-ethical-digitisation-decentralised-empowerment](https://mrhb.network/blogs/halal-fintech-3-ethical-digitisation-decentralised-empowerment) — `en`, 1,409 tokens, 3 env hits — keywords: `sustainable`×2, `natural`×1
15. [https://mrhb.network/blogs/esg-investment-why-investors-should-own-mrhb](https://mrhb.network/blogs/esg-investment-why-investors-should-own-mrhb) — `en`, 911 tokens, 32 env hits — keywords: `climate`×7, `environmental`×6, `energy`×6, `sustainable`×3, `emissions`×2, `ecologically`×1, `environment`×1, `natural`×1, `pollution`×1, `waste`×1, `sustainability`×1, `environmentally`×1, `carbon`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 7
- `climate` × 7
- `environmental` × 6
- `energy` × 6
- `natural` × 2
- `emissions` × 2
- `ecologically` × 1
- `environment` × 1
- `pollution` × 1
- `waste` × 1
- `sustainability` × 1
- `environmentally` × 1
- `carbon` × 1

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
