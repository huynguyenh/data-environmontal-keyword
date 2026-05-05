# Word Count Report: https://www.movementnetwork.xyz

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,312
- **env_word_count:** 1
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://movementnetwork.xyz/](https://movementnetwork.xyz/)

## Sources cited (pages crawled)

1. [https://movementnetwork.xyz/](https://movementnetwork.xyz/) — `en`, 573 tokens, 0 env hits
2. [https://movementnetwork.xyz/article/introducing-usdcx-movements-native-usdc-backed-stablecoin](https://movementnetwork.xyz/article/introducing-usdcx-movements-native-usdc-backed-stablecoin) — `en`, 437 tokens, 0 env hits
3. [https://movementnetwork.xyz/ecosystem](https://movementnetwork.xyz/ecosystem) — `en`, 318 tokens, 0 env hits
4. [https://movementnetwork.xyz/article/movement-integrates-avant-to-bring-institutional-grade-yield-to-everyday](https://movementnetwork.xyz/article/movement-integrates-avant-to-bring-institutional-grade-yield-to-everyday) — `en`, 459 tokens, 0 env hits
5. [https://movementnetwork.xyz/article/movement-meet-motion](https://movementnetwork.xyz/article/movement-meet-motion) — `en`, 490 tokens, 0 env hits
6. [https://movementnetwork.xyz/article/movement-selects-moveposition-as-its-canonical-money-market](https://movementnetwork.xyz/article/movement-selects-moveposition-as-its-canonical-money-market) — `en`, 387 tokens, 0 env hits
7. [https://movementnetwork.xyz/blog](https://movementnetwork.xyz/blog) — `en`, 153 tokens, 0 env hits
8. [https://movementnetwork.xyz/ecosystem-guide](https://movementnetwork.xyz/ecosystem-guide) — `en`, 848 tokens, 0 env hits
9. [https://movementnetwork.xyz/whitepaper](https://movementnetwork.xyz/whitepaper) — `en`, 110 tokens, 0 env hits
10. [https://movementnetwork.xyz/article/movement-announces-m1-hackathon-winners](https://movementnetwork.xyz/article/movement-announces-m1-hackathon-winners) — `en`, 469 tokens, 1 env hits — keywords: `environments`×1
11. [https://movementnetwork.xyz/community](https://movementnetwork.xyz/community) — `en`, 75 tokens, 0 env hits
12. [https://movementnetwork.xyz/article/movement-network-foundation-and-move-industries-announce-completion-of](https://movementnetwork.xyz/article/movement-network-foundation-and-move-industries-announce-completion-of) — `en`, 807 tokens, 0 env hits
13. [https://movementnetwork.xyz/movement-day-2026](https://movementnetwork.xyz/movement-day-2026) — `en`, 278 tokens, 0 env hits
14. [https://movementnetwork.xyz/article/movement-kast-faq](https://movementnetwork.xyz/article/movement-kast-faq) — `en`, 516 tokens, 0 env hits
15. [https://movementnetwork.xyz/article/movement-global-hubs-global-program](https://movementnetwork.xyz/article/movement-global-hubs-global-program) — `en`, 392 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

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
