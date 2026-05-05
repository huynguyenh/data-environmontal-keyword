# Word Count Report: https://www.corpfinance.ca

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 3,563
- **env_word_count:** 36
- **env_orientation_raw:** 1.01%

## Sources cited (pages crawled)

1. [https://corpfinance.ca/](https://corpfinance.ca/) — `en`, 117 tokens, 0 env hits
2. [https://corpfinance.ca/who-we-are/about-us](https://corpfinance.ca/who-we-are/about-us) — `en`, 600 tokens, 13 env hits — keywords: `sustainability`×2, `environment`×2, `energy`×2, `natural`×2, `waste`×1, `pollution`×1, `environmental`×1, `recycled`×1, `air`×1
3. [https://corpfinance.ca/who-we-are/senior-officers](https://corpfinance.ca/who-we-are/senior-officers) — `en`, 920 tokens, 9 env hits — keywords: `energy`×9
4. [https://corpfinance.ca/who-we-are/overview](https://corpfinance.ca/who-we-are/overview) — `en`, 98 tokens, 0 env hits
5. [https://corpfinance.ca/alternative-asset-management/overview](https://corpfinance.ca/alternative-asset-management/overview) — `en`, 337 tokens, 4 env hits — keywords: `waste-water`×2, `energy`×1, `water`×1
6. [https://corpfinance.ca/who-we-are](https://corpfinance.ca/who-we-are) — `en`, 3 tokens, 0 env hits
7. [https://corpfinance.ca/private-placements/overview](https://corpfinance.ca/private-placements/overview) — `en`, 586 tokens, 3 env hits — keywords: `solar`×1, `natural`×1, `energy`×1
8. [https://corpfinance.ca/who-we-are/news-releases](https://corpfinance.ca/who-we-are/news-releases) — `en`, 373 tokens, 4 env hits — keywords: `wastewater`×2, `sustainable`×1, `environmentally`×1
9. [https://corpfinance.ca/private-placements](https://corpfinance.ca/private-placements) — `en`, 2 tokens, 0 env hits
10. [https://corpfinance.ca/lease-financing](https://corpfinance.ca/lease-financing) — `en`, 278 tokens, 0 env hits
11. [https://corpfinance.ca/principal-investments](https://corpfinance.ca/principal-investments) — `en`, 206 tokens, 3 env hits — keywords: `waste`×1, `water`×1, `solar`×1
12. [https://corpfinance.ca/alternative-asset-management](https://corpfinance.ca/alternative-asset-management) — `mixed`, 2 tokens, 0 env hits
13. [https://corpfinance.ca/who-we-are/news-releases/62-corpfinance-international-limited-places-54-million-of-project-financing-for-n-viro-systems-canada-lp](https://corpfinance.ca/who-we-are/news-releases/62-corpfinance-international-limited-places-54-million-of-project-financing-for-n-viro-systems-canada-lp) — `?`, 0 tokens, 0 env hits
14. [https://corpfinance.ca/sitemap](https://corpfinance.ca/sitemap) — `en`, 27 tokens, 0 env hits
15. [https://corpfinance.ca/thank-you](https://corpfinance.ca/thank-you) — `en`, 14 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 13
- `natural` × 3
- `sustainability` × 2
- `environment` × 2
- `waste` × 2
- `waste-water` × 2
- `water` × 2
- `solar` × 2
- `wastewater` × 2
- `pollution` × 1
- `environmental` × 1
- `recycled` × 1
- `air` × 1
- `sustainable` × 1
- `environmentally` × 1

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
