# Word Count Report: https://www.bitdeer.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, ru, de, es, ja, ko, fr, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,767
- **env_word_count:** 13
- **env_orientation_raw:** 0.23%

## Multi-language alternates declared by site

- `en` → [https://www.bitdeer.com/](https://www.bitdeer.com/)
- `ru` → [https://www.bitdeer.com/ru/](https://www.bitdeer.com/ru/)
- `de` → [https://www.bitdeer.com/de/](https://www.bitdeer.com/de/)
- `es` → [https://www.bitdeer.com/es/](https://www.bitdeer.com/es/)
- `ja` → [https://www.bitdeer.com/ja/](https://www.bitdeer.com/ja/)
- `ko` → [https://www.bitdeer.com/ko/](https://www.bitdeer.com/ko/)
- `fr` → [https://www.bitdeer.com/fr/](https://www.bitdeer.com/fr/)
- `zh` → [https://www.bitdeer.com/zhtw/](https://www.bitdeer.com/zhtw/)

## Sources cited (pages crawled)

1. [https://bitdeer.com/](https://bitdeer.com/) — `en`, 766 tokens, 5 env hits — keywords: `energy-efficient`×3, `energy`×2
2. [https://bitdeer.com/about-us](https://bitdeer.com/about-us) — `en`, 430 tokens, 2 env hits — keywords: `environment`×2
3. [https://bitdeer.com/security-vulnerability-submissions](https://bitdeer.com/security-vulnerability-submissions) — `en`, 401 tokens, 0 env hits
4. [https://bitdeer.com/about-us/story](https://bitdeer.com/about-us/story) — `en`, 581 tokens, 2 env hits — keywords: `energy`×2
5. [https://bitdeer.com/about-us/community](https://bitdeer.com/about-us/community) — `en`, 666 tokens, 4 env hits — keywords: `sustainable`×4
6. [https://bitdeer.com/security-vulnerability-submissions-terms-and-conditions](https://bitdeer.com/security-vulnerability-submissions-terms-and-conditions) — `en`, 615 tokens, 0 env hits
7. [https://bitdeer.com/about-us/community/united-states](https://bitdeer.com/about-us/community/united-states) — `en`, 107 tokens, 0 env hits
8. [https://bitdeer.com/about-us/community/asia](https://bitdeer.com/about-us/community/asia) — `en`, 104 tokens, 0 env hits
9. [https://bitdeer.com/about-us/community/europe](https://bitdeer.com/about-us/community/europe) — `en`, 102 tokens, 0 env hits
10. [https://bitdeer.com/ru/about-us](https://bitdeer.com/ru/about-us) — `ru`, 105 tokens, 0 env hits
11. [https://bitdeer.com/ru/security-vulnerability-submissions](https://bitdeer.com/ru/security-vulnerability-submissions) — `ru`, 65 tokens, 0 env hits
12. [https://bitdeer.com/de/about-us](https://bitdeer.com/de/about-us) — `de`, 451 tokens, 0 env hits
13. [https://bitdeer.com/de/security-vulnerability-submissions](https://bitdeer.com/de/security-vulnerability-submissions) — `de`, 395 tokens, 0 env hits
14. [https://bitdeer.com/es/about-us](https://bitdeer.com/es/about-us) — `es`, 491 tokens, 0 env hits
15. [https://bitdeer.com/es/security-vulnerability-submissions](https://bitdeer.com/es/security-vulnerability-submissions) — `es`, 488 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 4
- `sustainable` × 4
- `energy-efficient` × 3
- `environment` × 2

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
