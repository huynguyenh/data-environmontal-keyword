# Word Count Report: https://oup.vc

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 19,036
- **env_word_count:** 9
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://oup.vc/](https://oup.vc/)

## Sources cited (pages crawled)

1. [https://oup.vc/](https://oup.vc/) — `en`, 890 tokens, 2 env hits — keywords: `climate`×2
2. [https://oup.vc/founders-blog-about](https://oup.vc/founders-blog-about) — `en`, 812 tokens, 0 env hits
3. [https://oup.vc/approach](https://oup.vc/approach) — `en`, 962 tokens, 1 env hits — keywords: `environment`×1
4. [https://oup.vc/partner-institutions](https://oup.vc/partner-institutions) — `en`, 597 tokens, 0 env hits
5. [https://oup.vc/insights](https://oup.vc/insights) — `en`, 808 tokens, 0 env hits
6. [https://oup.vc/portfolio](https://oup.vc/portfolio) — `en`, 575 tokens, 0 env hits
7. [https://oup.vc/team](https://oup.vc/team) — `?`, 0 tokens, 0 env hits
8. [https://oup.vc/founders-blog](https://oup.vc/founders-blog) — `en`, 559 tokens, 0 env hits
9. [https://oup.vc/newsroom](https://oup.vc/newsroom) — `en`, 513 tokens, 0 env hits
10. [https://oup.vc/page-not-found](https://oup.vc/page-not-found) — `en`, 522 tokens, 0 env hits
11. [https://oup.vc/newsletter](https://oup.vc/newsletter) — `en`, 514 tokens, 0 env hits
12. [https://oup.vc/founders-blog/interview-with-janelle-molloy](https://oup.vc/founders-blog/interview-with-janelle-molloy) — `en`, 3,036 tokens, 0 env hits
13. [https://oup.vc/founders-blog/interview-with-ka-yee](https://oup.vc/founders-blog/interview-with-ka-yee) — `en`, 2,738 tokens, 0 env hits
14. [https://oup.vc/founders-blog/interview-with-ramille-shah-caralynn-nowinski-collens](https://oup.vc/founders-blog/interview-with-ramille-shah-caralynn-nowinski-collens) — `en`, 3,648 tokens, 5 env hits — keywords: `environment`×2, `environments`×1, `energy`×1, `natural`×1
15. [https://oup.vc/founders-blog/interview-with-lyndsey-linke](https://oup.vc/founders-blog/interview-with-lyndsey-linke) — `en`, 2,862 tokens, 1 env hits — keywords: `sustainable`×1

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `climate` × 2
- `environments` × 1
- `energy` × 1
- `natural` × 1
- `sustainable` × 1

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
