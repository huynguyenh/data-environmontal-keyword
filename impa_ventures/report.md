# Word Count Report: https://impa.ventures

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,704
- **env_word_count:** 23
- **env_orientation_raw:** 0.21%

## Multi-language alternates declared by site

- `en` → [https://impa.ventures/](https://impa.ventures/)

## Sources cited (pages crawled)

1. [https://impa.ventures/](https://impa.ventures/) — `ro`, 2 tokens, 0 env hits
2. [https://impa.ventures/about](https://impa.ventures/about) — `en`, 678 tokens, 0 env hits
3. [https://impa.ventures/portfolio](https://impa.ventures/portfolio) — `en`, 593 tokens, 2 env hits — keywords: `environment`×2
4. [https://impa.ventures/team](https://impa.ventures/team) — `en`, 83 tokens, 0 env hits
5. [https://impa.ventures/writing](https://impa.ventures/writing) — `en`, 309 tokens, 2 env hits — keywords: `natural`×2
6. [https://impa.ventures/404](https://impa.ventures/404) — `?`, 0 tokens, 0 env hits
7. [https://impa.ventures/writing/impa-family-our-investment-in-spatial-walk](https://impa.ventures/writing/impa-family-our-investment-in-spatial-walk) — `en`, 629 tokens, 0 env hits
8. [https://impa.ventures/writing/impa-family-our-investment-in-facere](https://impa.ventures/writing/impa-family-our-investment-in-facere) — `en`, 526 tokens, 0 env hits
9. [https://impa.ventures/writing/impa-family-our-investment-in-aisa](https://impa.ventures/writing/impa-family-our-investment-in-aisa) — `en`, 498 tokens, 0 env hits
10. [https://impa.ventures/writing/impa-family-our-investment-in-talk-ai](https://impa.ventures/writing/impa-family-our-investment-in-talk-ai) — `en`, 609 tokens, 1 env hits — keywords: `environment`×1
11. [https://impa.ventures/writing/impa-family-our-investment-in-typex](https://impa.ventures/writing/impa-family-our-investment-in-typex) — `en`, 589 tokens, 0 env hits
12. [https://impa.ventures/writing/the-next-revolution-for-wall-street-and-crypto](https://impa.ventures/writing/the-next-revolution-for-wall-street-and-crypto) — `en`, 2,686 tokens, 0 env hits
13. [https://impa.ventures/writing/is-openai-worth-300-billion](https://impa.ventures/writing/is-openai-worth-300-billion) — `en`, 1,293 tokens, 0 env hits
14. [https://impa.ventures/writing/vibe-stack](https://impa.ventures/writing/vibe-stack) — `en`, 1,702 tokens, 14 env hits — keywords: `natural`×10, `environment`×4
15. [https://impa.ventures/writing/hyperliquid-mcp-the-mcp-crypto-revolution](https://impa.ventures/writing/hyperliquid-mcp-the-mcp-crypto-revolution) — `en`, 507 tokens, 4 env hits — keywords: `natural`×2, `environment`×1, `preserves`×1

## Env-word breakdown (matched, in original language)

- `natural` × 14
- `environment` × 8
- `preserves` × 1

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
