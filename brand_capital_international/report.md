# Word Count Report: https://www.brandcapitalus.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,487
- **env_word_count:** 5
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://brandcapitalus.com/](https://brandcapitalus.com/)

## Sources cited (pages crawled)

1. [https://brandcapitalus.com/](https://brandcapitalus.com/) — `en`, 399 tokens, 0 env hits
2. [https://brandcapitalus.com/about](https://brandcapitalus.com/about) — `en`, 409 tokens, 0 env hits
3. [https://brandcapitalus.com/self-reliant-india-regulatory-and-legal-environment](https://brandcapitalus.com/self-reliant-india-regulatory-and-legal-environment) — `en`, 134 tokens, 2 env hits — keywords: `environment`×2
4. [https://brandcapitalus.com/blog-feed](https://brandcapitalus.com/blog-feed) — `en`, 1,123 tokens, 0 env hits
5. [https://brandcapitalus.com/thinkindia-2021](https://brandcapitalus.com/thinkindia-2021) — `en`, 697 tokens, 0 env hits
6. [https://brandcapitalus.com/digital-campaigns](https://brandcapitalus.com/digital-campaigns) — `en`, 170 tokens, 0 env hits
7. [https://brandcapitalus.com/portfolio](https://brandcapitalus.com/portfolio) — `en`, 306 tokens, 0 env hits
8. [https://brandcapitalus.com/print](https://brandcapitalus.com/print) — `en`, 188 tokens, 0 env hits
9. [https://brandcapitalus.com/index](https://brandcapitalus.com/index) — `en`, 399 tokens, 0 env hits
10. [https://brandcapitalus.com/gallery-2](https://brandcapitalus.com/gallery-2) — `en`, 606 tokens, 0 env hits
11. [https://brandcapitalus.com/podcast](https://brandcapitalus.com/podcast) — `en`, 1,593 tokens, 2 env hits — keywords: `environment`×1, `water`×1
12. [https://brandcapitalus.com/brand-capital-international-invests-in-digital-health-company-tali-digital-limited](https://brandcapitalus.com/brand-capital-international-invests-in-digital-health-company-tali-digital-limited) — `en`, 815 tokens, 0 env hits
13. [https://brandcapitalus.com/influencer-campaigns](https://brandcapitalus.com/influencer-campaigns) — `en`, 160 tokens, 0 env hits
14. [https://brandcapitalus.com/three-unicorns-who-disrupted-india](https://brandcapitalus.com/three-unicorns-who-disrupted-india) — `en`, 744 tokens, 1 env hits — keywords: `recharge`×1
15. [https://brandcapitalus.com/everyday-is-a-winding-road-14611](https://brandcapitalus.com/everyday-is-a-winding-road-14611) — `en`, 744 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `water` × 1
- `recharge` × 1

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
