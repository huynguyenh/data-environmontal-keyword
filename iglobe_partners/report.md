# Word Count Report: https://www.iglobepartners.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,971
- **env_word_count:** 8
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://iglobepartners.com/](https://iglobepartners.com/)

## Sources cited (pages crawled)

1. [https://iglobepartners.com/](https://iglobepartners.com/) — `en`, 424 tokens, 2 env hits — keywords: `energy`×1, `sustainable`×1
2. [https://iglobepartners.com/about](https://iglobepartners.com/about) — `en`, 536 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://iglobepartners.com/expansion-and-exposure-iglobe-talks-about-the-traits-necessary-to-succeed-in-local-markets](https://iglobepartners.com/expansion-and-exposure-iglobe-talks-about-the-traits-necessary-to-succeed-in-local-markets) — `en`, 54 tokens, 0 env hits
4. [https://iglobepartners.com/insights](https://iglobepartners.com/insights) — `en`, 382 tokens, 0 env hits
5. [https://iglobepartners.com/news](https://iglobepartners.com/news) — `en`, 2,899 tokens, 0 env hits
6. [https://iglobepartners.com/team](https://iglobepartners.com/team) — `en`, 1,197 tokens, 1 env hits — keywords: `energy`×1
7. [https://iglobepartners.com/portfolio](https://iglobepartners.com/portfolio) — `en`, 635 tokens, 2 env hits — keywords: `energy`×1, `sustainable`×1
8. [https://iglobepartners.com/perspective/news](https://iglobepartners.com/perspective/news) — `en`, 2,899 tokens, 0 env hits
9. [https://iglobepartners.com/perspective/portfolio](https://iglobepartners.com/perspective/portfolio) — `en`, 635 tokens, 2 env hits — keywords: `energy`×1, `sustainable`×1
10. [https://iglobepartners.com/hippo-ceo-co-founder-discusses-companys-trading-debut](https://iglobepartners.com/hippo-ceo-co-founder-discusses-companys-trading-debut) — `en`, 48 tokens, 0 env hits
11. [https://iglobepartners.com/matterport-ceo-on-going-public-and-the-future-of-3d-technology](https://iglobepartners.com/matterport-ceo-on-going-public-and-the-future-of-3d-technology) — `en`, 51 tokens, 0 env hits
12. [https://iglobepartners.com/c2i-genomics-nygc-wcm-liquid-biopsy-spinout-company-shortlisted-for-natures-spinoff-prize](https://iglobepartners.com/c2i-genomics-nygc-wcm-liquid-biopsy-spinout-company-shortlisted-for-natures-spinoff-prize) — `en`, 54 tokens, 0 env hits
13. [https://iglobepartners.com/huues-tammy-hsu-on-mit-technology-review-35-under-35-innovators-list](https://iglobepartners.com/huues-tammy-hsu-on-mit-technology-review-35-under-35-innovators-list) — `en`, 53 tokens, 0 env hits
14. [https://iglobepartners.com/tonik-raises-us17m-in-an-iglobe-led-round-to-scale-its-neobank-services-in-philippines](https://iglobepartners.com/tonik-raises-us17m-in-an-iglobe-led-round-to-scale-its-neobank-services-in-philippines) — `en`, 55 tokens, 0 env hits
15. [https://iglobepartners.com/future-looking-approach-pays-off-for-singapore-vc-iglobe-partners](https://iglobepartners.com/future-looking-approach-pays-off-for-singapore-vc-iglobe-partners) — `en`, 49 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 4
- `sustainable` × 4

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
