# Word Count Report: https://www.ehyundai.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ko
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 644
- **env_word_count:** 4
- **env_orientation_raw:** 0.62%

## Sources cited (pages crawled)

1. [https://ehyundai.com/](https://ehyundai.com/) — `mixed`, 2 tokens, 0 env hits
2. [https://ehyundai.com/newPortal/DP/DP000000_V.do?branchCd=B00121000](https://ehyundai.com/newPortal/DP/DP000000_V.do?branchCd=B00121000) — `ko`, 28 tokens, 0 env hits
3. [https://ehyundai.com/newPortal/shop/TW000000_L.do?tab=about](https://ehyundai.com/newPortal/shop/TW000000_L.do?tab=about) — `ko`, 23 tokens, 0 env hits
4. [https://ehyundai.com/newPortal/RC/ESG00002_V.do?n=1](https://ehyundai.com/newPortal/RC/ESG00002_V.do?n=1) — `ko`, 57 tokens, 2 env hits — keywords: `eco-friendly`×1, `emission-free`×1
5. [https://ehyundai.com/newPortal/RC/ESG00001_V.do?n=1](https://ehyundai.com/newPortal/RC/ESG00001_V.do?n=1) — `ko`, 36 tokens, 0 env hits
6. [https://ehyundai.com/newPortal/member/HD/HD001000_M.do?redirect_url=%2fnewPortal%2fshop%2fTW000000_L.do%3ftab%3dabout](https://ehyundai.com/newPortal/member/HD/HD001000_M.do?redirect_url=%2fnewPortal%2fshop%2fTW000000_L.do%3ftab%3dabout) — `ko`, 115 tokens, 0 env hits
7. [https://ehyundai.com/newPortal/member/HD/HD001000_M.do?redirect_url=%2fnewPortal%2fRC%2fESG00002_V.do%3fn%3d1](https://ehyundai.com/newPortal/member/HD/HD001000_M.do?redirect_url=%2fnewPortal%2fRC%2fESG00002_V.do%3fn%3d1) — `ko`, 115 tokens, 0 env hits
8. [https://ehyundai.com/newPortal/RC/ESG00002_V.do](https://ehyundai.com/newPortal/RC/ESG00002_V.do) — `ko`, 57 tokens, 2 env hits — keywords: `eco-friendly`×1, `emission-free`×1
9. [https://ehyundai.com/newPortal/RC/ESG00003_V.do](https://ehyundai.com/newPortal/RC/ESG00003_V.do) — `ko`, 34 tokens, 0 env hits
10. [https://ehyundai.com/newPortal/RC/ESG00005_V.do](https://ehyundai.com/newPortal/RC/ESG00005_V.do) — `ko`, 26 tokens, 0 env hits
11. [https://ehyundai.com/newPortal/RC/ESG00006_V.do](https://ehyundai.com/newPortal/RC/ESG00006_V.do) — `ko`, 20 tokens, 0 env hits
12. [https://ehyundai.com/newPortal/RC/ESG00007_V.do](https://ehyundai.com/newPortal/RC/ESG00007_V.do) — `ko`, 26 tokens, 0 env hits
13. [https://ehyundai.com/newPortal/RC/ESG00008_V.do](https://ehyundai.com/newPortal/RC/ESG00008_V.do) — `ko`, 31 tokens, 0 env hits
14. [https://ehyundai.com/newPortal/RC/ESG00009_V.do](https://ehyundai.com/newPortal/RC/ESG00009_V.do) — `ko`, 38 tokens, 0 env hits
15. [https://ehyundai.com/newPortal/RC/ESG00001_V.do](https://ehyundai.com/newPortal/RC/ESG00001_V.do) — `ko`, 36 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `eco-friendly` × 2
- `emission-free` × 2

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
