# Word Count Report: https://blueminds-company.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** de, en (primary: `de`)
- **translated:** 0
- **total_word_count:** 10,354
- **env_word_count:** 43
- **env_orientation_raw:** 0.42%

## Multi-language alternates declared by site

- `de` → [https://www.blueminds-company.com/](https://www.blueminds-company.com/)
- `en` → [https://www.blueminds-company.com/?lang=en](https://www.blueminds-company.com/?lang=en)

## Sources cited (pages crawled)

1. [https://blueminds-company.com/](https://blueminds-company.com/) — `de`, 640 tokens, 3 env hits — keywords: `energy`×3
2. [https://blueminds-company.com/about](https://blueminds-company.com/about) — `de`, 688 tokens, 0 env hits
3. [https://blueminds-company.com/about?lang=en](https://blueminds-company.com/about?lang=en) — `en`, 657 tokens, 12 env hits — keywords: `energy`×8, `sustainable`×2, `sustainability`×1, `emissions`×1
4. [https://blueminds-company.com/media](https://blueminds-company.com/media) — `de`, 438 tokens, 3 env hits — keywords: `energy`×3
5. [https://blueminds-company.com/datenschutz](https://blueminds-company.com/datenschutz) — `de`, 2,694 tokens, 0 env hits
6. [https://blueminds-company.com/ecosystem](https://blueminds-company.com/ecosystem) — `de`, 2,013 tokens, 19 env hits — keywords: `energy`×11, `solar-glas`×2, `solarzellen`×1, `solarglas-produzenten`×1, `climate`×1, `emission`×1, `recycling`×1, `solarunternehmen`×1
7. [https://blueminds-company.com/expertise](https://blueminds-company.com/expertise) — `de`, 539 tokens, 0 env hits
8. [https://blueminds-company.com/kontakt](https://blueminds-company.com/kontakt) — `de`, 69 tokens, 0 env hits
9. [https://blueminds-company.com/?lang=en](https://blueminds-company.com/?lang=en) — `en`, 620 tokens, 3 env hits — keywords: `energy`×3
10. [https://blueminds-company.com/impressum](https://blueminds-company.com/impressum) — `de`, 273 tokens, 0 env hits
11. [https://blueminds-company.com/karriere](https://blueminds-company.com/karriere) — `de`, 59 tokens, 0 env hits
12. [https://blueminds-company.com/der-blaue-salon](https://blueminds-company.com/der-blaue-salon) — `de`, 354 tokens, 2 env hits — keywords: `solar`×1, `energy`×1
13. [https://blueminds-company.com/galerie-der-blaue-salon](https://blueminds-company.com/galerie-der-blaue-salon) — `de`, 159 tokens, 0 env hits
14. [https://blueminds-company.com/the-blue-minds-company](https://blueminds-company.com/the-blue-minds-company) — `de`, 543 tokens, 0 env hits
15. [https://blueminds-company.com/greentech-blue-minds-innovation-launcht-innovative-energiemanagement-software](https://blueminds-company.com/greentech-blue-minds-innovation-launcht-innovative-energiemanagement-software) — `de`, 608 tokens, 1 env hits — keywords: `energy`×1

## Env-word breakdown (matched, in original language)

- `energy` × 30
- `sustainable` × 2
- `solar-glas` × 2
- `sustainability` × 1
- `emissions` × 1
- `solarzellen` × 1
- `solarglas-produzenten` × 1
- `climate` × 1
- `emission` × 1
- `recycling` × 1
- `solarunternehmen` × 1
- `solar` × 1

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
