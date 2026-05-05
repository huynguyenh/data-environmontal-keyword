# Word Count Report: https://www.ionpacific.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,924
- **env_word_count:** 15
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `en` → [https://ionpacific.com/](https://ionpacific.com/)

## Sources cited (pages crawled)

1. [https://ionpacific.com/](https://ionpacific.com/) — `en`, 56 tokens, 0 env hits
2. [https://ionpacific.com/about-us](https://ionpacific.com/about-us) — `en`, 226 tokens, 0 env hits
3. [https://ionpacific.com/itamar-har-even-interviewed-bloomberg-radio-impact-uber-lyft-may-unicorn-ipos-2019](https://ionpacific.com/itamar-har-even-interviewed-bloomberg-radio-impact-uber-lyft-may-unicorn-ipos-2019) — `en`, 581 tokens, 0 env hits
4. [https://ionpacific.com/liquidity-solutions](https://ionpacific.com/liquidity-solutions) — `en`, 140 tokens, 0 env hits
5. [https://ionpacific.com/disclosure-statement-of-relevant-climate-related-risks](https://ionpacific.com/disclosure-statement-of-relevant-climate-related-risks) — `en`, 590 tokens, 11 env hits — keywords: `climate`×8, `water`×1, `environmentally`×1, `sustainable`×1
6. [https://ionpacific.com/team](https://ionpacific.com/team) — `en`, 3,455 tokens, 2 env hits — keywords: `natural`×1, `energy`×1
7. [https://ionpacific.com/investors](https://ionpacific.com/investors) — `en`, 56 tokens, 0 env hits
8. [https://ionpacific.com/investment-management](https://ionpacific.com/investment-management) — `en`, 155 tokens, 0 env hits
9. [https://ionpacific.com/media](https://ionpacific.com/media) — `en`, 476 tokens, 0 env hits
10. [https://ionpacific.com/liquidity-seekers](https://ionpacific.com/liquidity-seekers) — `en`, 56 tokens, 0 env hits
11. [https://ionpacific.com/facebook-buys-software-icelandic-tech-company](https://ionpacific.com/facebook-buys-software-icelandic-tech-company) — `en`, 800 tokens, 1 env hits — keywords: `environment`×1
12. [https://ionpacific.com/ion-pacific-acts-sole-financial-adviser-taiwan-biotech-companys-us106-million-convertible-bond-issue](https://ionpacific.com/ion-pacific-acts-sole-financial-adviser-taiwan-biotech-companys-us106-million-convertible-bond-issue) — `en`, 1,195 tokens, 0 env hits
13. [https://ionpacific.com/michael-joseph-interviewed-bloomberg-radio-views-rise-mobile-payment-solutions-asia](https://ionpacific.com/michael-joseph-interviewed-bloomberg-radio-views-rise-mobile-payment-solutions-asia) — `en`, 575 tokens, 0 env hits
14. [https://ionpacific.com/news-mergers-and-acquisitions-20160506](https://ionpacific.com/news-mergers-and-acquisitions-20160506) — `en`, 806 tokens, 1 env hits — keywords: `environment`×1
15. [https://ionpacific.com/news-updates-20160511](https://ionpacific.com/news-updates-20160511) — `en`, 757 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 8
- `environment` × 2
- `water` × 1
- `environmentally` × 1
- `sustainable` × 1
- `natural` × 1
- `energy` × 1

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
