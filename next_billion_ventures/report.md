# Word Count Report: https://www.nextbillion.capital

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,442
- **env_word_count:** 24
- **env_orientation_raw:** 0.25%

## Multi-language alternates declared by site

- `en` → [https://nextbillion.capital/](https://nextbillion.capital/)

## Sources cited (pages crawled)

1. [https://nextbillion.capital/](https://nextbillion.capital/) — `en`, 430 tokens, 0 env hits
2. [https://nextbillion.capital/about](https://nextbillion.capital/about) — `en`, 141 tokens, 0 env hits
3. [https://nextbillion.capital/impact](https://nextbillion.capital/impact) — `en`, 154 tokens, 1 env hits — keywords: `environmental`×1
4. [https://nextbillion.capital/optimizing-financial-and-social-returns-why-impact-engine-invested-in-our-digital-growth-fund](https://nextbillion.capital/optimizing-financial-and-social-returns-why-impact-engine-invested-in-our-digital-growth-fund) — `en`, 1,412 tokens, 2 env hits — keywords: `environmental`×1, `sustainability`×1
5. [https://nextbillion.capital/2026-outlook-why-emerging-markets-should-be-on-allocators-radar-in-2026](https://nextbillion.capital/2026-outlook-why-emerging-markets-should-be-on-allocators-radar-in-2026) — `en`, 2,075 tokens, 6 env hits — keywords: `energy`×4, `environment`×2
6. [https://nextbillion.capital/investments](https://nextbillion.capital/investments) — `en`, 455 tokens, 0 env hits
7. [https://nextbillion.capital/why-we-invested-in-bhub](https://nextbillion.capital/why-we-invested-in-bhub) — `en`, 655 tokens, 0 env hits
8. [https://nextbillion.capital/when-ai-turns-access-into-care](https://nextbillion.capital/when-ai-turns-access-into-care) — `en`, 746 tokens, 2 env hits — keywords: `environment`×2
9. [https://nextbillion.capital/team](https://nextbillion.capital/team) — `en`, 117 tokens, 0 env hits
10. [https://nextbillion.capital/blog](https://nextbillion.capital/blog) — `en`, 198 tokens, 0 env hits
11. [https://nextbillion.capital/our-framework-technology-for-inclusion-in-emerging-markets](https://nextbillion.capital/our-framework-technology-for-inclusion-in-emerging-markets) — `en`, 664 tokens, 0 env hits
12. [https://nextbillion.capital/next-billion-announces-the-first-closing-of-its-digital-growth-fund](https://nextbillion.capital/next-billion-announces-the-first-closing-of-its-digital-growth-fund) — `en`, 838 tokens, 3 env hits — keywords: `environment`×2, `sustainable`×1
13. [https://nextbillion.capital/two-businessmen-having-a-smartphone-2-2](https://nextbillion.capital/two-businessmen-having-a-smartphone-2-2) — `en`, 173 tokens, 1 env hits — keywords: `sustainable`×1
14. [https://nextbillion.capital/the-insurtech-revolution-in-emerging-markets](https://nextbillion.capital/the-insurtech-revolution-in-emerging-markets) — `en`, 629 tokens, 9 env hits — keywords: `climate`×3, `environmental`×3, `emissions`×1, `natural`×1, `sustainable`×1
15. [https://nextbillion.capital/announcing-our-investment-in-qoala-why-we-invested](https://nextbillion.capital/announcing-our-investment-in-qoala-why-we-invested) — `en`, 755 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 6
- `environmental` × 5
- `energy` × 4
- `sustainable` × 3
- `climate` × 3
- `sustainability` × 1
- `emissions` × 1
- `natural` × 1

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
