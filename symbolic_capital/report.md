# Word Count Report: https://symbolic.capital

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 78,422
- **env_word_count:** 82
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://symbolic.capital/](https://symbolic.capital/)

## Sources cited (pages crawled)

1. [https://symbolic.capital/](https://symbolic.capital/) — `en`, 173 tokens, 0 env hits
2. [https://symbolic.capital/about](https://symbolic.capital/about) — `en`, 137 tokens, 0 env hits
3. [https://symbolic.capital/portfolio](https://symbolic.capital/portfolio) — `en`, 58 tokens, 0 env hits
4. [https://symbolic.capital/fellowship](https://symbolic.capital/fellowship) — `en`, 233 tokens, 0 env hits
5. [https://symbolic.capital/writing/primus](https://symbolic.capital/writing/primus) — `en`, 2,008 tokens, 0 env hits
6. [https://symbolic.capital/writing/frontier-training](https://symbolic.capital/writing/frontier-training) — `en`, 17,698 tokens, 20 env hits — keywords: `environments`×8, `energy`×4, `emits`×2, `water`×2, `watercooling`×2, `air`×2
7. [https://symbolic.capital/writing/histories-noah-pravecek](https://symbolic.capital/writing/histories-noah-pravecek) — `en`, 4,994 tokens, 0 env hits
8. [https://symbolic.capital/writing/bitcoin-renaissance-babylon-restakes](https://symbolic.capital/writing/bitcoin-renaissance-babylon-restakes) — `en`, 6,575 tokens, 2 env hits — keywords: `sustainable`×2
9. [https://symbolic.capital/writing/investing-in-tac](https://symbolic.capital/writing/investing-in-tac) — `en`, 2,115 tokens, 2 env hits — keywords: `environments`×2
10. [https://symbolic.capital/team](https://symbolic.capital/team) — `mixed`, 11 tokens, 0 env hits
11. [https://symbolic.capital/writing/a-deep-dive-into-bitvm](https://symbolic.capital/writing/a-deep-dive-into-bitvm) — `en`, 13,315 tokens, 10 env hits — keywords: `preserving`×8, `energy`×2
12. [https://symbolic.capital/writings](https://symbolic.capital/writings) — `en`, 89 tokens, 0 env hits
13. [https://symbolic.capital/writing/the-worlds-rl-gym](https://symbolic.capital/writing/the-worlds-rl-gym) — `en`, 20,294 tokens, 36 env hits — keywords: `environments`×26, `environment`×8, `climate`×2
14. [https://symbolic.capital/writing/a-comprehensive-overview-of-the-bitcoin-ecosystem](https://symbolic.capital/writing/a-comprehensive-overview-of-the-bitcoin-ecosystem) — `en`, 5,678 tokens, 6 env hits — keywords: `wasted`×4, `wasting`×2
15. [https://symbolic.capital/writing/a-comprehensive-overview-of-the-bitcoin-ecosystem-part-ii---bitcoin-layer-2s](https://symbolic.capital/writing/a-comprehensive-overview-of-the-bitcoin-ecosystem-part-ii---bitcoin-layer-2s) — `en`, 5,044 tokens, 6 env hits — keywords: `environment`×6

## Env-word breakdown (matched, in original language)

- `environments` × 36
- `environment` × 14
- `preserving` × 8
- `energy` × 6
- `wasted` × 4
- `emits` × 2
- `water` × 2
- `watercooling` × 2
- `air` × 2
- `sustainable` × 2
- `climate` × 2
- `wasting` × 2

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
