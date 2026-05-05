# Word Count Report: https://www.millerinv.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,763
- **env_word_count:** 2
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://millerinv.com/](https://millerinv.com/)

## Sources cited (pages crawled)

1. [https://millerinv.com/](https://millerinv.com/) — `en`, 267 tokens, 1 env hits — keywords: `preserving`×1
2. [https://millerinv.com/investment-management/overview](https://millerinv.com/investment-management/overview) — `en`, 71 tokens, 0 env hits
3. [https://millerinv.com/real-estate/overview](https://millerinv.com/real-estate/overview) — `en`, 39 tokens, 0 env hits
4. [https://millerinv.com/private-equity/overview](https://millerinv.com/private-equity/overview) — `en`, 49 tokens, 0 env hits
5. [https://millerinv.com/real-estate/ref](https://millerinv.com/real-estate/ref) — `en`, 234 tokens, 0 env hits
6. [https://millerinv.com/investment-management/strategy-committee](https://millerinv.com/investment-management/strategy-committee) — `en`, 491 tokens, 0 env hits
7. [https://millerinv.com/private-equity/portfolio](https://millerinv.com/private-equity/portfolio) — `en`, 606 tokens, 0 env hits
8. [https://millerinv.com/investment-management/philosophy](https://millerinv.com/investment-management/philosophy) — `en`, 285 tokens, 0 env hits
9. [https://millerinv.com/real-estate/mim-hayden-ref-i](https://millerinv.com/real-estate/mim-hayden-ref-i) — `en`, 315 tokens, 0 env hits
10. [https://millerinv.com/investment-management/process](https://millerinv.com/investment-management/process) — `en`, 266 tokens, 1 env hits — keywords: `environmental`×1
11. [https://millerinv.com/private-equity-1/2020/4/7/vogue-business-on-nora-gardners-digital-shopping-approach](https://millerinv.com/private-equity-1/2020/4/7/vogue-business-on-nora-gardners-digital-shopping-approach) — `en`, 26 tokens, 0 env hits
12. [https://millerinv.com/private-equity-1/2018/4/27/honeygrows-expanding-online-ordering-technology](https://millerinv.com/private-equity-1/2018/4/27/honeygrows-expanding-online-ordering-technology) — `en`, 28 tokens, 0 env hits
13. [https://millerinv.com/private-equity-1/2018/1/25/honeygrows-founder-in-good-company-among-nrns-2018-power-list](https://millerinv.com/private-equity-1/2018/1/25/honeygrows-founder-in-good-company-among-nrns-2018-power-list) — `en`, 30 tokens, 0 env hits
14. [https://millerinv.com/private-equity-1/2017/12/21/honeygrows-new-smaller-footprint-minigrow-concept-featured-in-restaurant-news](https://millerinv.com/private-equity-1/2017/12/21/honeygrows-new-smaller-footprint-minigrow-concept-featured-in-restaurant-news) — `en`, 28 tokens, 0 env hits
15. [https://millerinv.com/private-equity-1/2017/11/20/jakes-turducken-sandwich-featured-on-abcs-the-chew](https://millerinv.com/private-equity-1/2017/11/20/jakes-turducken-sandwich-featured-on-abcs-the-chew) — `en`, 28 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preserving` × 1
- `environmental` × 1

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
