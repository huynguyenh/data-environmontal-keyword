# Word Count Report: https://www.portofino.tech

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,717
- **env_word_count:** 8
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://portofino.tech/](https://portofino.tech/)

## Sources cited (pages crawled)

1. [https://portofino.tech/](https://portofino.tech/) — `en`, 443 tokens, 0 env hits
2. [https://portofino.tech/disclosure](https://portofino.tech/disclosure) — `en`, 459 tokens, 0 env hits
3. [https://portofino.tech/crypto-otc-trading](https://portofino.tech/crypto-otc-trading) — `en`, 286 tokens, 0 env hits
4. [https://portofino.tech/crypto-market-making](https://portofino.tech/crypto-market-making) — `en`, 266 tokens, 1 env hits — keywords: `environments`×1
5. [https://portofino.tech/insights](https://portofino.tech/insights) — `en`, 2,320 tokens, 1 env hits — keywords: `energy`×1
6. [https://portofino.tech/liquidity-assessment-request](https://portofino.tech/liquidity-assessment-request) — `en`, 56 tokens, 0 env hits
7. [https://portofino.tech/crypto-treasury-management](https://portofino.tech/crypto-treasury-management) — `en`, 293 tokens, 3 env hits — keywords: `preserve`×2, `preserving`×1
8. [https://portofino.tech/authors/dilan-bastin](https://portofino.tech/authors/dilan-bastin) — `en`, 35 tokens, 0 env hits
9. [https://portofino.tech/insights/portofino-mint-20apr2026-crypto-liquidity-concentration-btc-eth](https://portofino.tech/insights/portofino-mint-20apr2026-crypto-liquidity-concentration-btc-eth) — `en`, 724 tokens, 1 env hits — keywords: `energy`×1
10. [https://portofino.tech/authors/adrien-bertholom](https://portofino.tech/authors/adrien-bertholom) — `en`, 529 tokens, 1 env hits — keywords: `energy`×1
11. [https://portofino.tech/insights/portofino-mint-4may2026-selective-liquidity](https://portofino.tech/insights/portofino-mint-4may2026-selective-liquidity) — `en`, 510 tokens, 0 env hits
12. [https://portofino.tech/authors/carole-laizet](https://portofino.tech/authors/carole-laizet) — `en`, 782 tokens, 0 env hits
13. [https://portofino.tech/insights/portofino-mint-27apr2026-liquidity-shock-absorption](https://portofino.tech/insights/portofino-mint-27apr2026-liquidity-shock-absorption) — `en`, 560 tokens, 1 env hits — keywords: `energy`×1
14. [https://portofino.tech/team/adrien-bertholom](https://portofino.tech/team/adrien-bertholom) — `en`, 490 tokens, 0 env hits
15. [https://portofino.tech/team/dipak-shah](https://portofino.tech/team/dipak-shah) — `en`, 964 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 4
- `preserve` × 2
- `environments` × 1
- `preserving` × 1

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
