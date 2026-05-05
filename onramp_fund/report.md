# Word Count Report: https://www.onrampfund.com.tw

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,524
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://onrampfund.com.tw/](https://onrampfund.com.tw/)

## Sources cited (pages crawled)

1. [https://onrampfund.com.tw/](https://onrampfund.com.tw/) — `en`, 292 tokens, 0 env hits
2. [https://onrampfund.com.tw/blog-masonry](https://onrampfund.com.tw/blog-masonry) — `en`, 490 tokens, 0 env hits
3. [https://onrampfund.com.tw/we-love-technology](https://onrampfund.com.tw/we-love-technology) — `ko`, 22 tokens, 0 env hits
4. [https://onrampfund.com.tw/2016/01/hello-world](https://onrampfund.com.tw/2016/01/hello-world) — `en`, 137 tokens, 0 env hits
5. [https://onrampfund.com.tw/2014/02/link-post](https://onrampfund.com.tw/2014/02/link-post) — `en`, 147 tokens, 0 env hits
6. [https://onrampfund.com.tw/2014/02/audio-post](https://onrampfund.com.tw/2014/02/audio-post) — `en`, 129 tokens, 0 env hits
7. [https://onrampfund.com.tw/2014/02/one-image-blog-post](https://onrampfund.com.tw/2014/02/one-image-blog-post) — `en`, 136 tokens, 0 env hits
8. [https://onrampfund.com.tw/2014/02/blog-post-with-text-only](https://onrampfund.com.tw/2014/02/blog-post-with-text-only) — `en`, 138 tokens, 0 env hits
9. [https://onrampfund.com.tw/2014/02/embed-video-blog-post-format](https://onrampfund.com.tw/2014/02/embed-video-blog-post-format) — `en`, 138 tokens, 0 env hits
10. [https://onrampfund.com.tw/2014/02/quote-post](https://onrampfund.com.tw/2014/02/quote-post) — `en`, 151 tokens, 0 env hits
11. [https://onrampfund.com.tw/2014/02/standard-blog-post-with-gallery](https://onrampfund.com.tw/2014/02/standard-blog-post-with-gallery) — `en`, 135 tokens, 0 env hits
12. [https://onrampfund.com.tw/2014/02/hello-world-2](https://onrampfund.com.tw/2014/02/hello-world-2) — `en`, 137 tokens, 0 env hits
13. [https://onrampfund.com.tw/sample-page](https://onrampfund.com.tw/sample-page) — `en`, 170 tokens, 0 env hits
14. [https://onrampfund.com.tw/home-page](https://onrampfund.com.tw/home-page) — `en`, 293 tokens, 0 env hits
15. [https://onrampfund.com.tw/why-we-are-doing-this](https://onrampfund.com.tw/why-we-are-doing-this) — `ko`, 9 tokens, 0 env hits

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
