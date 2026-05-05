# Word Count Report: https://www.cobo.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,591
- **env_word_count:** 93
- **env_orientation_raw:** 0.97%

## Multi-language alternates declared by site

- `en` → [https://www.cobo.com/ae](https://www.cobo.com/ae)
- `zh` → [https://www.cobo.com/zh](https://www.cobo.com/zh)

## Sources cited (pages crawled)

1. [https://cobo.com/](https://cobo.com/) — `en`, 967 tokens, 1 env hits — keywords: `environments`×1
2. [https://cobo.com/about?utm_term=.footer](https://cobo.com/about?utm_term=.footer) — `en`, 565 tokens, 0 env hits
3. [https://cobo.com/post/stablecoin-giants-diversifying-global-payments-impact](https://cobo.com/post/stablecoin-giants-diversifying-global-payments-impact) — `en`, 789 tokens, 2 env hits — keywords: `water`×2
4. [https://cobo.com/post/blockchain-architecture-what-business-leaders-need-to-know-about-digital-asset-security](https://cobo.com/post/blockchain-architecture-what-business-leaders-need-to-know-about-digital-asset-security) — `en`, 1,540 tokens, 0 env hits
5. [https://cobo.com/post/sustainable-web3-sg-2023](https://cobo.com/post/sustainable-web3-sg-2023) — `zh-cn`, 207 tokens, 2 env hits — keywords: `sustainable`×2
6. [https://cobo.com/post/sustainable-web3-sg-2023-emerging-crypto-trends-2024](https://cobo.com/post/sustainable-web3-sg-2023-emerging-crypto-trends-2024) — `en`, 1,939 tokens, 10 env hits — keywords: `sustainable`×3, `energy`×2, `environmental`×2, `water`×1, `emissions`×1, `natural`×1
7. [https://cobo.com/about](https://cobo.com/about) — `en`, 565 tokens, 0 env hits
8. [https://cobo.com/assets/world-environment-safety-agentic-wallet](https://cobo.com/assets/world-environment-safety-agentic-wallet) — `en`, 460 tokens, 24 env hits — keywords: `environment`×24
9. [https://cobo.com/assets/artemis-moon-mission-agentic-wallet](https://cobo.com/assets/artemis-moon-mission-agentic-wallet) — `en`, 460 tokens, 1 env hits — keywords: `environment`×1
10. [https://cobo.com/assets/multi-functional-environmental-token-agentic-wallet](https://cobo.com/assets/multi-functional-environmental-token-agentic-wallet) — `en`, 483 tokens, 24 env hits — keywords: `environmental`×23, `environment`×1
11. [https://cobo.com/assets/esg-agentic-wallet](https://cobo.com/assets/esg-agentic-wallet) — `en`, 414 tokens, 1 env hits — keywords: `environment`×1
12. [https://cobo.com/assets/tectum-emission-token-agentic-wallet](https://cobo.com/assets/tectum-emission-token-agentic-wallet) — `en`, 460 tokens, 24 env hits — keywords: `emission`×23, `environment`×1
13. [https://cobo.com/pricing?utm_term=about.nav](https://cobo.com/pricing?utm_term=about.nav) — `en`, 514 tokens, 4 env hits — keywords: `environment`×4
14. [https://cobo.com/lp/14-day-free-trial-cobo?utm_term=about.nav](https://cobo.com/lp/14-day-free-trial-cobo?utm_term=about.nav) — `en`, 225 tokens, 0 env hits
15. [https://cobo.com/book-demo?utm_term=about.nav](https://cobo.com/book-demo?utm_term=about.nav) — `mixed`, 3 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 32
- `environmental` × 25
- `emission` × 23
- `sustainable` × 5
- `water` × 3
- `energy` × 2
- `environments` × 1
- `emissions` × 1
- `natural` × 1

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
