# Word Count Report: https://www.sunova.sg

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,883
- **env_word_count:** 1
- **env_orientation_raw:** 0.01%

## Multi-language alternates declared by site

- `en` → [https://sunova.sg/](https://sunova.sg/)
- `zh` → [https://sunova.sg/zh/%e4%b8%bb%e9%a1%b5/](https://sunova.sg/zh/%e4%b8%bb%e9%a1%b5/)

## Sources cited (pages crawled)

1. [https://sunova.sg/](https://sunova.sg/) — `en`, 1,633 tokens, 0 env hits
2. [https://sunova.sg/about-us](https://sunova.sg/about-us) — `en`, 1,397 tokens, 0 env hits
3. [https://sunova.sg/services](https://sunova.sg/services) — `?`, 0 tokens, 0 env hits
4. [https://sunova.sg/singapore-based-mighty-jaxx-secures-11-million-more-in-series-a-funding-round](https://sunova.sg/singapore-based-mighty-jaxx-secures-11-million-more-in-series-a-funding-round) — `en`, 1,107 tokens, 0 env hits
5. [https://sunova.sg/how-to-create-a-profitable-business-idea](https://sunova.sg/how-to-create-a-profitable-business-idea) — `en`, 896 tokens, 0 env hits
6. [https://sunova.sg/client-sub](https://sunova.sg/client-sub) — `en`, 32 tokens, 0 env hits
7. [https://sunova.sg/introduces-sunova-credit-income-fund-i-to-support-singapores-smes](https://sunova.sg/introduces-sunova-credit-income-fund-i-to-support-singapores-smes) — `en`, 1,167 tokens, 1 env hits — keywords: `environment`×1
8. [https://sunova.sg/news-and-event](https://sunova.sg/news-and-event) — `en`, 1,068 tokens, 0 env hits
9. [https://sunova.sg/portfolio](https://sunova.sg/portfolio) — `en`, 1,377 tokens, 0 env hits
10. [https://sunova.sg/team](https://sunova.sg/team) — `?`, 0 tokens, 0 env hits
11. [https://sunova.sg/zh/%e4%b8%bb%e9%a1%b5](https://sunova.sg/zh/%e4%b8%bb%e9%a1%b5) — `en`, 1,008 tokens, 0 env hits
12. [https://sunova.sg/zh/%e5%8a%9e%e5%85%ac%e5%ae%a4%e6%90%ac%e8%bf%81%e9%80%9a%e7%9f%a5](https://sunova.sg/zh/%e5%8a%9e%e5%85%ac%e5%ae%a4%e6%90%ac%e8%bf%81%e9%80%9a%e7%9f%a5) — `en`, 813 tokens, 0 env hits
13. [https://sunova.sg/trade-with-us](https://sunova.sg/trade-with-us) — `en`, 1,329 tokens, 0 env hits
14. [https://sunova.sg/client-sub/customer-area](https://sunova.sg/client-sub/customer-area) — `en`, 28 tokens, 0 env hits
15. [https://sunova.sg/client-sub/customer-area/my-account/logout](https://sunova.sg/client-sub/customer-area/my-account/logout) — `en`, 28 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 1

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
