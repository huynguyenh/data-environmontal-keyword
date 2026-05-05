# Word Count Report: https://www.rybit.io

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en, it (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,631
- **env_word_count:** 9
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://www.rybit.io/uk](https://www.rybit.io/uk)
- `it` → [https://www.rybit.io/it](https://www.rybit.io/it)

## Sources cited (pages crawled)

1. [https://rybit.io/us](https://rybit.io/us) — `en`, 505 tokens, 0 env hits
2. [https://rybit.io/us/about-us](https://rybit.io/us/about-us) — `en`, 360 tokens, 0 env hits
3. [https://rybit.io/uk/about-us](https://rybit.io/uk/about-us) — `en`, 316 tokens, 0 env hits
4. [https://rybit.io/it/about-us](https://rybit.io/it/about-us) — `en`, 360 tokens, 0 env hits
5. [https://rybit.io/us/test-or-archive/technology](https://rybit.io/us/test-or-archive/technology) — `?`, 0 tokens, 0 env hits
6. [https://rybit.io/us/bike-overview?types=Commute](https://rybit.io/us/bike-overview?types=Commute) — `en`, 223 tokens, 0 env hits
7. [https://rybit.io/us/bike-overview?types=Delivery](https://rybit.io/us/bike-overview?types=Delivery) — `en`, 223 tokens, 0 env hits
8. [https://rybit.io/us/for-business/corporate](https://rybit.io/us/for-business/corporate) — `en`, 786 tokens, 3 env hits — keywords: `carbon`×2, `emissions`×1
9. [https://rybit.io/us/partners/ucsf](https://rybit.io/us/partners/ucsf) — `en`, 1,148 tokens, 2 env hits — keywords: `carbon`×2
10. [https://rybit.io/us/partners/samsung](https://rybit.io/us/partners/samsung) — `en`, 1,481 tokens, 2 env hits — keywords: `carbon`×2
11. [https://rybit.io/us/partners/rxr-bike-program](https://rybit.io/us/partners/rxr-bike-program) — `en`, 1,484 tokens, 2 env hits — keywords: `carbon`×2
12. [https://rybit.io/for-business/bike-rental](https://rybit.io/for-business/bike-rental) — `en`, 581 tokens, 0 env hits
13. [https://rybit.io/uk/partners/salesforce-bike-program](https://rybit.io/uk/partners/salesforce-bike-program) — `en`, 1,370 tokens, 0 env hits
14. [https://rybit.io/us/bikes/vanmoof-s4](https://rybit.io/us/bikes/vanmoof-s4) — `en`, 768 tokens, 0 env hits
15. [https://rybit.io/uk/partners/personal-subscription](https://rybit.io/uk/partners/personal-subscription) — `en`, 1,026 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `carbon` × 8
- `emissions` × 1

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
