# Word Count Report: https://youngone.co.kr

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ko
- **languages_available:** ko (primary: `ko`)
- **translated:** 0
- **total_word_count:** 1,599
- **env_word_count:** 21
- **env_orientation_raw:** 1.31%

## Multi-language alternates declared by site

- `ko` → [https://youngone.co.kr/](https://youngone.co.kr/)

## Sources cited (pages crawled)

1. [https://youngone.co.kr/](https://youngone.co.kr/) — `ko`, 36 tokens, 0 env hits
2. [https://youngone.co.kr/aboutus](https://youngone.co.kr/aboutus) — `ko`, 9 tokens, 0 env hits
3. [https://youngone.co.kr/esg/social](https://youngone.co.kr/esg/social) — `ko`, 10 tokens, 1 env hits — keywords: `environment`×1
4. [https://youngone.co.kr/esg/governance/youngone](https://youngone.co.kr/esg/governance/youngone) — `ko`, 436 tokens, 1 env hits — keywords: `environment`×1
5. [https://youngone.co.kr/esg/milestone-report](https://youngone.co.kr/esg/milestone-report) — `en`, 119 tokens, 7 env hits — keywords: `sustainability`×4, `environmentally`×2, `environment`×1
6. [https://youngone.co.kr/aboutus/corevalues](https://youngone.co.kr/aboutus/corevalues) — `ko`, 14 tokens, 0 env hits
7. [https://youngone.co.kr/esg/social/report](https://youngone.co.kr/esg/social/report) — `ko`, 27 tokens, 1 env hits — keywords: `environment`×1
8. [https://youngone.co.kr/esg/environment/kepz](https://youngone.co.kr/esg/environment/kepz) — `ko`, 44 tokens, 3 env hits — keywords: `environment`×3
9. [https://youngone.co.kr/esg/environment/new_energy](https://youngone.co.kr/esg/environment/new_energy) — `ko`, 30 tokens, 3 env hits — keywords: `environment`×3
10. [https://youngone.co.kr/esg/governance/youngoneholdings](https://youngone.co.kr/esg/governance/youngoneholdings) — `ko`, 381 tokens, 1 env hits — keywords: `environment`×1
11. [https://youngone.co.kr/aboutus/philosophy](https://youngone.co.kr/aboutus/philosophy) — `ko`, 11 tokens, 0 env hits
12. [https://youngone.co.kr/esg/message](https://youngone.co.kr/esg/message) — `ko`, 22 tokens, 2 env hits — keywords: `environment`×2
13. [https://youngone.co.kr/aboutus/workplace](https://youngone.co.kr/aboutus/workplace) — `mixed`, 40 tokens, 0 env hits
14. [https://youngone.co.kr/esg/governance](https://youngone.co.kr/esg/governance) — `ko`, 381 tokens, 1 env hits — keywords: `environment`×1
15. [https://youngone.co.kr/esg/social/social_contrib](https://youngone.co.kr/esg/social/social_contrib) — `ko`, 39 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `environment` × 15
- `sustainability` × 4
- `environmentally` × 2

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
