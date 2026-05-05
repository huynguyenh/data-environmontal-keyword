# Word Count Report: https://www.bondblox.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 22,988
- **env_word_count:** 12
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://bondblox.com:443/](https://bondblox.com:443/)

## Sources cited (pages crawled)

1. [https://bondblox.com:443/](https://bondblox.com:443/) — `en`, 665 tokens, 0 env hits
2. [https://bondblox.com:443/about-us](https://bondblox.com:443/about-us) — `en`, 414 tokens, 0 env hits
3. [https://bondblox.com:443/all-featured-articles/what-is-bondblox-how-it-works](https://bondblox.com:443/all-featured-articles/what-is-bondblox-how-it-works) — `en`, 737 tokens, 0 env hits
4. [https://bondblox.com:443/features/portfolio-manager](https://bondblox.com:443/features/portfolio-manager) — `en`, 1,501 tokens, 0 env hits
5. [https://bondblox.com:443/features/bond-screener](https://bondblox.com:443/features/bond-screener) — `en`, 677 tokens, 0 env hits
6. [https://bondblox.com:443/trade-bonds](https://bondblox.com:443/trade-bonds) — `en`, 1,241 tokens, 0 env hits
7. [https://bondblox.com:443/trade-bonds/resources](https://bondblox.com:443/trade-bonds/resources) — `en`, 613 tokens, 0 env hits
8. [https://bondblox.com:443/trade-bonds/buy-us-treasuries](https://bondblox.com:443/trade-bonds/buy-us-treasuries) — `en`, 482 tokens, 0 env hits
9. [https://bondblox.com:443/trade-bonds/market-information/notices](https://bondblox.com:443/trade-bonds/market-information/notices) — `en`, 1,438 tokens, 0 env hits
10. [https://bondblox.com:443/announcements](https://bondblox.com:443/announcements) — `en`, 308 tokens, 0 env hits
11. [https://bondblox.com:443/trade-bonds/market-information/member-directory](https://bondblox.com:443/trade-bonds/market-information/member-directory) — `en`, 233 tokens, 0 env hits
12. [https://bondblox.com:443/bond-market/search-bond](https://bondblox.com:443/bond-market/search-bond) — `en`, 11,744 tokens, 7 env hits — keywords: `energy`×2, `water`×2, `carbon`×1, `sustainable`×1, `sustainability`×1
13. [https://bondblox.com:443/bond-market/Adani-Transmission-Ltd-XS1391575161](https://bondblox.com:443/bond-market/Adani-Transmission-Ltd-XS1391575161) — `en`, 321 tokens, 1 env hits — keywords: `energy`×1
14. [https://bondblox.com:443/trade-bonds/live-market](https://bondblox.com:443/trade-bonds/live-market) — `en`, 2,322 tokens, 4 env hits — keywords: `air`×2, `energy`×2
15. [https://bondblox.com:443/bond-investing-basics](https://bondblox.com:443/bond-investing-basics) — `en`, 292 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 5
- `water` × 2
- `air` × 2
- `carbon` × 1
- `sustainable` × 1
- `sustainability` × 1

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
