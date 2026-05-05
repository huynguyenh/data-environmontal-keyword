# Word Count Report: https://patron.fund

## Summary

- **crawl_status:** success
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,586
- **env_word_count:** 8
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://patron.fund/](https://patron.fund/)

## Sources cited (pages crawled)

1. [https://patron.fund/](https://patron.fund/) — `en`, 665 tokens, 0 env hits
2. [https://patron.fund/blog](https://patron.fund/blog) — `tl`, 3 tokens, 0 env hits
3. [https://patron.fund/portfolio](https://patron.fund/portfolio) — `en`, 92 tokens, 0 env hits
4. [https://patron.fund/null](https://patron.fund/null) — `unknown`, 0 tokens, 0 env hits
5. [https://patron.fund/consumerwellnesssummit](https://patron.fund/consumerwellnesssummit) — `en`, 1,377 tokens, 0 env hits
6. [https://patron.fund/blog/we-are-investing-in-sweatpals](https://patron.fund/blog/we-are-investing-in-sweatpals) — `en`, 397 tokens, 0 env hits
7. [https://patron.fund/blog/announcing-patron-fund-ii](https://patron.fund/blog/announcing-patron-fund-ii) — `en`, 218 tokens, 0 env hits
8. [https://patron.fund/blog/toward-computational-taste-llms-aesthetics-judgment](https://patron.fund/blog/toward-computational-taste-llms-aesthetics-judgment) — `en`, 1,674 tokens, 0 env hits
9. [https://patron.fund/blog/the-ai-native-shopping-opportunity](https://patron.fund/blog/the-ai-native-shopping-opportunity) — `en`, 1,385 tokens, 0 env hits
10. [https://patron.fund/blog/future-relationship-tech](https://patron.fund/blog/future-relationship-tech) — `en`, 799 tokens, 0 env hits
11. [https://patron.fund/blog/our-investment-in-flint](https://patron.fund/blog/our-investment-in-flint) — `en`, 486 tokens, 1 env hits — keywords: `climate`×1
12. [https://patron.fund/blog/discord-a-founders-guide](https://patron.fund/blog/discord-a-founders-guide) — `en`, 1,611 tokens, 3 env hits — keywords: `watermark`×3
13. [https://patron.fund/blog/our-investment-in-chronicle-studios](https://patron.fund/blog/our-investment-in-chronicle-studios) — `en`, 450 tokens, 0 env hits
14. [https://patron.fund/blog/peptides](https://patron.fund/blog/peptides) — `en`, 1,429 tokens, 4 env hits — keywords: `energy`×3, `erode`×1

## Env-word breakdown (matched, in original language)

- `watermark` × 3
- `energy` × 3
- `climate` × 1
- `erode` × 1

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
