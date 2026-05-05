# Word Count Report: https://www.coinlist.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,185
- **env_word_count:** 4
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://coinlist.co/](https://coinlist.co/)

## Sources cited (pages crawled)

1. [https://coinlist.co/](https://coinlist.co/) — `en`, 310 tokens, 0 env hits
2. [https://coinlist.co/moca](https://coinlist.co/moca) — `en`, 584 tokens, 4 env hits — keywords: `air`×4
3. [https://coinlist.co/solana](https://coinlist.co/solana) — `en`, 401 tokens, 0 env hits
4. [https://coinlist.co/doublezero](https://coinlist.co/doublezero) — `en`, 420 tokens, 0 env hits
5. [https://coinlist.co/token-launches](https://coinlist.co/token-launches) — `en`, 603 tokens, 0 env hits
6. [https://coinlist.co/intuition](https://coinlist.co/intuition) — `en`, 555 tokens, 0 env hits
7. [https://coinlist.co/walletconnect](https://coinlist.co/walletconnect) — `en`, 430 tokens, 0 env hits
8. [https://coinlist.co/ondo](https://coinlist.co/ondo) — `en`, 414 tokens, 0 env hits
9. [https://coinlist.co/usdai](https://coinlist.co/usdai) — `en`, 588 tokens, 0 env hits
10. [https://coinlist.co/flying-tulip](https://coinlist.co/flying-tulip) — `en`, 583 tokens, 0 env hits
11. [https://coinlist.co/zama](https://coinlist.co/zama) — `en`, 593 tokens, 0 env hits
12. [https://coinlist.co/rainbow](https://coinlist.co/rainbow) — `en`, 465 tokens, 0 env hits
13. [https://coinlist.co/aztec](https://coinlist.co/aztec) — `en`, 417 tokens, 0 env hits
14. [https://coinlist.co/reya](https://coinlist.co/reya) — `en`, 382 tokens, 0 env hits
15. [https://coinlist.co/immunefi](https://coinlist.co/immunefi) — `en`, 440 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `air` × 4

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
