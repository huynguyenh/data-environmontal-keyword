# Word Count Report: https://www.bit.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,623
- **env_word_count:** 2
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://www.bit.com/](https://www.bit.com/)
- `zh` → [https://www.bit.com/zh-tw](https://www.bit.com/zh-tw)

## Sources cited (pages crawled)

1. [https://bit.com/](https://bit.com/) — `en`, 312 tokens, 0 env hits
2. [https://bit.com/about-us](https://bit.com/about-us) — `en`, 293 tokens, 0 env hits
3. [https://bit.com/about-team](https://bit.com/about-team) — `en`, 83 tokens, 0 env hits
4. [https://bit.com/us-stocks](https://bit.com/us-stocks) — `en`, 125 tokens, 0 env hits
5. [https://bit.com/liquidity-financing](https://bit.com/liquidity-financing) — `en`, 401 tokens, 0 env hits
6. [https://bit.com/custody](https://bit.com/custody) — `en`, 247 tokens, 0 env hits
7. [https://bit.com/press-room](https://bit.com/press-room) — `en`, 542 tokens, 0 env hits
8. [https://bit.com/security/verification](https://bit.com/security/verification) — `en`, 553 tokens, 0 env hits
9. [https://bit.com/insight](https://bit.com/insight) — `en`, 675 tokens, 0 env hits
10. [https://bit.com/aml](https://bit.com/aml) — `en`, 836 tokens, 0 env hits
11. [https://bit.com/who-we-serve](https://bit.com/who-we-serve) — `en`, 187 tokens, 0 env hits
12. [https://bit.com/rwa](https://bit.com/rwa) — `en`, 206 tokens, 0 env hits
13. [https://bit.com/trust-center](https://bit.com/trust-center) — `en`, 730 tokens, 2 env hits — keywords: `environmental`×1, `environments`×1
14. [https://bit.com/whitepaper](https://bit.com/whitepaper) — `en`, 85 tokens, 0 env hits
15. [https://bit.com/asset-wealth-management](https://bit.com/asset-wealth-management) — `en`, 348 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 1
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
