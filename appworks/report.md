# Word Count Report: https://www.appworks.tw

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 28,379
- **env_word_count:** 37
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://appworks.tw/](https://appworks.tw/)

## Sources cited (pages crawled)

1. [https://appworks.tw/](https://appworks.tw/) — `en`, 363 tokens, 0 env hits
2. [https://appworks.tw/the-appworks-accelerator-faqs-what-founders-need-to-know-about-the-accelerator-application-round](https://appworks.tw/the-appworks-accelerator-faqs-what-founders-need-to-know-about-the-accelerator-application-round) — `en`, 2,789 tokens, 3 env hits — keywords: `environment`×3
3. [https://appworks.tw/why-hiring-for-an-early-stage-startup-is-a-lot-like-dating-its-all-about-the-first-impression](https://appworks.tw/why-hiring-for-an-early-stage-startup-is-a-lot-like-dating-its-all-about-the-first-impression) — `en`, 1,671 tokens, 1 env hits — keywords: `environment`×1
4. [https://appworks.tw/whyimpact-2016](https://appworks.tw/whyimpact-2016) — `en`, 237 tokens, 0 env hits
5. [https://appworks.tw/impact2016](https://appworks.tw/impact2016) — `mixed`, 388 tokens, 0 env hits
6. [https://appworks.tw/impact-lazada](https://appworks.tw/impact-lazada) — `mixed`, 355 tokens, 0 env hits
7. [https://appworks.tw/works](https://appworks.tw/works) — `en`, 3,186 tokens, 7 env hits — keywords: `environment`×6, `natural`×1
8. [https://appworks.tw/blog](https://appworks.tw/blog) — `en`, 4,903 tokens, 5 env hits — keywords: `energy`×2, `environment`×2, `climate`×1
9. [https://appworks.tw/accelerator](https://appworks.tw/accelerator) — `en`, 2,229 tokens, 1 env hits — keywords: `environment`×1
10. [https://appworks.tw/team](https://appworks.tw/team) — `en`, 189 tokens, 1 env hits — keywords: `energy`×1
11. [https://appworks.tw/cdn-cgi/l/email-protection](https://appworks.tw/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
12. [https://appworks.tw/wistron](https://appworks.tw/wistron) — `en`, 907 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://appworks.tw/investments](https://appworks.tw/investments) — `en`, 8,951 tokens, 14 env hits — keywords: `waste`×4, `sustainability`×2, `environment`×2, `environments`×1, `recycled`×1, `recycling`×1, `waste-to-energy`×1, `solari`×1, `sustainable`×1
14. [https://appworks.tw/why-we-invested-marcelo-ruiz-de-olano-the-visionary-behind-karpatkey](https://appworks.tw/why-we-invested-marcelo-ruiz-de-olano-the-visionary-behind-karpatkey) — `en`, 1,019 tokens, 1 env hits — keywords: `environments`×1
15. [https://appworks.tw/ronnie-tseng-business-product-development-master](https://appworks.tw/ronnie-tseng-business-product-development-master) — `en`, 1,192 tokens, 3 env hits — keywords: `water`×3

## Env-word breakdown (matched, in original language)

- `environment` × 15
- `waste` × 4
- `energy` × 3
- `water` × 3
- `sustainable` × 2
- `sustainability` × 2
- `environments` × 2
- `natural` × 1
- `climate` × 1
- `recycled` × 1
- `recycling` × 1
- `waste-to-energy` × 1
- `solari` × 1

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
