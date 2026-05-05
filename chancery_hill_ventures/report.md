# Word Count Report: https://chanceryhillventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 11
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,955
- **env_word_count:** 2
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://chanceryhillventures.com/](https://chanceryhillventures.com/)

## Sources cited (pages crawled)

1. [https://chanceryhillventures.com/](https://chanceryhillventures.com/) — `en`, 176 tokens, 0 env hits
2. [https://chanceryhillventures.com/services](https://chanceryhillventures.com/services) — `en`, 228 tokens, 0 env hits
3. [https://chanceryhillventures.com/profile/cf350525-2ad7-4970-ada4-e564918e2bae/profile](https://chanceryhillventures.com/profile/cf350525-2ad7-4970-ada4-e564918e2bae/profile) — `en`, 1 tokens, 0 env hits
4. [https://chanceryhillventures.com/people](https://chanceryhillventures.com/people) — `en`, 27 tokens, 0 env hits
5. [https://chanceryhillventures.com/profile/b1bf069b-2b91-402a-b383-5adbd511fc84/profile](https://chanceryhillventures.com/profile/b1bf069b-2b91-402a-b383-5adbd511fc84/profile) — `en`, 1 tokens, 0 env hits
6. [https://chanceryhillventures.com/blog](https://chanceryhillventures.com/blog) — `en`, 176 tokens, 0 env hits
7. [https://chanceryhillventures.com/home](https://chanceryhillventures.com/home) — `en`, 13 tokens, 0 env hits
8. [https://chanceryhillventures.com/justin-lean](https://chanceryhillventures.com/justin-lean) — `en`, 137 tokens, 1 env hits — keywords: `energy`×1
9. [https://chanceryhillventures.com/ryan-lee](https://chanceryhillventures.com/ryan-lee) — `en`, 140 tokens, 0 env hits
10. [https://chanceryhillventures.com/insights/capital-trust-group-and-chancery-hill-ventures-launch-a-partnership-to-promote-thai-businesses](https://chanceryhillventures.com/insights/capital-trust-group-and-chancery-hill-ventures-launch-a-partnership-to-promote-thai-businesses) — `en`, 159 tokens, 0 env hits
11. [https://chanceryhillventures.com/insights/establishing-a-family-office-in-singapore](https://chanceryhillventures.com/insights/establishing-a-family-office-in-singapore) — `en`, 1,897 tokens, 1 env hits — keywords: `environment`×1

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
