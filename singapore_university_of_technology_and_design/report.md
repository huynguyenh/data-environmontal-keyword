# Word Count Report: https://www.sutd.edu.sg

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,093
- **env_word_count:** 19
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `en` → [https://sutd.edu.sg/](https://sutd.edu.sg/)

## Sources cited (pages crawled)

1. [https://sutd.edu.sg/](https://sutd.edu.sg/) — `en`, 800 tokens, 1 env hits — keywords: `sustainability`×1
2. [https://sutd.edu.sg/about/partnering-with-sutd/giving](https://sutd.edu.sg/about/partnering-with-sutd/giving) — `en`, 233 tokens, 0 env hits
3. [https://sutd.edu.sg/about/happenings/achievements](https://sutd.edu.sg/about/happenings/achievements) — `en`, 666 tokens, 2 env hits — keywords: `environmental`×1, `air`×1
4. [https://sutd.edu.sg/admissions/academy](https://sutd.edu.sg/admissions/academy) — `en`, 772 tokens, 1 env hits — keywords: `environments`×1
5. [https://sutd.edu.sg/about/happenings](https://sutd.edu.sg/about/happenings) — `en`, 894 tokens, 0 env hits
6. [https://sutd.edu.sg/Admissions/Graduate](https://sutd.edu.sg/Admissions/Graduate) — `en`, 862 tokens, 2 env hits — keywords: `water`×1, `environment`×1
7. [https://sutd.edu.sg/Admissions/Undergraduate](https://sutd.edu.sg/Admissions/Undergraduate) — `en`, 870 tokens, 0 env hits
8. [https://sutd.edu.sg/admissions/undergraduate](https://sutd.edu.sg/admissions/undergraduate) — `en`, 870 tokens, 0 env hits
9. [https://sutd.edu.sg/about](https://sutd.edu.sg/about) — `en`, 354 tokens, 3 env hits — keywords: `environment`×2, `sustainability`×1
10. [https://sutd.edu.sg/admissions](https://sutd.edu.sg/admissions) — `en`, 752 tokens, 5 env hits — keywords: `environment`×3, `sustainable`×2
11. [https://sutd.edu.sg/about/at-a-glance](https://sutd.edu.sg/about/at-a-glance) — `en`, 227 tokens, 0 env hits
12. [https://sutd.edu.sg/about/design-ai](https://sutd.edu.sg/about/design-ai) — `en`, 1,304 tokens, 3 env hits — keywords: `environment`×2, `sustainable`×1
13. [https://sutd.edu.sg/about/publications](https://sutd.edu.sg/about/publications) — `en`, 330 tokens, 0 env hits
14. [https://sutd.edu.sg/about/happenings/events](https://sutd.edu.sg/about/happenings/events) — `en`, 297 tokens, 0 env hits
15. [https://sutd.edu.sg/admissions/graduate/masters](https://sutd.edu.sg/admissions/graduate/masters) — `en`, 862 tokens, 2 env hits — keywords: `water`×1, `environment`×1

## Env-word breakdown (matched, in original language)

- `environment` × 9
- `sustainable` × 3
- `sustainability` × 2
- `water` × 2
- `environmental` × 1
- `air` × 1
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
