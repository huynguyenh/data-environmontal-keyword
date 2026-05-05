# Word Count Report: https://www.neowizgames.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 1,884
- **env_word_count:** 29
- **env_orientation_raw:** 1.54%

## Sources cited (pages crawled)

1. [https://neowiz.com:443/en](https://neowiz.com:443/en) — `en`, 270 tokens, 0 env hits
2. [https://neowiz.com:443/en/aboutus](https://neowiz.com:443/en/aboutus) — `en`, 160 tokens, 0 env hits
3. [https://neowiz.com:443/kr/aboutus](https://neowiz.com:443/kr/aboutus) — `ko`, 53 tokens, 0 env hits
4. [https://neowiz.com:443/kr/investor/sustainable](https://neowiz.com:443/kr/investor/sustainable) — `ko`, 93 tokens, 2 env hits — keywords: `sustainability`×1, `environmental`×1
5. [https://neowiz.com:443/kr/investor/sustainable/s37](https://neowiz.com:443/kr/investor/sustainable/s37) — `en`, 669 tokens, 27 env hits — keywords: `energy`×16, `water`×4, `solar`×2, `sustainability`×1, `environmental`×1, `emission`×1, `natural`×1, `recycling`×1
6. [https://neowiz.com:443/kr/investor/sustainable/s36](https://neowiz.com:443/kr/investor/sustainable/s36) — `ko`, 66 tokens, 0 env hits
7. [https://neowiz.com:443/kr/investor/sustainable/s30](https://neowiz.com:443/kr/investor/sustainable/s30) — `ko`, 72 tokens, 0 env hits
8. [https://neowiz.com:443/kr/investor/sustainable/s35](https://neowiz.com:443/kr/investor/sustainable/s35) — `ko`, 59 tokens, 0 env hits
9. [https://neowiz.com:443/kr/investor/sustainable/s34](https://neowiz.com:443/kr/investor/sustainable/s34) — `ko`, 51 tokens, 0 env hits
10. [https://neowiz.com:443/kr/investor/sustainable/s33](https://neowiz.com:443/kr/investor/sustainable/s33) — `ko`, 56 tokens, 0 env hits
11. [https://neowiz.com:443/kr/investor/sustainable/s32](https://neowiz.com:443/kr/investor/sustainable/s32) — `ko`, 56 tokens, 0 env hits
12. [https://neowiz.com:443/kr/investor/sustainable/s31](https://neowiz.com:443/kr/investor/sustainable/s31) — `ko`, 50 tokens, 0 env hits
13. [https://neowiz.com:443/kr/investor/sustainable?page=2&limit=10](https://neowiz.com:443/kr/investor/sustainable?page=2&limit=10) — `ko`, 72 tokens, 0 env hits
14. [https://neowiz.com:443/kr/investor/sustainable?page=3&limit=10](https://neowiz.com:443/kr/investor/sustainable?page=3&limit=10) — `ko`, 78 tokens, 0 env hits
15. [https://neowiz.com:443/kr/investor/sustainable?page=4&limit=10](https://neowiz.com:443/kr/investor/sustainable?page=4&limit=10) — `ko`, 79 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 16
- `water` × 4
- `sustainability` × 2
- `environmental` × 2
- `solar` × 2
- `emission` × 1
- `natural` × 1
- `recycling` × 1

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
