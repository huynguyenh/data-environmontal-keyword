# Word Count Report: https://www.lavfund.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,292
- **env_word_count:** 3
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://lavfund.com/](https://lavfund.com/)

## Sources cited (pages crawled)

1. [https://lavfund.com/](https://lavfund.com/) — `en`, 227 tokens, 0 env hits
2. [https://lavfund.com/about-us](https://lavfund.com/about-us) — `en`, 533 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://lavfund.com/portfolio](https://lavfund.com/portfolio) — `en`, 161 tokens, 0 env hits
4. [https://lavfund.com/news](https://lavfund.com/news) — `en`, 246 tokens, 0 env hits
5. [https://lavfund.com/blog/insilico-medicine-secures-37m-in-series-b-funding](https://lavfund.com/blog/insilico-medicine-secures-37m-in-series-b-funding) — `en`, 513 tokens, 0 env hits
6. [https://lavfund.com/_blog](https://lavfund.com/_blog) — `en`, 227 tokens, 0 env hits
7. [https://lavfund.com/blog/ionova-raises-us-17-million-series-a-funding-to-accelerate-oncology](https://lavfund.com/blog/ionova-raises-us-17-million-series-a-funding-to-accelerate-oncology) — `en`, 619 tokens, 0 env hits
8. [https://lavfund.com/blog/dmed-raises-nearly-us-50-million-in-series-b-financing-to-strengthen-and](https://lavfund.com/blog/dmed-raises-nearly-us-50-million-in-series-b-financing-to-strengthen-and) — `en`, 927 tokens, 0 env hits
9. [https://lavfund.com/blog/ansun-biopharma-secures-80-million-in-series-b-financing](https://lavfund.com/blog/ansun-biopharma-secures-80-million-in-series-b-financing) — `en`, 482 tokens, 0 env hits
10. [https://lavfund.com/blog/carsgen-therapeutics-officially-listed-on-hkex](https://lavfund.com/blog/carsgen-therapeutics-officially-listed-on-hkex) — `en`, 563 tokens, 0 env hits
11. [https://lavfund.com/blog/fountain-medical-development-limited-announces-62-mm-series-d-round](https://lavfund.com/blog/fountain-medical-development-limited-announces-62-mm-series-d-round) — `en`, 770 tokens, 0 env hits
12. [https://lavfund.com/blog/terns-pharmaceuticals-receives-fast-track-designation-from-fda-for-tern-101](https://lavfund.com/blog/terns-pharmaceuticals-receives-fast-track-designation-from-fda-for-tern-101) — `en`, 946 tokens, 1 env hits — keywords: `natural`×1
13. [https://lavfund.com/blog/gracell-announces-progressive-outcomes-from-multiple-human-clinical-trials-to](https://lavfund.com/blog/gracell-announces-progressive-outcomes-from-multiple-human-clinical-trials-to) — `en`, 1,473 tokens, 1 env hits — keywords: `toxicities`×1
14. [https://lavfund.com/blog/tmunity-raises-75-million-in-series-b-financing-to-advance-next-generation](https://lavfund.com/blog/tmunity-raises-75-million-in-series-b-financing-to-advance-next-generation) — `en`, 780 tokens, 0 env hits
15. [https://lavfund.com/blog/harpoon-therapeutics-and-abbvie-announce-licensing-and-option-collaboration](https://lavfund.com/blog/harpoon-therapeutics-and-abbvie-announce-licensing-and-option-collaboration) — `en`, 825 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 1
- `natural` × 1
- `toxicities` × 1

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
