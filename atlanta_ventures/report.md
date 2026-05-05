# Word Count Report: https://www.atlantaventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 5,214
- **env_word_count:** 2
- **env_orientation_raw:** 0.04%

## Sources cited (pages crawled)

1. [https://atlantaventures.com/](https://atlantaventures.com/) — `en`, 336 tokens, 1 env hits — keywords: `environment`×1
2. [https://atlantaventures.com/about-us](https://atlantaventures.com/about-us) — `en`, 616 tokens, 0 env hits
3. [https://atlantaventures.com/events/healthcare-coffee-the-impact-of-leadership-on-successful-entrepreneurs](https://atlantaventures.com/events/healthcare-coffee-the-impact-of-leadership-on-successful-entrepreneurs) — `en`, 726 tokens, 1 env hits — keywords: `environments`×1
4. [https://atlantaventures.com/capital/rigor](https://atlantaventures.com/capital/rigor) — `en`, 154 tokens, 0 env hits
5. [https://atlantaventures.com/stories/tope-awotona](https://atlantaventures.com/stories/tope-awotona) — `en`, 12 tokens, 0 env hits
6. [https://atlantaventures.com/stories/kyle-porter](https://atlantaventures.com/stories/kyle-porter) — `en`, 12 tokens, 0 env hits
7. [https://atlantaventures.com/resources/healthcare](https://atlantaventures.com/resources/healthcare) — `en`, 254 tokens, 0 env hits
8. [https://atlantaventures.com/community](https://atlantaventures.com/community) — `en`, 476 tokens, 0 env hits
9. [https://atlantaventures.com/studio](https://atlantaventures.com/studio) — `en`, 693 tokens, 0 env hits
10. [https://atlantaventures.com/events](https://atlantaventures.com/events) — `en`, 476 tokens, 0 env hits
11. [https://atlantaventures.com/capital/salesloft](https://atlantaventures.com/capital/salesloft) — `en`, 121 tokens, 0 env hits
12. [https://atlantaventures.com/resources](https://atlantaventures.com/resources) — `en`, 10 tokens, 0 env hits
13. [https://atlantaventures.com/resources/news](https://atlantaventures.com/resources/news) — `en`, 1,045 tokens, 0 env hits
14. [https://atlantaventures.com/resources/stories](https://atlantaventures.com/resources/stories) — `en`, 170 tokens, 0 env hits
15. [https://atlantaventures.com/newsletter](https://atlantaventures.com/newsletter) — `en`, 113 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 1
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
