# Word Count Report: https://www.crackle.tech

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,320
- **env_word_count:** 18
- **env_orientation_raw:** 0.25%

## Multi-language alternates declared by site

- `en` → [https://crackle.tech/](https://crackle.tech/)

## Sources cited (pages crawled)

1. [https://crackle.tech/](https://crackle.tech/) — `en`, 622 tokens, 3 env hits — keywords: `sustainable`×1, `energy`×1, `waterfall`×1
2. [https://crackle.tech/about-us](https://crackle.tech/about-us) — `en`, 405 tokens, 2 env hits — keywords: `sustainable`×2
3. [https://crackle.tech/demand-partners](https://crackle.tech/demand-partners) — `en`, 508 tokens, 2 env hits — keywords: `environments`×1, `environment`×1
4. [https://crackle.tech/blogs](https://crackle.tech/blogs) — `en`, 356 tokens, 0 env hits
5. [https://crackle.tech/publishers](https://crackle.tech/publishers) — `en`, 895 tokens, 1 env hits — keywords: `natural`×1
6. [https://crackle.tech/minesweeper-privacy-policy](https://crackle.tech/minesweeper-privacy-policy) — `en`, 275 tokens, 0 env hits
7. [https://crackle.tech/user-level-pricing](https://crackle.tech/user-level-pricing) — `en`, 472 tokens, 2 env hits — keywords: `waterfall`×1, `energy`×1
8. [https://crackle.tech/case-studies](https://crackle.tech/case-studies) — `en`, 42 tokens, 0 env hits
9. [https://crackle.tech/case-studies/amar-ujala-boosts-ad-revenue-ai-powered-monetisation](https://crackle.tech/case-studies/amar-ujala-boosts-ad-revenue-ai-powered-monetisation) — `en`, 367 tokens, 1 env hits — keywords: `energy`×1
10. [https://crackle.tech/case-studies/crex-leverages-crackles-demand-to-drive-incremental-revenue-growth](https://crackle.tech/case-studies/crex-leverages-crackles-demand-to-drive-incremental-revenue-growth) — `en`, 395 tokens, 0 env hits
11. [https://crackle.tech/case-study-category/news-media](https://crackle.tech/case-study-category/news-media) — `en`, 71 tokens, 0 env hits
12. [https://crackle.tech/blog/learnings-from-adtech-conversations](https://crackle.tech/blog/learnings-from-adtech-conversations) — `en`, 799 tokens, 2 env hits — keywords: `environment`×2
13. [https://crackle.tech/blog/adtech-conversation-guy-yogev-intentional-game-design](https://crackle.tech/blog/adtech-conversation-guy-yogev-intentional-game-design) — `en`, 705 tokens, 1 env hits — keywords: `preserve`×1
14. [https://crackle.tech/blog/meet-the-expert-panel-for-the-rising-stars-awards-arcade-games](https://crackle.tech/blog/meet-the-expert-panel-for-the-rising-stars-awards-arcade-games) — `en`, 762 tokens, 2 env hits — keywords: `sustainable`×2
15. [https://crackle.tech/blog/meet-the-rising-stars-of-mobile-arcade-games](https://crackle.tech/blog/meet-the-rising-stars-of-mobile-arcade-games) — `en`, 646 tokens, 2 env hits — keywords: `energy`×2

## Env-word breakdown (matched, in original language)

- `sustainable` × 5
- `energy` × 5
- `environment` × 3
- `waterfall` × 2
- `environments` × 1
- `natural` × 1
- `preserve` × 1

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
