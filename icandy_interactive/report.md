# Word Count Report: https://www.icandy.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,803
- **env_word_count:** 4
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://icandy.io/](https://icandy.io/)

## Sources cited (pages crawled)

1. [https://icandy.io/](https://icandy.io/) — `en`, 190 tokens, 0 env hits
2. [https://icandy.io/about-us](https://icandy.io/about-us) — `en`, 300 tokens, 0 env hits
3. [https://icandy.io/investor-center](https://icandy.io/investor-center) — `en`, 5,475 tokens, 0 env hits
4. [https://icandy.io/newsroom](https://icandy.io/newsroom) — `en`, 2,117 tokens, 0 env hits
5. [https://icandy.io/project/icandys-about-to-launch-a-blockchain-based-crab-game](https://icandy.io/project/icandys-about-to-launch-a-blockchain-based-crab-game) — `en`, 602 tokens, 1 env hits — keywords: `environment`×1
6. [https://icandy.io/portfolio-studios](https://icandy.io/portfolio-studios) — `en`, 245 tokens, 0 env hits
7. [https://icandy.io/board-of-directors](https://icandy.io/board-of-directors) — `en`, 430 tokens, 2 env hits — keywords: `energy`×2
8. [https://icandy.io/project/stockhead-esports-company-icandy-interactive-beat-the-market-blues](https://icandy.io/project/stockhead-esports-company-icandy-interactive-beat-the-market-blues) — `en`, 124 tokens, 0 env hits
9. [https://icandy.io/project/small-caps-emerge-gaming-and-icandy-interactive-partner-up-to-launch-ileague-gaming-platform](https://icandy.io/project/small-caps-emerge-gaming-and-icandy-interactive-partner-up-to-launch-ileague-gaming-platform) — `en`, 663 tokens, 0 env hits
10. [https://icandy.io/project/cryptantcrab-first-blockchain-game-from-public-listed-game-company-kickstarts-pre-sale-with-bounty](https://icandy.io/project/cryptantcrab-first-blockchain-game-from-public-listed-game-company-kickstarts-pre-sale-with-bounty) — `en`, 559 tokens, 1 env hits — keywords: `environment`×1
11. [https://icandy.io/project/removal-from-official-list](https://icandy.io/project/removal-from-official-list) — `en`, 20 tokens, 0 env hits
12. [https://icandy.io/project/icandy-confirms-1-april-2026-delisting](https://icandy.io/project/icandy-confirms-1-april-2026-delisting) — `en`, 24 tokens, 0 env hits
13. [https://icandy.io/project/icandy-webinar-presentation-2](https://icandy.io/project/icandy-webinar-presentation-2) — `en`, 18 tokens, 0 env hits
14. [https://icandy.io/project/icandy-investor-webinar](https://icandy.io/project/icandy-investor-webinar) — `en`, 18 tokens, 0 env hits
15. [https://icandy.io/project/results-of-meeting-11](https://icandy.io/project/results-of-meeting-11) — `en`, 18 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 2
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
