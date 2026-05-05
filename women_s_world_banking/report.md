# Word Count Report: https://www.womensworldbanking.org

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,483
- **env_word_count:** 25
- **env_orientation_raw:** 0.26%

## Multi-language alternates declared by site

- `en` → [https://womensworldbanking.org/](https://womensworldbanking.org/)

## Sources cited (pages crawled)

1. [https://womensworldbanking.org/](https://womensworldbanking.org/) — `en`, 787 tokens, 2 env hits — keywords: `climate`×1, `sustainable`×1
2. [https://womensworldbanking.org/about-us/our-team](https://womensworldbanking.org/about-us/our-team) — `en`, 71 tokens, 0 env hits
3. [https://womensworldbanking.org/about-us/our-financials](https://womensworldbanking.org/about-us/our-financials) — `en`, 398 tokens, 0 env hits
4. [https://womensworldbanking.org/about-us/our-global-network](https://womensworldbanking.org/about-us/our-global-network) — `en`, 503 tokens, 0 env hits
5. [https://womensworldbanking.org/about-us/our-board](https://womensworldbanking.org/about-us/our-board) — `en`, 218 tokens, 0 env hits
6. [https://womensworldbanking.org/about-us/our-mission/our-impact](https://womensworldbanking.org/about-us/our-mission/our-impact) — `en`, 259 tokens, 0 env hits
7. [https://womensworldbanking.org/about-us/our-funding-partners](https://womensworldbanking.org/about-us/our-funding-partners) — `en`, 492 tokens, 2 env hits — keywords: `sustainable`×1, `climate`×1
8. [https://womensworldbanking.org/about-us/our-mission](https://womensworldbanking.org/about-us/our-mission) — `en`, 379 tokens, 0 env hits
9. [https://womensworldbanking.org/about-us/45-years](https://womensworldbanking.org/about-us/45-years) — `en`, 1,668 tokens, 4 env hits — keywords: `environment`×1, `climate`×1, `preservation`×1, `air`×1
10. [https://womensworldbanking.org/about-us/our-funding-partners/partners-and-supporters](https://womensworldbanking.org/about-us/our-funding-partners/partners-and-supporters) — `en`, 228 tokens, 0 env hits
11. [https://womensworldbanking.org/impact-her-economy](https://womensworldbanking.org/impact-her-economy) — `en`, 405 tokens, 0 env hits
12. [https://womensworldbanking.org/about-us](https://womensworldbanking.org/about-us) — `en`, 10 tokens, 0 env hits
13. [https://womensworldbanking.org/what-we-do/womens-leadership-programs/leadership-development-program-for-regulators](https://womensworldbanking.org/what-we-do/womens-leadership-programs/leadership-development-program-for-regulators) — `en`, 1,700 tokens, 8 env hits — keywords: `environment`×4, `sustainable`×3, `environments`×1
14. [https://womensworldbanking.org/what-we-do/gender-lens-investing](https://womensworldbanking.org/what-we-do/gender-lens-investing) — `en`, 1,096 tokens, 4 env hits — keywords: `natural`×2, `environmental`×2
15. [https://womensworldbanking.org/what-we-do/inclusive-policy](https://womensworldbanking.org/what-we-do/inclusive-policy) — `en`, 1,269 tokens, 5 env hits — keywords: `sustainable`×2, `environment`×2, `environments`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 7
- `environment` × 7
- `climate` × 3
- `environments` × 2
- `natural` × 2
- `environmental` × 2
- `preservation` × 1
- `air` × 1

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
