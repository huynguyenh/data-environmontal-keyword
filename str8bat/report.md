# Word Count Report: https://www.str8bat.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,823
- **env_word_count:** 4
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://str8bat.us](https://str8bat.us)

## Sources cited (pages crawled)

1. [https://str8bat.com/](https://str8bat.com/) — `en`, 909 tokens, 0 env hits
2. [https://str8bat.com/pages/about](https://str8bat.com/pages/about) — `en`, 669 tokens, 0 env hits
3. [https://str8bat.com/blogs/str8bat-scoop/the-impact-of-bat-lift-angle-in-cricket-a-game-changing-4-degrees](https://str8bat.com/blogs/str8bat-scoop/the-impact-of-bat-lift-angle-in-cricket-a-game-changing-4-degrees) — `en`, 681 tokens, 0 env hits
4. [https://str8bat.com/blogs/str8bat-scoop/know-all-about-batting-stance-tips-and-relevance](https://str8bat.com/blogs/str8bat-scoop/know-all-about-batting-stance-tips-and-relevance) — `en`, 1,804 tokens, 4 env hits — keywords: `natural`×4
5. [https://str8bat.com/blogs/str8bat-scoop/bryan-harper-masterclass-on-impact-speed-str8bat-cricket-bat-sensor](https://str8bat.com/blogs/str8bat-scoop/bryan-harper-masterclass-on-impact-speed-str8bat-cricket-bat-sensor) — `en`, 803 tokens, 0 env hits
6. [https://str8bat.com/blogs/str8bat-scoop/bryan-harper-masterclass-on-impact-pitch-map-str8bat-cricket-bat-sensor](https://str8bat.com/blogs/str8bat-scoop/bryan-harper-masterclass-on-impact-pitch-map-str8bat-cricket-bat-sensor) — `en`, 769 tokens, 0 env hits
7. [https://str8bat.com/products/velcro-stickers](https://str8bat.com/products/velcro-stickers) — `en`, 355 tokens, 0 env hits
8. [https://str8bat.com/products/str8bat-pro](https://str8bat.com/products/str8bat-pro) — `en`, 924 tokens, 0 env hits
9. [https://str8bat.com/collections/our-products](https://str8bat.com/collections/our-products) — `en`, 137 tokens, 0 env hits
10. [https://str8bat.com/products/str8bat-cricket-bat-sensor](https://str8bat.com/products/str8bat-cricket-bat-sensor) — `en`, 911 tokens, 0 env hits
11. [https://str8bat.com/pages/authorised-dealers](https://str8bat.com/pages/authorised-dealers) — `en`, 146 tokens, 0 env hits
12. [https://str8bat.com/pages/str8bat-pro](https://str8bat.com/pages/str8bat-pro) — `en`, 395 tokens, 0 env hits
13. [https://str8bat.com/blogs/str8bat-scoop/batting-stance-in-cricket-greg-chappells-tips-for-success](https://str8bat.com/blogs/str8bat-scoop/batting-stance-in-cricket-greg-chappells-tips-for-success) — `en`, 701 tokens, 0 env hits
14. [https://str8bat.com/account](https://str8bat.com/account) — `?`, 0 tokens, 0 env hits
15. [https://str8bat.com/blogs/str8bat-scoop](https://str8bat.com/blogs/str8bat-scoop) — `en`, 619 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 4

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
