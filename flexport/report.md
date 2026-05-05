# Word Count Report: https://www.flexport.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,250
- **env_word_count:** 56
- **env_orientation_raw:** 1.72%

## Multi-language alternates declared by site

- `en` → [https://www.flexport.com/](https://www.flexport.com/)
- `zh` → [https://tw.flexport.com/](https://tw.flexport.com/)

## Sources cited (pages crawled)

1. [https://flexport.com/](https://flexport.com/) — `en`, 746 tokens, 7 env hits — keywords: `air`×5, `environment`×1, `climate`×1
2. [https://flexport.com/company/about-us](https://flexport.com/company/about-us) — `en`, 923 tokens, 4 env hits — keywords: `air`×2, `waste`×1, `environment`×1
3. [https://flexport.com/emissions-calculator](https://flexport.com/emissions-calculator) — `en`, 219 tokens, 14 env hits — keywords: `emissions`×12, `sustainability`×1, `environmental`×1
4. [https://flexport.com/resources/product-tutorials/emissions-reporting](https://flexport.com/resources/product-tutorials/emissions-reporting) — `en`, 7 tokens, 0 env hits
5. [https://flexport.com/webinars/supply-chain-emissions-and-cost-insights](https://flexport.com/webinars/supply-chain-emissions-and-cost-insights) — `en`, 47 tokens, 1 env hits — keywords: `emissions`×1
6. [https://flexport.com/webinars/liberation-day-tariffs-and-trade-impacts-what-we-know-and-where-we-go-from](https://flexport.com/webinars/liberation-day-tariffs-and-trade-impacts-what-we-know-and-where-we-go-from) — `en`, 59 tokens, 0 env hits
7. [https://flexport.com/webinars/measuring-sustainability-efforts-in-global-supply-chains](https://flexport.com/webinars/measuring-sustainability-efforts-in-global-supply-chains) — `en`, 43 tokens, 1 env hits — keywords: `sustainability`×1
8. [https://flexport.com/webinars/flexport-platform-sustainability-demo](https://flexport.com/webinars/flexport-platform-sustainability-demo) — `en`, 43 tokens, 1 env hits — keywords: `climate`×1
9. [https://flexport.com/webinars/scenario-planning-the-political-and-economical-impact-on-global-supply](https://flexport.com/webinars/scenario-planning-the-political-and-economical-impact-on-global-supply) — `en`, 47 tokens, 0 env hits
10. [https://flexport.com/webinars/the-state-of-trade-global-trade-and-the-environment](https://flexport.com/webinars/the-state-of-trade-global-trade-and-the-environment) — `en`, 45 tokens, 1 env hits — keywords: `environment`×1
11. [https://flexport.com/glossary/federal-maritime-commission](https://flexport.com/glossary/federal-maritime-commission) — `en`, 181 tokens, 1 env hits — keywords: `carbon`×1
12. [https://flexport.com/glossary/responsible-supervision-and-control](https://flexport.com/glossary/responsible-supervision-and-control) — `en`, 420 tokens, 0 env hits
13. [https://flexport.com/logistics/demo-emissions-analytics](https://flexport.com/logistics/demo-emissions-analytics) — `en`, 10 tokens, 0 env hits
14. [https://flexport.com/eguides/dlc-2022-09-ebook-sustainability-download1c](https://flexport.com/eguides/dlc-2022-09-ebook-sustainability-download1c) — `en`, 231 tokens, 11 env hits — keywords: `sustainability`×6, `emissions`×2, `energy`×2, `climate`×1
15. [https://flexport.com/logistics/sustainability](https://flexport.com/logistics/sustainability) — `en`, 229 tokens, 15 env hits — keywords: `emissions`×6, `carbon`×5, `sustainability`×1, `air`×1, `sustainable`×1, `conservation`×1

## Env-word breakdown (matched, in original language)

- `emissions` × 21
- `sustainability` × 9
- `air` × 8
- `carbon` × 6
- `environment` × 3
- `climate` × 3
- `energy` × 2
- `waste` × 1
- `environmental` × 1
- `sustainable` × 1
- `conservation` × 1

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
