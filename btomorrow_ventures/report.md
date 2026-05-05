# Word Count Report: https://www.btomorrowv.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 5,566
- **env_word_count:** 33
- **env_orientation_raw:** 0.59%

## Sources cited (pages crawled)

1. [https://btomorrowv.com/](https://btomorrowv.com/) — `en`, 362 tokens, 3 env hits — keywords: `sustainable`×1, `water`×1, `sustainability`×1
2. [https://btomorrowv.com/about-btv](https://btomorrowv.com/about-btv) — `en`, 806 tokens, 6 env hits — keywords: `sustainability`×3, `sustainable`×2, `waste`×1
3. [https://btomorrowv.com/esg-lab](https://btomorrowv.com/esg-lab) — `en`, 362 tokens, 3 env hits — keywords: `sustainable`×1, `water`×1, `sustainability`×1
4. [https://btomorrowv.com/our-portfolio](https://btomorrowv.com/our-portfolio) — `en`, 682 tokens, 11 env hits — keywords: `sustainability`×4, `water`×3, `sustainable`×2, `natural`×2
5. [https://btomorrowv.com/our-team](https://btomorrowv.com/our-team) — `en`, 1,401 tokens, 2 env hits — keywords: `environment`×1, `sustainable`×1
6. [https://btomorrowv.com/futures-lab](https://btomorrowv.com/futures-lab) — `en`, 362 tokens, 3 env hits — keywords: `sustainable`×1, `water`×1, `sustainability`×1
7. [https://btomorrowv.com/news](https://btomorrowv.com/news) — `en`, 520 tokens, 1 env hits — keywords: `water`×1
8. [https://btomorrowv.com/consumer-delight-lab](https://btomorrowv.com/consumer-delight-lab) — `en`, 362 tokens, 3 env hits — keywords: `sustainable`×1, `water`×1, `sustainability`×1
9. [https://btomorrowv.com/blog-articles/new-investment-hesperos-the-original-human-on-a-chip-company](https://btomorrowv.com/blog-articles/new-investment-hesperos-the-original-human-on-a-chip-company) — `en`, 123 tokens, 0 env hits
10. [https://btomorrowv.com/blog-articles/new-investment-one-five-ai-powered-packaging-solutions](https://btomorrowv.com/blog-articles/new-investment-one-five-ai-powered-packaging-solutions) — `en`, 118 tokens, 1 env hits — keywords: `sustainability`×1
11. [https://btomorrowv.com/blog-articles/a-seasonal-greeting-from-our-md](https://btomorrowv.com/blog-articles/a-seasonal-greeting-from-our-md) — `en`, 111 tokens, 0 env hits
12. [https://btomorrowv.com/blog-articles/a-seasonal-message-from-our-md](https://btomorrowv.com/blog-articles/a-seasonal-message-from-our-md) — `en`, 111 tokens, 0 env hits
13. [https://btomorrowv.com/blog-articles/a-seasonal-message-from-our-md-2024](https://btomorrowv.com/blog-articles/a-seasonal-message-from-our-md-2024) — `en`, 112 tokens, 0 env hits
14. [https://btomorrowv.com/blog-articles/prepare-for-impact-btvs-new-programme-for-positive-meaningful-impact](https://btomorrowv.com/blog-articles/prepare-for-impact-btvs-new-programme-for-positive-meaningful-impact) — `?`, 0 tokens, 0 env hits
15. [https://btomorrowv.com/blog-articles/a-shot-of-innovation-more-labs](https://btomorrowv.com/blog-articles/a-shot-of-innovation-more-labs) — `en`, 134 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 12
- `sustainable` × 9
- `water` × 8
- `natural` × 2
- `waste` × 1
- `environment` × 1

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
