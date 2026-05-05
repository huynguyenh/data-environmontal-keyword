# Word Count Report: https://www.gandelinvest.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 2,206
- **env_word_count:** 5
- **env_orientation_raw:** 0.23%

## Sources cited (pages crawled)

1. [https://gandelinvest.com/](https://gandelinvest.com/) — `en`, 16 tokens, 0 env hits
2. [https://gandelinvest.com/about-us](https://gandelinvest.com/about-us) — `en`, 86 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://gandelinvest.com/portfolio](https://gandelinvest.com/portfolio) — `en`, 1,012 tokens, 3 env hits — keywords: `waste`×1, `sustainable`×1, `carbon`×1
4. [https://gandelinvest.com/our-team](https://gandelinvest.com/our-team) — `en`, 58 tokens, 0 env hits
5. [https://gandelinvest.com/success-stories](https://gandelinvest.com/success-stories) — `en`, 473 tokens, 0 env hits
6. [https://gandelinvest.com/team/john-carter](https://gandelinvest.com/team/john-carter) — `en`, 135 tokens, 0 env hits
7. [https://gandelinvest.com/team/adam-gandel](https://gandelinvest.com/team/adam-gandel) — `en`, 72 tokens, 0 env hits
8. [https://gandelinvest.com/team/gary-waisman](https://gandelinvest.com/team/gary-waisman) — `en`, 53 tokens, 0 env hits
9. [https://gandelinvest.com/team/manon-dennison](https://gandelinvest.com/team/manon-dennison) — `en`, 63 tokens, 0 env hits
10. [https://gandelinvest.com/team/emma-tibballs](https://gandelinvest.com/team/emma-tibballs) — `en`, 67 tokens, 1 env hits — keywords: `sustainable`×1
11. [https://gandelinvest.com/team/daniel-avrutis](https://gandelinvest.com/team/daniel-avrutis) — `en`, 77 tokens, 0 env hits
12. [https://gandelinvest.com/team/romane-delvallee](https://gandelinvest.com/team/romane-delvallee) — `en`, 94 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 3
- `waste` × 1
- `carbon` × 1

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
