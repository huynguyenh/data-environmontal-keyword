# Word Count Report: https://www.helicap.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 31,937
- **env_word_count:** 35
- **env_orientation_raw:** 0.11%

## Sources cited (pages crawled)

1. [https://helicap.com/](https://helicap.com/) — `en`, 1,132 tokens, 0 env hits
2. [https://helicap.com/about](https://helicap.com/about) — `en`, 8,301 tokens, 16 env hits — keywords: `sustainability`×7, `sustainable`×3, `natural`×2, `energy`×2, `environment`×2
3. [https://helicap.com/blogs/defi-yields-understanding-risks-unsustainable-returns](https://helicap.com/blogs/defi-yields-understanding-risks-unsustainable-returns) — `en`, 1,361 tokens, 2 env hits — keywords: `sustainable`×2
4. [https://helicap.com/blogs/financial-inclusion-in-post-covid-southeast-asia-accelerating-impact-beyond-access](https://helicap.com/blogs/financial-inclusion-in-post-covid-southeast-asia-accelerating-impact-beyond-access) — `en`, 1,180 tokens, 1 env hits — keywords: `sustainability`×1
5. [https://helicap.com/blogs/technology-for-social-impact-featuring-east-ventures-and-makan-for-hope](https://helicap.com/blogs/technology-for-social-impact-featuring-east-ventures-and-makan-for-hope) — `en`, 2,947 tokens, 5 env hits — keywords: `sustainability`×2, `environment`×1, `sustainable`×1, `climate`×1
6. [https://helicap.com/invest-product](https://helicap.com/invest-product) — `en`, 537 tokens, 0 env hits
7. [https://helicap.com/press](https://helicap.com/press) — `en`, 671 tokens, 0 env hits
8. [https://helicap.com/how-it-works](https://helicap.com/how-it-works) — `en`, 1,019 tokens, 0 env hits
9. [https://helicap.com/glossary](https://helicap.com/glossary) — `en`, 1,944 tokens, 1 env hits — keywords: `environmental`×1
10. [https://helicap.com/report-a-security-issue](https://helicap.com/report-a-security-issue) — `en`, 299 tokens, 0 env hits
11. [https://helicap.com/raise-funds](https://helicap.com/raise-funds) — `en`, 1,256 tokens, 1 env hits — keywords: `sustainable`×1
12. [https://helicap.com/invest-why-private-credit](https://helicap.com/invest-why-private-credit) — `en`, 854 tokens, 0 env hits
13. [https://helicap.com/invest-helicap-investments](https://helicap.com/invest-helicap-investments) — `en`, 1,116 tokens, 0 env hits
14. [https://helicap.com/blogs](https://helicap.com/blogs) — `en`, 6,337 tokens, 6 env hits — keywords: `sustainability`×2, `sustainable`×2, `environment`×2
15. [https://helicap.com/blogs/helicap-roundtable-discussion-with-amazon-web-services-aws](https://helicap.com/blogs/helicap-roundtable-discussion-with-amazon-web-services-aws) — `en`, 2,983 tokens, 3 env hits — keywords: `environment`×1, `eroded`×1, `sustainability`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 13
- `sustainable` × 9
- `environment` × 6
- `natural` × 2
- `energy` × 2
- `climate` × 1
- `environmental` × 1
- `eroded` × 1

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
