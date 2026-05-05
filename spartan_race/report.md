# Word Count Report: https://www.spartan.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 8,255
- **env_word_count:** 19
- **env_orientation_raw:** 0.23%

## Sources cited (pages crawled)

1. [https://spartan.com/](https://spartan.com/) — `en`, 192 tokens, 0 env hits
2. [https://spartan.com/en/about/volunteers](https://spartan.com/en/about/volunteers) — `en`, 1,417 tokens, 0 env hits
3. [https://spartan.com/www.spartan.com/en/about/volunteers](https://spartan.com/www.spartan.com/en/about/volunteers) — `?`, 0 tokens, 0 env hits
4. [https://spartan.com/en/pages/service-member-discounts](https://spartan.com/en/pages/service-member-discounts) — `en`, 329 tokens, 0 env hits
5. [https://spartan.com/products/itab](https://spartan.com/products/itab) — `en`, 911 tokens, 0 env hits
6. [https://spartan.com/en/race/championships/trifecta](https://spartan.com/en/race/championships/trifecta) — `en`, 1,321 tokens, 2 env hits — keywords: `waters`×1, `energy`×1
7. [https://spartan.com/collections/customize-shop-all](https://spartan.com/collections/customize-shop-all) — `en`, 456 tokens, 0 env hits
8. [https://spartan.com/pages/nutrition](https://spartan.com/pages/nutrition) — `en`, 890 tokens, 16 env hits — keywords: `energy`×14, `natural`×1, `water`×1
9. [https://spartan.com/blogs/unbreakable-training](https://spartan.com/blogs/unbreakable-training) — `en`, 65 tokens, 0 env hits
10. [https://spartan.com/collections/obstacle-training](https://spartan.com/collections/obstacle-training) — `en`, 717 tokens, 0 env hits
11. [https://spartan.com/en/blog?category=nutrition](https://spartan.com/en/blog?category=nutrition) — `en`, 65 tokens, 0 env hits
12. [https://spartan.com/en/pages/story](https://spartan.com/en/pages/story) — `en`, 363 tokens, 0 env hits
13. [https://spartan.com/collections/womens-trail-running](https://spartan.com/collections/womens-trail-running) — `en`, 1,031 tokens, 0 env hits
14. [https://spartan.com/en/race/stadion](https://spartan.com/en/race/stadion) — `en`, 279 tokens, 1 env hits — keywords: `energy`×1
15. [https://spartan.com/en/race/find-race?parser-what=new&what=DEKAFITDEKAFITUltra&what=DEKASTRONGMILEATLAS](https://spartan.com/en/race/find-race?parser-what=new&what=DEKAFITDEKAFITUltra&what=DEKASTRONGMILEATLAS) — `en`, 219 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 16
- `waters` × 1
- `natural` × 1
- `water` × 1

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
