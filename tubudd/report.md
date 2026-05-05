# Word Count Report: https://www.tubudd.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en, ko, vi (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,491
- **env_word_count:** 16
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://www.tubudd.com](https://www.tubudd.com)
- `ko` → [https://www.tubudd.com/ko](https://www.tubudd.com/ko)
- `vi` → [https://www.tubudd.com/vi](https://www.tubudd.com/vi)

## Sources cited (pages crawled)

1. [https://tubudd.com/](https://tubudd.com/) — `en`, 480 tokens, 0 env hits
2. [https://tubudd.com/about-tubudd](https://tubudd.com/about-tubudd) — `en`, 2 tokens, 0 env hits
3. [https://tubudd.com/others-term-and-conditions](https://tubudd.com/others-term-and-conditions) — `en`, 2,134 tokens, 2 env hits — keywords: `natural`×2
4. [https://tubudd.com/buddy-guideline](https://tubudd.com/buddy-guideline) — `en`, 526 tokens, 0 env hits
5. [https://tubudd.com/cdn-cgi/l/email-protection](https://tubudd.com/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
6. [https://tubudd.com/blog](https://tubudd.com/blog) — `en`, 397 tokens, 0 env hits
7. [https://tubudd.com/traveller-guideline](https://tubudd.com/traveller-guideline) — `en`, 643 tokens, 0 env hits
8. [https://tubudd.com/locations](https://tubudd.com/locations) — `en`, 283 tokens, 0 env hits
9. [https://tubudd.com/affiliate](https://tubudd.com/affiliate) — `en`, 464 tokens, 0 env hits
10. [https://tubudd.com/locations/hanoi](https://tubudd.com/locations/hanoi) — `en`, 2,949 tokens, 4 env hits — keywords: `air`×1, `energy`×1, `environment`×1, `water`×1
11. [https://tubudd.com/locations/hcmc](https://tubudd.com/locations/hcmc) — `en`, 2,481 tokens, 5 env hits — keywords: `energy`×4, `preserved`×1
12. [https://tubudd.com/locations/france](https://tubudd.com/locations/france) — `vi`, 699 tokens, 2 env hits — keywords: `nước`×2
13. [https://tubudd.com/locations/da-nang](https://tubudd.com/locations/da-nang) — `en`, 668 tokens, 2 env hits — keywords: `natural`×1, `water`×1
14. [https://tubudd.com/locations/italy](https://tubudd.com/locations/italy) — `en`, 460 tokens, 0 env hits
15. [https://tubudd.com/locations/germany](https://tubudd.com/locations/germany) — `mixed`, 305 tokens, 1 env hits — keywords: `thiên nhiên`×1

## Env-word breakdown (matched, in original language)

- `energy` × 5
- `natural` × 3
- `water` × 2
- `nước` × 2
- `air` × 1
- `environment` × 1
- `preserved` × 1
- `thiên nhiên` × 1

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
