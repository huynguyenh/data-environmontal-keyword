# Word Count Report: https://www.hirequotient.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 14,217
- **env_word_count:** 4
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://hirequotient.com/](https://hirequotient.com/)

## Sources cited (pages crawled)

1. [https://hirequotient.com/](https://hirequotient.com/) — `en`, 1,424 tokens, 1 env hits — keywords: `natural`×1
2. [https://hirequotient.com/company/about-us](https://hirequotient.com/company/about-us) — `en`, 67 tokens, 0 env hits
3. [https://hirequotient.com/client-love/Roy](https://hirequotient.com/client-love/Roy) — `en`, 906 tokens, 0 env hits
4. [https://hirequotient.com/easysource-privacy-policy](https://hirequotient.com/easysource-privacy-policy) — `en`, 1,782 tokens, 1 env hits — keywords: `natural`×1
5. [https://hirequotient.com/client-love/Ann](https://hirequotient.com/client-love/Ann) — `en`, 1,086 tokens, 0 env hits
6. [https://hirequotient.com/client-love/Niki](https://hirequotient.com/client-love/Niki) — `en`, 495 tokens, 0 env hits
7. [https://hirequotient.com/client-love/Kate](https://hirequotient.com/client-love/Kate) — `en`, 561 tokens, 0 env hits
8. [https://hirequotient.com/client-love/Michael](https://hirequotient.com/client-love/Michael) — `en`, 1,319 tokens, 0 env hits
9. [https://hirequotient.com/client-love/Christine](https://hirequotient.com/client-love/Christine) — `en`, 1,458 tokens, 0 env hits
10. [https://hirequotient.com/client-love/Hank](https://hirequotient.com/client-love/Hank) — `en`, 946 tokens, 0 env hits
11. [https://hirequotient.com/client-love/Jeff-Doris](https://hirequotient.com/client-love/Jeff-Doris) — `en`, 998 tokens, 1 env hits — keywords: `environment`×1
12. [https://hirequotient.com/company/newsroom](https://hirequotient.com/company/newsroom) — `en`, 341 tokens, 0 env hits
13. [https://hirequotient.com/dei-solution](https://hirequotient.com/dei-solution) — `en`, 265 tokens, 1 env hits — keywords: `environment`×1
14. [https://hirequotient.com/easysource-terms-of-service](https://hirequotient.com/easysource-terms-of-service) — `en`, 2,569 tokens, 0 env hits
15. [https://hirequotient.com/products](https://hirequotient.com/products) — `unknown`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 2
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
