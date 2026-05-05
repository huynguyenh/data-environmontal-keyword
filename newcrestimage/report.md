# Word Count Report: https://www.newcrestimage.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,133
- **env_word_count:** 8
- **env_orientation_raw:** 0.16%

## Multi-language alternates declared by site

- `en` → [https://newcrestimage.com/](https://newcrestimage.com/)

## Sources cited (pages crawled)

1. [https://newcrestimage.com/](https://newcrestimage.com/) — `en`, 6 tokens, 0 env hits
2. [https://newcrestimage.com/company](https://newcrestimage.com/company) — `en`, 80 tokens, 0 env hits
3. [https://newcrestimage.com/investments](https://newcrestimage.com/investments) — `en`, 18 tokens, 0 env hits
4. [https://newcrestimage.com/news](https://newcrestimage.com/news) — `en`, 613 tokens, 0 env hits
5. [https://newcrestimage.com/team](https://newcrestimage.com/team) — `en`, 72 tokens, 0 env hits
6. [https://newcrestimage.com/core-principles](https://newcrestimage.com/core-principles) — `en`, 255 tokens, 1 env hits — keywords: `energy`×1
7. [https://newcrestimage.com/newcrestimage-acquires-full-service-marriott-in-westlake-texas](https://newcrestimage.com/newcrestimage-acquires-full-service-marriott-in-westlake-texas) — `en`, 373 tokens, 0 env hits
8. [https://newcrestimage.com/newcrestimage-sells-ac-hotel-by-marriott-in-phoenix-acquires-sinclair-hotel-in-fort-worth](https://newcrestimage.com/newcrestimage-sells-ac-hotel-by-marriott-in-phoenix-acquires-sinclair-hotel-in-fort-worth) — `en`, 304 tokens, 0 env hits
9. [https://newcrestimage.com/newcrestimage-opens-hilton-garden-inn-grapevine-at-silverlake-crossings-near-dfw-airport](https://newcrestimage.com/newcrestimage-opens-hilton-garden-inn-grapevine-at-silverlake-crossings-near-dfw-airport) — `en`, 561 tokens, 1 env hits — keywords: `waterways`×1
10. [https://newcrestimage.com/newcrestimage-purchases-magnolia-hotel-using-new-real-estate-fund](https://newcrestimage.com/newcrestimage-purchases-magnolia-hotel-using-new-real-estate-fund) — `en`, 853 tokens, 3 env hits — keywords: `air`×1, `conserve`×1, `preserve`×1
11. [https://newcrestimage.com/hello-world](https://newcrestimage.com/hello-world) — `en`, 465 tokens, 1 env hits — keywords: `preserve`×1
12. [https://newcrestimage.com/newcrestimage-sells-hyatt-place-in-amarillo-texas-to-an-affiliate-of-kamp-hotels-llc](https://newcrestimage.com/newcrestimage-sells-hyatt-place-in-amarillo-texas-to-an-affiliate-of-kamp-hotels-llc) — `en`, 343 tokens, 0 env hits
13. [https://newcrestimage.com/summit-hotel-properties-completes-acquisition-of-newcrestimage-portfolio](https://newcrestimage.com/summit-hotel-properties-completes-acquisition-of-newcrestimage-portfolio) — `en`, 289 tokens, 1 env hits — keywords: `preserving`×1
14. [https://newcrestimage.com/newcrestimage-becomes-minority-shareholder-and-selects-aimbridge-hospitality-for-management-of-27-hotel-portfolio-2](https://newcrestimage.com/newcrestimage-becomes-minority-shareholder-and-selects-aimbridge-hospitality-for-management-of-27-hotel-portfolio-2) — `en`, 301 tokens, 0 env hits
15. [https://newcrestimage.com/newcrestimage-invests-in-tiffinlabs](https://newcrestimage.com/newcrestimage-invests-in-tiffinlabs) — `en`, 600 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `preserve` × 2
- `energy` × 1
- `waterways` × 1
- `air` × 1
- `conserve` × 1
- `preserving` × 1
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
