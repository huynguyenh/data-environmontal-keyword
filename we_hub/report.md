# Word Count Report: https://wehub.telangana.gov.in

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,415
- **env_word_count:** 10
- **env_orientation_raw:** 0.23%

## Multi-language alternates declared by site

- `en` → [https://wehub.telangana.gov.in/](https://wehub.telangana.gov.in/)

## Sources cited (pages crawled)

1. [https://wehub.telangana.gov.in/](https://wehub.telangana.gov.in/) — `en`, 382 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://wehub.telangana.gov.in/about](https://wehub.telangana.gov.in/about) — `en`, 245 tokens, 0 env hits
3. [https://wehub.telangana.gov.in/about-us](https://wehub.telangana.gov.in/about-us) — `en`, 245 tokens, 0 env hits
4. [https://wehub.telangana.gov.in/urban-tech-innovation](https://wehub.telangana.gov.in/urban-tech-innovation) — `?`, 0 tokens, 0 env hits
5. [https://wehub.telangana.gov.in/we-foundher](https://wehub.telangana.gov.in/we-foundher) — `en`, 254 tokens, 0 env hits
6. [https://wehub.telangana.gov.in/urban-innovation](https://wehub.telangana.gov.in/urban-innovation) — `en`, 1,335 tokens, 3 env hits — keywords: `sustainable`×2, `sustainability`×1
7. [https://wehub.telangana.gov.in/sie](https://wehub.telangana.gov.in/sie) — `en`, 1,629 tokens, 5 env hits — keywords: `sustainable`×4, `environmental`×1
8. [https://wehub.telangana.gov.in/sie-newsletter](https://wehub.telangana.gov.in/sie-newsletter) — `en`, 13 tokens, 0 env hits
9. [https://wehub.telangana.gov.in/our-services](https://wehub.telangana.gov.in/our-services) — `en`, 251 tokens, 1 env hits — keywords: `sustainability`×1
10. [https://wehub.telangana.gov.in/get-involved](https://wehub.telangana.gov.in/get-involved) — `en`, 10 tokens, 0 env hits
11. [https://wehub.telangana.gov.in/co-working](https://wehub.telangana.gov.in/co-working) — `en`, 10 tokens, 0 env hits
12. [https://wehub.telangana.gov.in/partner-with-us](https://wehub.telangana.gov.in/partner-with-us) — `en`, 11 tokens, 0 env hits
13. [https://wehub.telangana.gov.in/recommend-a-changemaker](https://wehub.telangana.gov.in/recommend-a-changemaker) — `en`, 11 tokens, 0 env hits
14. [https://wehub.telangana.gov.in/stories](https://wehub.telangana.gov.in/stories) — `en`, 9 tokens, 0 env hits
15. [https://wehub.telangana.gov.in/our-work](https://wehub.telangana.gov.in/our-work) — `en`, 10 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 7
- `sustainability` × 2
- `environmental` × 1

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
