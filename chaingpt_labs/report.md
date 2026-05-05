# Word Count Report: https://labs.chaingpt.org

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,064
- **env_word_count:** 21
- **env_orientation_raw:** 0.16%

## Multi-language alternates declared by site

- `en` → [https://labs.chaingpt.org/](https://labs.chaingpt.org/)

## Sources cited (pages crawled)

1. [https://labs.chaingpt.org/](https://labs.chaingpt.org/) — `en`, 1,816 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://labs.chaingpt.org/blogs](https://labs.chaingpt.org/blogs) — `en`, 518 tokens, 0 env hits
3. [https://labs.chaingpt.org/apply](https://labs.chaingpt.org/apply) — `en`, 63 tokens, 0 env hits
4. [https://labs.chaingpt.org/portfolio](https://labs.chaingpt.org/portfolio) — `en`, 389 tokens, 0 env hits
5. [https://labs.chaingpt.org/blog/the-truth-about-airdrops-and-why-most-founders-get-them-wrong](https://labs.chaingpt.org/blog/the-truth-about-airdrops-and-why-most-founders-get-them-wrong) — `en`, 1,350 tokens, 2 env hits — keywords: `sustainable`×2
6. [https://labs.chaingpt.org/blog/whitebridge-ai-agents-network-redefining-decentralized-people-data-intelligence-with-ai-agents](https://labs.chaingpt.org/blog/whitebridge-ai-agents-network-redefining-decentralized-people-data-intelligence-with-ai-agents) — `en`, 1,443 tokens, 2 env hits — keywords: `sustainable`×2
7. [https://labs.chaingpt.org/blog/how-our-incubations-leverage-the-1m-chaingpt-grant-program](https://labs.chaingpt.org/blog/how-our-incubations-leverage-the-1m-chaingpt-grant-program) — `en`, 1,295 tokens, 2 env hits — keywords: `environment`×1, `sustainable`×1
8. [https://labs.chaingpt.org/apply?utm_source=LinkedIn&utm_medium=social&utm_campaign=apply](https://labs.chaingpt.org/apply?utm_source=LinkedIn&utm_medium=social&utm_campaign=apply) — `en`, 63 tokens, 0 env hits
9. [https://labs.chaingpt.org/blog/inside-look-behind-the-scenes-at-chaingpt-labs](https://labs.chaingpt.org/blog/inside-look-behind-the-scenes-at-chaingpt-labs) — `en`, 1,490 tokens, 1 env hits — keywords: `sustainable`×1
10. [https://labs.chaingpt.org/portfolio/bubble-maps](https://labs.chaingpt.org/portfolio/bubble-maps) — `en`, 701 tokens, 1 env hits — keywords: `sustainable`×1
11. [https://labs.chaingpt.org/portfolio/chaingpt-ai](https://labs.chaingpt.org/portfolio/chaingpt-ai) — `en`, 687 tokens, 1 env hits — keywords: `sustainable`×1
12. [https://labs.chaingpt.org/portfolio/solidus-ai-tech-4e4c0](https://labs.chaingpt.org/portfolio/solidus-ai-tech-4e4c0) — `en`, 678 tokens, 5 env hits — keywords: `eco-friendly`×2, `sustainable`×2, `sustainability`×1
13. [https://labs.chaingpt.org/portfolio/redbelly](https://labs.chaingpt.org/portfolio/redbelly) — `en`, 654 tokens, 1 env hits — keywords: `sustainable`×1
14. [https://labs.chaingpt.org/portfolio/kima](https://labs.chaingpt.org/portfolio/kima) — `en`, 657 tokens, 1 env hits — keywords: `sustainable`×1
15. [https://labs.chaingpt.org/blog/depined-joins-chaingpt-labs-the-most-lucrative-depin-in-the-ecosystem](https://labs.chaingpt.org/blog/depined-joins-chaingpt-labs-the-most-lucrative-depin-in-the-ecosystem) — `en`, 1,260 tokens, 4 env hits — keywords: `sustainable`×3, `environments`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 16
- `eco-friendly` × 2
- `environment` × 1
- `sustainability` × 1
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
