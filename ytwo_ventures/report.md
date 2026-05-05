# Word Count Report: https://www.y2.finance

## Summary

- **crawl_status:** partial
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 6,055
- **env_word_count:** 6
- **env_orientation_raw:** 0.10%

## Sources cited (pages crawled)

1. [https://y2.finance/](https://y2.finance/) — `en`, 465 tokens, 6 env hits — keywords: `sustainable`×3, `sustainability`×3
2. [https://y2.finance/team](https://y2.finance/team) — `en`, 135 tokens, 0 env hits
3. [https://y2.finance/validator](https://y2.finance/validator) — `en`, 270 tokens, 0 env hits
4. [https://y2.finance/page31640006.html](https://y2.finance/page31640006.html) — `en`, 507 tokens, 0 env hits
5. [https://y2.finance/shardeum](https://y2.finance/shardeum) — `en`, 669 tokens, 0 env hits
6. [https://y2.finance/page31516469.html](https://y2.finance/page31516469.html) — `en`, 395 tokens, 0 env hits
7. [https://y2.finance/page31671229.html](https://y2.finance/page31671229.html) — `en`, 104 tokens, 0 env hits
8. [https://y2.finance/nodes](https://y2.finance/nodes) — `en`, 20 tokens, 0 env hits
9. [https://y2.finance/ru/team](https://y2.finance/ru/team) — `mixed`, 771 tokens, 0 env hits
10. [https://y2.finance/page31833052.html](https://y2.finance/page31833052.html) — `el`, 1,228 tokens, 0 env hits
11. [https://y2.finance/babylon](https://y2.finance/babylon) — `en`, 822 tokens, 0 env hits
12. [https://y2.finance/page51903369.html](https://y2.finance/page51903369.html) — `en`, 669 tokens, 0 env hits
13. [https://y2.finance/ru](https://y2.finance/ru) — `?`, 0 tokens, 0 env hits
14. [https://y2.finance/privatequity](https://y2.finance/privatequity) — `?`, 0 tokens, 0 env hits
15. [https://y2.finance/ru/privatequity](https://y2.finance/ru/privatequity) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 3
- `sustainability` × 3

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
