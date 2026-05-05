# Word Count Report: https://www.vynncapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,450
- **env_word_count:** 22
- **env_orientation_raw:** 0.23%

## Multi-language alternates declared by site

- `en` → [https://vynncapital.com/](https://vynncapital.com/)

## Sources cited (pages crawled)

1. [https://vynncapital.com/](https://vynncapital.com/) — `en`, 567 tokens, 2 env hits — keywords: `sustainable`×2
2. [https://vynncapital.com/about](https://vynncapital.com/about) — `en`, 199 tokens, 0 env hits
3. [https://vynncapital.com/creating-a-better-investing-environment-for-malaysia](https://vynncapital.com/creating-a-better-investing-environment-for-malaysia) — `en`, 764 tokens, 3 env hits — keywords: `environment`×3
4. [https://vynncapital.com/about/dhl-partnership](https://vynncapital.com/about/dhl-partnership) — `en`, 121 tokens, 0 env hits
5. [https://vynncapital.com/impersonation-alert](https://vynncapital.com/impersonation-alert) — `en`, 70 tokens, 0 env hits
6. [https://vynncapital.com/portfolio](https://vynncapital.com/portfolio) — `en`, 373 tokens, 0 env hits
7. [https://vynncapital.com/sushi-tech-tokyo-vynn-capital](https://vynncapital.com/sushi-tech-tokyo-vynn-capital) — `en`, 171 tokens, 4 env hits — keywords: `sustainable`×3, `environments`×1
8. [https://vynncapital.com/insights](https://vynncapital.com/insights) — `en`, 217 tokens, 0 env hits
9. [https://vynncapital.com/the-vynn-ing-team](https://vynncapital.com/the-vynn-ing-team) — `en`, 2,245 tokens, 3 env hits — keywords: `climate`×1, `environment`×1, `conservation`×1
10. [https://vynncapital.com/vynn-capital-dhl-express-renew-mou-to-empower-malaysias-startup-and-sme-community](https://vynncapital.com/vynn-capital-dhl-express-renew-mou-to-empower-malaysias-startup-and-sme-community) — `en`, 525 tokens, 3 env hits — keywords: `sustainability`×1, `air`×1, `emissions`×1
11. [https://vynncapital.com/news-events](https://vynncapital.com/news-events) — `en`, 378 tokens, 2 env hits — keywords: `sustainable`×2
12. [https://vynncapital.com/how-building-their-platform-from-scratch-helped-dropee-secure-rm1-4-mil-in-seed-funding](https://vynncapital.com/how-building-their-platform-from-scratch-helped-dropee-secure-rm1-4-mil-in-seed-funding) — `en`, 798 tokens, 0 env hits
13. [https://vynncapital.com/gogovan-ceo-says-whoever-adopts-autonomous-vehicle-technology-first-will-dominate-logistics](https://vynncapital.com/gogovan-ceo-says-whoever-adopts-autonomous-vehicle-technology-first-will-dominate-logistics) — `en`, 448 tokens, 0 env hits
14. [https://vynncapital.com/governments-and-investors-share-knowledge-on-tourism-technology-at-unwto-wtm-ministers-summit](https://vynncapital.com/governments-and-investors-share-knowledge-on-tourism-technology-at-unwto-wtm-ministers-summit) — `en`, 977 tokens, 3 env hits — keywords: `sustainability`×1, `carbon`×1, `emissions`×1
15. [https://vynncapital.com/bits-bytes-a-miscellany-of-technology](https://vynncapital.com/bits-bytes-a-miscellany-of-technology) — `en`, 1,597 tokens, 2 env hits — keywords: `carbon`×2

## Env-word breakdown (matched, in original language)

- `sustainable` × 7
- `environment` × 4
- `carbon` × 3
- `sustainability` × 2
- `emissions` × 2
- `environments` × 1
- `climate` × 1
- `conservation` × 1
- `air` × 1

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
