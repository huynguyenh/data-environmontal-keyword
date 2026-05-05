# Word Count Report: https://www.delightcapital.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 11
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 3,124
- **env_word_count:** 13
- **env_orientation_raw:** 0.42%

## Sources cited (pages crawled)

1. [https://delightcapital.com/](https://delightcapital.com/) — `en`, 350 tokens, 0 env hits
2. [https://delightcapital.com/delight-technology.html](https://delightcapital.com/delight-technology.html) — `en`, 431 tokens, 11 env hits — keywords: `sustainable`×5, `climate`×3, `waste`×1, `pollution`×1, `emissions`×1
3. [https://delightcapital.com/bio-matthew.html](https://delightcapital.com/bio-matthew.html) — `en`, 153 tokens, 0 env hits
4. [https://delightcapital.com/bio-james-ng.html](https://delightcapital.com/bio-james-ng.html) — `en`, 220 tokens, 0 env hits
5. [https://delightcapital.com/bio-toonlee-ng.html](https://delightcapital.com/bio-toonlee-ng.html) — `en`, 226 tokens, 0 env hits
6. [https://delightcapital.com/index.html](https://delightcapital.com/index.html) — `en`, 350 tokens, 0 env hits
7. [https://delightcapital.com/bio-darren.html](https://delightcapital.com/bio-darren.html) — `en`, 211 tokens, 0 env hits
8. [https://delightcapital.com/bio-maisy-ng.html](https://delightcapital.com/bio-maisy-ng.html) — `en`, 251 tokens, 0 env hits
9. [https://delightcapital.com/delight-real-estate.html](https://delightcapital.com/delight-real-estate.html) — `en`, 396 tokens, 0 env hits
10. [https://delightcapital.com/bio-david.html](https://delightcapital.com/bio-david.html) — `en`, 229 tokens, 0 env hits
11. [https://delightcapital.com/bio-james-ong.html](https://delightcapital.com/bio-james-ong.html) — `en`, 307 tokens, 2 env hits — keywords: `sustainable`×2
12. [https://delightcapital.com/delight-technology](https://delightcapital.com/delight-technology) — `?`, 0 tokens, 0 env hits
13. [https://delightcapital.com/delight-real-estate](https://delightcapital.com/delight-real-estate) — `?`, 0 tokens, 0 env hits
14. [https://delightcapital.com/bio-maisy-ng](https://delightcapital.com/bio-maisy-ng) — `?`, 0 tokens, 0 env hits
15. [https://delightcapital.com/bio-david](https://delightcapital.com/bio-david) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 7
- `climate` × 3
- `waste` × 1
- `pollution` × 1
- `emissions` × 1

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
