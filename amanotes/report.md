# Word Count Report: https://www.amanotes.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,201
- **env_word_count:** 2
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://amanotes.com/](https://amanotes.com/)

## Sources cited (pages crawled)

1. [https://amanotes.com/](https://amanotes.com/) — `en`, 60 tokens, 0 env hits
2. [https://amanotes.com/post/ama-beats-1-newsletter-about-the-business-of-music-tech](https://amanotes.com/post/ama-beats-1-newsletter-about-the-business-of-music-tech) — `en`, 95 tokens, 0 env hits
3. [https://amanotes.com/post/thefatratsongsinamanotesgame](https://amanotes.com/post/thefatratsongsinamanotesgame) — `en`, 611 tokens, 0 env hits
4. [https://amanotes.com/post/5-things-you-probably-didn-t-know-about-the-music-specialist-position-at-amanotes](https://amanotes.com/post/5-things-you-probably-didn-t-know-about-the-music-specialist-position-at-amanotes) — `en`, 472 tokens, 0 env hits
5. [https://amanotes.com/products](https://amanotes.com/products) — `en`, 134 tokens, 0 env hits
6. [https://amanotes.com/blog](https://amanotes.com/blog) — `en`, 384 tokens, 0 env hits
7. [https://amanotes.com/copyright](https://amanotes.com/copyright) — `en`, 1,363 tokens, 0 env hits
8. [https://amanotes.com/community-guidelines](https://amanotes.com/community-guidelines) — `en`, 1,846 tokens, 0 env hits
9. [https://amanotes.com/post/magic-tiles-3-to-feature-edm-star-thefatrat](https://amanotes.com/post/magic-tiles-3-to-feature-edm-star-thefatrat) — `en`, 234 tokens, 0 env hits
10. [https://amanotes.com/post/music-ai-how-to-transfer-100k-songs-in-a-product](https://amanotes.com/post/music-ai-how-to-transfer-100k-songs-in-a-product) — `en`, 816 tokens, 1 env hits — keywords: `energy`×1
11. [https://amanotes.com/post/the-importance-of-magic-tiles-3-facebook-group-community-in-bolstering-the-success-of-the-product](https://amanotes.com/post/the-importance-of-magic-tiles-3-facebook-group-community-in-bolstering-the-success-of-the-product) — `en`, 668 tokens, 0 env hits
12. [https://amanotes.com/post/the-secret-to-a-happier-healthier-and-more-productive-workforce](https://amanotes.com/post/the-secret-to-a-happier-healthier-and-more-productive-workforce) — `en`, 549 tokens, 1 env hits — keywords: `environment`×1
13. [https://amanotes.com/post/data-observability-and-5-pillars-to-build-a-reliable-data-platform](https://amanotes.com/post/data-observability-and-5-pillars-to-build-a-reliable-data-platform) — `en`, 1,270 tokens, 0 env hits
14. [https://amanotes.com/post/carl-cox-releases-exclusive-track-in-magic-tiles-3](https://amanotes.com/post/carl-cox-releases-exclusive-track-in-magic-tiles-3) — `en`, 264 tokens, 0 env hits
15. [https://amanotes.com/post/the-very-first-musicgamingcon-event-powered-by-amanotes-is-here](https://amanotes.com/post/the-very-first-musicgamingcon-event-powered-by-amanotes-is-here) — `en`, 435 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 1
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
