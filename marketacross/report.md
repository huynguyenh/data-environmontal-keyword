# Word Count Report: https://www.marketacross.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 80,107
- **env_word_count:** 92
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://marketacross.com/](https://marketacross.com/)

## Sources cited (pages crawled)

1. [https://marketacross.com/](https://marketacross.com/) — `en`, 2,670 tokens, 3 env hits — keywords: `energy`×3
2. [https://marketacross.com/about](https://marketacross.com/about) — `en`, 482 tokens, 0 env hits
3. [https://marketacross.com/services](https://marketacross.com/services) — `en`, 726 tokens, 0 env hits
4. [https://marketacross.com/clients/polygon-formerly-matic](https://marketacross.com/clients/polygon-formerly-matic) — `en`, 607 tokens, 0 env hits
5. [https://marketacross.com/clients/simplex](https://marketacross.com/clients/simplex) — `en`, 612 tokens, 0 env hits
6. [https://marketacross.com/clients/avalanche](https://marketacross.com/clients/avalanche) — `en`, 753 tokens, 2 env hits — keywords: `eco-friendly`×1, `energy`×1
7. [https://marketacross.com/media-partner](https://marketacross.com/media-partner) — `en`, 34,521 tokens, 40 env hits — keywords: `environment`×11, `energy`×9, `sustainable`×6, `sustainability`×6, `waterfront`×3, `environmental`×2, `solarpunk`×1, `recharge`×1, `waterside`×1
8. [https://marketacross.com/clients/eos-network-foundation](https://marketacross.com/clients/eos-network-foundation) — `en`, 891 tokens, 0 env hits
9. [https://marketacross.com/clients/space-and-time](https://marketacross.com/clients/space-and-time) — `en`, 1,000 tokens, 0 env hits
10. [https://marketacross.com/clients/splinterlands](https://marketacross.com/clients/splinterlands) — `en`, 503 tokens, 0 env hits
11. [https://marketacross.com/podcast](https://marketacross.com/podcast) — `en`, 447 tokens, 0 env hits
12. [https://marketacross.com/crypto-events](https://marketacross.com/crypto-events) — `en`, 35,097 tokens, 45 env hits — keywords: `energy`×12, `environment`×11, `sustainability`×8, `sustainable`×6, `waterfront`×3, `environmental`×2, `solarpunk`×1, `recharge`×1, `waterside`×1
13. [https://marketacross.com/clients](https://marketacross.com/clients) — `en`, 403 tokens, 0 env hits
14. [https://marketacross.com/blog](https://marketacross.com/blog) — `en`, 635 tokens, 2 env hits — keywords: `energy`×1, `environment`×1
15. [https://marketacross.com/clients/ankr](https://marketacross.com/clients/ankr) — `en`, 760 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 26
- `environment` × 23
- `sustainability` × 14
- `sustainable` × 12
- `waterfront` × 6
- `environmental` × 4
- `solarpunk` × 2
- `recharge` × 2
- `waterside` × 2
- `eco-friendly` × 1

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
