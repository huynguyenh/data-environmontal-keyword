# Word Count Report: https://zino.co.nz

## Summary

- **crawl_status:** partial
- **pages_crawled:** 8
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,961
- **env_word_count:** 2
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://zino.co.nz/](https://zino.co.nz/)

## Sources cited (pages crawled)

1. [https://zino.co.nz/](https://zino.co.nz/) — `en`, 318 tokens, 0 env hits
2. [https://zino.co.nz/entrepreneurs](https://zino.co.nz/entrepreneurs) — `en`, 348 tokens, 1 env hits — keywords: `energy`×1
3. [https://zino.co.nz/2018-new-kiwis-challenge](https://zino.co.nz/2018-new-kiwis-challenge) — `en`, 1,104 tokens, 0 env hits
4. [https://zino.co.nz/free-casino-games-winning-real-money](https://zino.co.nz/free-casino-games-winning-real-money) — `?`, 0 tokens, 0 env hits
5. [https://zino.co.nz/free-1-casino-no-deposit-required](https://zino.co.nz/free-1-casino-no-deposit-required) — `?`, 0 tokens, 0 env hits
6. [https://zino.co.nz/innovation-hub](https://zino.co.nz/innovation-hub) — `en`, 2,185 tokens, 1 env hits — keywords: `energy`×1
7. [https://zino.co.nz/10-dollar-deposit-online-blackjack-australia](https://zino.co.nz/10-dollar-deposit-online-blackjack-australia) — `?`, 0 tokens, 0 env hits
8. [https://zino.co.nz/best-free-mobile-casino-games](https://zino.co.nz/best-free-mobile-casino-games) — `?`, 0 tokens, 0 env hits
9. [https://zino.co.nz/angel-fund](https://zino.co.nz/angel-fund) — `en`, 502 tokens, 0 env hits
10. [https://zino.co.nz/free-money-mobile-slots-no-deposit](https://zino.co.nz/free-money-mobile-slots-no-deposit) — `?`, 0 tokens, 0 env hits
11. [https://zino.co.nz/news-cn](https://zino.co.nz/news-cn) — `en`, 608 tokens, 0 env hits
12. [https://zino.co.nz/casino-bonus-finder](https://zino.co.nz/casino-bonus-finder) — `?`, 0 tokens, 0 env hits
13. [https://zino.co.nz/best-free-online-casino-offers](https://zino.co.nz/best-free-online-casino-offers) — `?`, 0 tokens, 0 env hits
14. [https://zino.co.nz/news](https://zino.co.nz/news) — `en`, 1,176 tokens, 0 env hits
15. [https://zino.co.nz/growth-fund](https://zino.co.nz/growth-fund) — `en`, 720 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2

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
