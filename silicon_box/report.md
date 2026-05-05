# Word Count Report: https://silicon-box.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,219
- **env_word_count:** 43
- **env_orientation_raw:** 0.33%

## Multi-language alternates declared by site

- `en` → [https://silicon-box.com/](https://silicon-box.com/)

## Sources cited (pages crawled)

1. [https://silicon-box.com/](https://silicon-box.com/) — `en`, 504 tokens, 0 env hits
2. [https://silicon-box.com/about](https://silicon-box.com/about) — `en`, 594 tokens, 4 env hits — keywords: `sustainable`×2, `sustainability`×2
3. [https://silicon-box.com/thank-you-form-submission-page](https://silicon-box.com/thank-you-form-submission-page) — `en`, 106 tokens, 0 env hits
4. [https://silicon-box.com/silicon-box-welcomes-european-commission-approval-of-1-3-billion-italian-state-aid-measure-to-support-new-advanced-packaging-facility-in-novara](https://silicon-box.com/silicon-box-welcomes-european-commission-approval-of-1-3-billion-italian-state-aid-measure-to-support-new-advanced-packaging-facility-in-novara) — `en`, 1,684 tokens, 6 env hits — keywords: `environmental`×3, `carbon`×1, `sustainable`×1, `environment`×1
5. [https://silicon-box.com/services](https://silicon-box.com/services) — `en`, 1,240 tokens, 20 env hits — keywords: `environment`×4, `water`×3, `energy`×2, `sustainability`×2, `purified`×2, `waste`×2, `recycled`×2, `solar`×2, `energy-efficient`×1
6. [https://silicon-box.com/team](https://silicon-box.com/team) — `en`, 266 tokens, 0 env hits
7. [https://silicon-box.com/about-weili-dai](https://silicon-box.com/about-weili-dai) — `en`, 561 tokens, 1 env hits — keywords: `energy`×1
8. [https://silicon-box.com/about-dr-bj-han](https://silicon-box.com/about-dr-bj-han) — `en`, 258 tokens, 0 env hits
9. [https://silicon-box.com/about-mr-jh-yee](https://silicon-box.com/about-mr-jh-yee) — `en`, 210 tokens, 0 env hits
10. [https://silicon-box.com/about-michael-han](https://silicon-box.com/about-michael-han) — `en`, 278 tokens, 0 env hits
11. [https://silicon-box.com/about-hong-zhou-wong](https://silicon-box.com/about-hong-zhou-wong) — `en`, 287 tokens, 0 env hits
12. [https://silicon-box.com/virtual-factory](https://silicon-box.com/virtual-factory) — `en`, 28 tokens, 0 env hits
13. [https://silicon-box.com/newsroom](https://silicon-box.com/newsroom) — `en`, 3,427 tokens, 4 env hits — keywords: `environmental`×2, `sustainable`×1, `carbon`×1
14. [https://silicon-box.com/silicon-box-enables-flexible-semiconductor-supply-chains-with-advanced-packaging-technology-ceo-dr-byung-joon-han-speaks-to-bloomberg-news-at-the-new-economy-forum](https://silicon-box.com/silicon-box-enables-flexible-semiconductor-supply-chains-with-advanced-packaging-technology-ceo-dr-byung-joon-han-speaks-to-bloomberg-news-at-the-new-economy-forum) — `en`, 1,766 tokens, 4 env hits — keywords: `environmental`×2, `sustainable`×1, `environment`×1
15. [https://silicon-box.com/production-commencement-series-b](https://silicon-box.com/production-commencement-series-b) — `en`, 2,010 tokens, 4 env hits — keywords: `energy`×1, `sustainable`×1, `environment`×1, `environmental`×1

## Env-word breakdown (matched, in original language)

- `environmental` × 8
- `environment` × 7
- `sustainable` × 6
- `sustainability` × 4
- `energy` × 4
- `water` × 3
- `carbon` × 2
- `purified` × 2
- `waste` × 2
- `recycled` × 2
- `solar` × 2
- `energy-efficient` × 1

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
