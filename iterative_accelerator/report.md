# Word Count Report: https://www.iterative.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 24,748
- **env_word_count:** 14
- **env_orientation_raw:** 0.06%

## Sources cited (pages crawled)

1. [https://iterative.vc/](https://iterative.vc/) — `en`, 1,387 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://iterative.vc/about](https://iterative.vc/about) — `en`, 833 tokens, 0 env hits
3. [https://iterative.vc/post/5-things-founders-need-to-know-about-fundraising-in-sea-during-a-market-downturn](https://iterative.vc/post/5-things-founders-need-to-know-about-fundraising-in-sea-during-a-market-downturn) — `en`, 2,206 tokens, 2 env hits — keywords: `climate`×1, `environment`×1
4. [https://iterative.vc/post/8-things-about-office-hours-you-probably-didnt-know-about](https://iterative.vc/post/8-things-about-office-hours-you-probably-didnt-know-about) — `en`, 1,639 tokens, 0 env hits
5. [https://iterative.vc/post/early-admission-and-pre-batch-office-hours-for-summer-2024](https://iterative.vc/post/early-admission-and-pre-batch-office-hours-for-summer-2024) — `en`, 880 tokens, 1 env hits — keywords: `waste`×1
6. [https://iterative.vc/post/founders-share-the-most-surprising-thing-about-being-a-founder](https://iterative.vc/post/founders-share-the-most-surprising-thing-about-being-a-founder) — `en`, 1,356 tokens, 1 env hits — keywords: `energy`×1
7. [https://iterative.vc/post/sea-checks-1-submission-12-investors](https://iterative.vc/post/sea-checks-1-submission-12-investors) — `en`, 679 tokens, 1 env hits — keywords: `environment`×1
8. [https://iterative.vc/frequently-asked-questions](https://iterative.vc/frequently-asked-questions) — `en`, 3,079 tokens, 0 env hits
9. [https://iterative.vc/recommend](https://iterative.vc/recommend) — `en`, 241 tokens, 0 env hits
10. [https://iterative.vc/team](https://iterative.vc/team) — `en`, 2,434 tokens, 2 env hits — keywords: `environments`×2
11. [https://iterative.vc/post/iterative-scale-program](https://iterative.vc/post/iterative-scale-program) — `en`, 1,291 tokens, 0 env hits
12. [https://iterative.vc/blog](https://iterative.vc/blog) — `en`, 1,876 tokens, 0 env hits
13. [https://iterative.vc/demoday](https://iterative.vc/demoday) — `en`, 1,378 tokens, 0 env hits
14. [https://iterative.vc/what-happens-at-orientation](https://iterative.vc/what-happens-at-orientation) — `en`, 3,466 tokens, 3 env hits — keywords: `energy`×2, `environment`×1
15. [https://iterative.vc/post/meet-the-summer-2025-batch](https://iterative.vc/post/meet-the-summer-2025-batch) — `en`, 2,003 tokens, 3 env hits — keywords: `sustainability`×3

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `energy` × 3
- `sustainability` × 3
- `environments` × 2
- `sustainable` × 1
- `climate` × 1
- `waste` × 1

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
