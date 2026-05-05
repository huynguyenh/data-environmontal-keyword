# Word Count Report: https://haf.vc

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,197
- **env_word_count:** 6
- **env_orientation_raw:** 0.14%

## Multi-language alternates declared by site

- `en` → [https://haf.vc/](https://haf.vc/)

## Sources cited (pages crawled)

1. [https://haf.vc/](https://haf.vc/) — `en`, 535 tokens, 0 env hits
2. [https://haf.vc/about-us](https://haf.vc/about-us) — `en`, 330 tokens, 1 env hits — keywords: `environment`×1
3. [https://haf.vc/thesis](https://haf.vc/thesis) — `en`, 397 tokens, 0 env hits
4. [https://haf.vc/cdn-cgi/l/email-protection](https://haf.vc/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
5. [https://haf.vc/resources](https://haf.vc/resources) — `en`, 301 tokens, 2 env hits — keywords: `climate`×2
6. [https://haf.vc/pitch-to-us](https://haf.vc/pitch-to-us) — `en`, 55 tokens, 0 env hits
7. [https://haf.vc/team](https://haf.vc/team) — `en`, 54 tokens, 0 env hits
8. [https://haf.vc/portfolio](https://haf.vc/portfolio) — `en`, 52 tokens, 0 env hits
9. [https://haf.vc/team/abhishek-nori](https://haf.vc/team/abhishek-nori) — `en`, 156 tokens, 0 env hits
10. [https://haf.vc/team/medha-mallela](https://haf.vc/team/medha-mallela) — `en`, 127 tokens, 0 env hits
11. [https://haf.vc/team/mahima-rao](https://haf.vc/team/mahima-rao) — `en`, 137 tokens, 0 env hits
12. [https://haf.vc/team/rathnakar-samavedam](https://haf.vc/team/rathnakar-samavedam) — `en`, 230 tokens, 0 env hits
13. [https://haf.vc/team/kalyan-sivalenka](https://haf.vc/team/kalyan-sivalenka) — `en`, 239 tokens, 2 env hits — keywords: `natural`×1, `sustainable`×1
14. [https://haf.vc/news/hyderabad-angels-fund-haf-launches-sebi-category-1-fund-to-boost-early-stage-startup-investments](https://haf.vc/news/hyderabad-angels-fund-haf-launches-sebi-category-1-fund-to-boost-early-stage-startup-investments) — `en`, 750 tokens, 0 env hits
15. [https://haf.vc/news/funding-and-acquisitions-in-indian-startup-this-week](https://haf.vc/news/funding-and-acquisitions-in-indian-startup-this-week) — `en`, 834 tokens, 1 env hits — keywords: `climate`×1

## Env-word breakdown (matched, in original language)

- `climate` × 3
- `environment` × 1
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
