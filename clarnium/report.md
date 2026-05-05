# Word Count Report: https://clarnium.io

## Summary

- **crawl_status:** partial
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,700
- **env_word_count:** 2
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://clarnium.io/](https://clarnium.io/)

## Sources cited (pages crawled)

1. [https://clarnium.io/](https://clarnium.io/) — `en`, 396 tokens, 0 env hits
2. [https://clarnium.io/games/crypto-golf-impact](https://clarnium.io/games/crypto-golf-impact) — `en`, 269 tokens, 0 env hits
3. [https://clarnium.io/journal/how-game-companies-are-leveraging-ai-and-what-impact-it-has-on-the-industry](https://clarnium.io/journal/how-game-companies-are-leveraging-ai-and-what-impact-it-has-on-the-industry) — `en`, 106 tokens, 0 env hits
4. [https://clarnium.io/journal/lets-talk-about-clarnium-game](https://clarnium.io/journal/lets-talk-about-clarnium-game) — `en`, 86 tokens, 0 env hits
5. [https://clarnium.io/journal/lets-talk-about-xclar-boxes](https://clarnium.io/journal/lets-talk-about-xclar-boxes) — `en`, 86 tokens, 0 env hits
6. [https://clarnium.io/ama/discussions-about-wellness-and-ai-with-step-app-usain-bolt-singularitynet-and-tenet](https://clarnium.io/ama/discussions-about-wellness-and-ai-with-step-app-usain-bolt-singularitynet-and-tenet) — `en`, 131 tokens, 0 env hits
7. [https://clarnium.io/ama/idle-mystic-dev-talks-about-growth-stability-ama-highlight](https://clarnium.io/ama/idle-mystic-dev-talks-about-growth-stability-ama-highlight) — `en`, 122 tokens, 0 env hits
8. [https://clarnium.io/ama/kucoin-ama-with-radio-caca-raca-a-mission-to-return-metaverse-to-people](https://clarnium.io/ama/kucoin-ama-with-radio-caca-raca-a-mission-to-return-metaverse-to-people) — `en`, 131 tokens, 0 env hits
9. [https://clarnium.io/ama/the-players-revolution-series-sustainable-economies-in-web-3-games](https://clarnium.io/ama/the-players-revolution-series-sustainable-economies-in-web-3-games) — `en`, 164 tokens, 2 env hits — keywords: `sustainable`×2
10. [https://clarnium.io/ama/youre-wrong-about-nfts-still-metacurious](https://clarnium.io/ama/youre-wrong-about-nfts-still-metacurious) — `en`, 132 tokens, 0 env hits
11. [https://clarnium.io/go_to/https://www.cryptogolfimpact.io](https://clarnium.io/go_to/https://www.cryptogolfimpact.io) — `?`, 0 tokens, 0 env hits
12. [https://clarnium.io/go_to/https://cryptogolfimpact.gitbook.io/crypto-golf-impact-for-ix](https://clarnium.io/go_to/https://cryptogolfimpact.gitbook.io/crypto-golf-impact-for-ix) — `nl`, 1 tokens, 0 env hits
13. [https://clarnium.io/go_to/https://t.me/cryptogolfimpactofficial](https://clarnium.io/go_to/https://t.me/cryptogolfimpactofficial) — `en`, 76 tokens, 0 env hits
14. [https://clarnium.io/go_to/https://www.facebook.com/cryptogolfimpact](https://clarnium.io/go_to/https://www.facebook.com/cryptogolfimpact) — `?`, 0 tokens, 0 env hits
15. [https://clarnium.io/go_to/https://medium.com/@cryptogolfimpact](https://clarnium.io/go_to/https://medium.com/@cryptogolfimpact) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2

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
