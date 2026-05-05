# Word Count Report: https://www.multicoin.capital

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 30,274
- **env_word_count:** 6
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://multicoin.capital/](https://multicoin.capital/)

## Sources cited (pages crawled)

1. [https://multicoin.capital/](https://multicoin.capital/) — `en`, 1,228 tokens, 0 env hits
2. [https://multicoin.capital/2024/01/16/what-multicoin-is-excited-about-for-2024](https://multicoin.capital/2024/01/16/what-multicoin-is-excited-about-for-2024) — `en`, 3,259 tokens, 1 env hits — keywords: `natural`×1
3. [https://multicoin.capital/about](https://multicoin.capital/about) — `en`, 1,553 tokens, 1 env hits — keywords: `environments`×1
4. [https://multicoin.capital/2021/07/30/scaling-reads-and-writes](https://multicoin.capital/2021/07/30/scaling-reads-and-writes) — `en`, 2,790 tokens, 0 env hits
5. [https://multicoin.capital/2021/02/23/thorchain-analysis](https://multicoin.capital/2021/02/23/thorchain-analysis) — `en`, 1,059 tokens, 0 env hits
6. [https://multicoin.capital/2026/03/24/investing-for-the-long-haul](https://multicoin.capital/2026/03/24/investing-for-the-long-haul) — `en`, 1,261 tokens, 0 env hits
7. [https://multicoin.capital/2026/02/06/multicoin-capitals-investment-thesis](https://multicoin.capital/2026/02/06/multicoin-capitals-investment-thesis) — `en`, 2,374 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://multicoin.capital/2021/05/04/announcing-venture-fund-ii](https://multicoin.capital/2021/05/04/announcing-venture-fund-ii) — `en`, 2,436 tokens, 0 env hits
9. [https://multicoin.capital/rss.xml](https://multicoin.capital/rss.xml) — `?`, 0 tokens, 0 env hits
10. [https://multicoin.capital/2018/10/23/the-evolving-role-of-crypto-investors](https://multicoin.capital/2018/10/23/the-evolving-role-of-crypto-investors) — `en`, 2,281 tokens, 0 env hits
11. [https://multicoin.capital/disclosures](https://multicoin.capital/disclosures) — `en`, 743 tokens, 0 env hits
12. [https://multicoin.capital/2023/12/14/oracles-and-the-new-frontier-for-application-owned-orderflow-auctions](https://multicoin.capital/2023/12/14/oracles-and-the-new-frontier-for-application-owned-orderflow-auctions) — `en`, 2,315 tokens, 2 env hits — keywords: `natural`×2
13. [https://multicoin.capital/2021/03/17/the-helium-flywheel](https://multicoin.capital/2021/03/17/the-helium-flywheel) — `en`, 1,536 tokens, 0 env hits
14. [https://multicoin.capital/2018/10/09/100-trillion](https://multicoin.capital/2018/10/09/100-trillion) — `en`, 3,524 tokens, 0 env hits
15. [https://multicoin.capital/2023/08/15/the-hidden-costs-of-modular-systems](https://multicoin.capital/2023/08/15/the-hidden-costs-of-modular-systems) — `en`, 3,915 tokens, 1 env hits — keywords: `environments`×1

## Env-word breakdown (matched, in original language)

- `natural` × 3
- `environments` × 2
- `sustainable` × 1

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
