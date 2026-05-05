# Word Count Report: https://www.justdelegate.co

## Summary

- **crawl_status:** partial
- **pages_crawled:** 11
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 2,049
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Sources cited (pages crawled)

1. [https://justdelegate.co/](https://justdelegate.co/) — `en`, 409 tokens, 0 env hits
2. [https://justdelegate.co/search_q=Tim's Fine Catering Services](https://justdelegate.co/search_q=Tim's Fine Catering Services) — `en`, 72 tokens, 0 env hits
3. [https://justdelegate.co/vendors/featured-vendors?page=1](https://justdelegate.co/vendors/featured-vendors?page=1) — `?`, 0 tokens, 0 env hits
4. [https://justdelegate.co/search_q=Smittenpixels Photography](https://justdelegate.co/search_q=Smittenpixels Photography) — `en`, 69 tokens, 0 env hits
5. [https://justdelegate.co/inspiration?page=1&event_type=wedding-wedding-day](https://justdelegate.co/inspiration?page=1&event_type=wedding-wedding-day) — `en`, 118 tokens, 0 env hits
6. [https://justdelegate.co/about](https://justdelegate.co/about) — `en`, 644 tokens, 0 env hits
7. [https://justdelegate.co/search?q=Matchaya](https://justdelegate.co/search?q=Matchaya) — `?`, 0 tokens, 0 env hits
8. [https://justdelegate.co/store/exclusives](https://justdelegate.co/store/exclusives) — `en`, 71 tokens, 0 env hits
9. [https://justdelegate.co/inspiration?page=1&event_type=wedding-wedding-photography](https://justdelegate.co/inspiration?page=1&event_type=wedding-wedding-photography) — `en`, 118 tokens, 0 env hits
10. [https://justdelegate.co/search?q=Milk+and+Honey+Event+Design](https://justdelegate.co/search?q=Milk+and+Honey+Event+Design) — `?`, 0 tokens, 0 env hits
11. [https://justdelegate.co/store/promotion](https://justdelegate.co/store/promotion) — `en`, 162 tokens, 0 env hits
12. [https://justdelegate.co/inspiration?page=1&event_type=personal-birthday](https://justdelegate.co/inspiration?page=1&event_type=personal-birthday) — `en`, 118 tokens, 0 env hits
13. [https://justdelegate.co/our-story](https://justdelegate.co/our-story) — `en`, 150 tokens, 0 env hits
14. [https://justdelegate.co/search_q=lace+n+skin](https://justdelegate.co/search_q=lace+n+skin) — `?`, 0 tokens, 0 env hits
15. [https://justdelegate.co/inspiration?page=1](https://justdelegate.co/inspiration?page=1) — `en`, 118 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

_No environmental keywords detected._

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
