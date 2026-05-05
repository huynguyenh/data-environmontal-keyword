# Word Count Report: https://www.reflectventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,339
- **env_word_count:** 2
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://reflectventures.com/](https://reflectventures.com/)

## Sources cited (pages crawled)

1. [https://reflectventures.com/](https://reflectventures.com/) — `en`, 97 tokens, 0 env hits
2. [https://reflectventures.com/approach](https://reflectventures.com/approach) — `en`, 331 tokens, 0 env hits
3. [https://reflectventures.com/portfolio](https://reflectventures.com/portfolio) — `en`, 143 tokens, 0 env hits
4. [https://reflectventures.com/investment-thesis](https://reflectventures.com/investment-thesis) — `en`, 259 tokens, 2 env hits — keywords: `natural`×2
5. [https://reflectventures.com/team](https://reflectventures.com/team) — `en`, 528 tokens, 0 env hits
6. [https://reflectventures.com/portfolio-category/fulfillment-as-a-service](https://reflectventures.com/portfolio-category/fulfillment-as-a-service) — `en`, 16 tokens, 0 env hits
7. [https://reflectventures.com/portfolio-category/delivery-as-a-service](https://reflectventures.com/portfolio-category/delivery-as-a-service) — `en`, 16 tokens, 0 env hits
8. [https://reflectventures.com/2022/12/https-www-linkedin-com-feed-update-urnliactivity7010907768320593920](https://reflectventures.com/2022/12/https-www-linkedin-com-feed-update-urnliactivity7010907768320593920) — `en`, 121 tokens, 0 env hits
9. [https://reflectventures.com/2022/12/https-www-linkedin-com-feed-update-urnliactivity7009137967512334337](https://reflectventures.com/2022/12/https-www-linkedin-com-feed-update-urnliactivity7009137967512334337) — `en`, 233 tokens, 0 env hits
10. [https://reflectventures.com/2022/12/https-www-linkedin-com-feed-update-urnliactivity7008000575199952896](https://reflectventures.com/2022/12/https-www-linkedin-com-feed-update-urnliactivity7008000575199952896) — `en`, 254 tokens, 0 env hits
11. [https://reflectventures.com/2022/12/https-www-linkedin-com-feed-update-urnliactivity7006659584656347136](https://reflectventures.com/2022/12/https-www-linkedin-com-feed-update-urnliactivity7006659584656347136) — `en`, 275 tokens, 0 env hits
12. [https://reflectventures.com/2022/12/https-www-linkedin-com-feed-update-urnliactivity7005619257212309504](https://reflectventures.com/2022/12/https-www-linkedin-com-feed-update-urnliactivity7005619257212309504) — `en`, 270 tokens, 0 env hits
13. [https://reflectventures.com/2022/12/https-www-linkedin-com-feed-update-urnliactivity7000815149045411840](https://reflectventures.com/2022/12/https-www-linkedin-com-feed-update-urnliactivity7000815149045411840) — `en`, 289 tokens, 0 env hits
14. [https://reflectventures.com/2022/12/https-www-linkedin-com-feed-update-urnliactivity6998602822216761344](https://reflectventures.com/2022/12/https-www-linkedin-com-feed-update-urnliactivity6998602822216761344) — `en`, 272 tokens, 0 env hits
15. [https://reflectventures.com/2022/12/https-www-linkedin-com-feed-update-urnliactivity6993136282730172416](https://reflectventures.com/2022/12/https-www-linkedin-com-feed-update-urnliactivity6993136282730172416) — `en`, 235 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 2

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
