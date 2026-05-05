# Word Count Report: https://www.brisbaneangels.com.au

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,600
- **env_word_count:** 2
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://brisbaneangels.com.au/](https://brisbaneangels.com.au/)

## Sources cited (pages crawled)

1. [https://brisbaneangels.com.au/](https://brisbaneangels.com.au/) — `en`, 208 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://brisbaneangels.com.au/portfolio](https://brisbaneangels.com.au/portfolio) — `?`, 0 tokens, 0 env hits
3. [https://brisbaneangels.com.au/investment-portfolio](https://brisbaneangels.com.au/investment-portfolio) — `en`, 43 tokens, 0 env hits
4. [https://brisbaneangels.com.au/sponsors](https://brisbaneangels.com.au/sponsors) — `mixed`, 4 tokens, 0 env hits
5. [https://brisbaneangels.com.au/search](https://brisbaneangels.com.au/search) — `af`, 4 tokens, 0 env hits
6. [https://brisbaneangels.com.au/resources](https://brisbaneangels.com.au/resources) — `en`, 56 tokens, 0 env hits
7. [https://brisbaneangels.com.au/testimonials](https://brisbaneangels.com.au/testimonials) — `en`, 26 tokens, 0 env hits
8. [https://brisbaneangels.com.au/connect](https://brisbaneangels.com.au/connect) — `nl`, 3 tokens, 0 env hits
9. [https://brisbaneangels.com.au/angels](https://brisbaneangels.com.au/angels) — `en`, 188 tokens, 0 env hits
10. [https://brisbaneangels.com.au/founders](https://brisbaneangels.com.au/founders) — `en`, 755 tokens, 0 env hits
11. [https://brisbaneangels.com.au/home](https://brisbaneangels.com.au/home) — `en`, 208 tokens, 1 env hits — keywords: `sustainable`×1
12. [https://brisbaneangels.com.au/investor-mixer](https://brisbaneangels.com.au/investor-mixer) — `en`, 945 tokens, 0 env hits
13. [https://brisbaneangels.com.au/investor-mixer/2021/12/7/ba-members-meeting-invite-only-fnc48-rh6cj-gtgsb-hxbxj-5d46n-d55l6-kmk78](https://brisbaneangels.com.au/investor-mixer/2021/12/7/ba-members-meeting-invite-only-fnc48-rh6cj-gtgsb-hxbxj-5d46n-d55l6-kmk78) — `en`, 51 tokens, 0 env hits
14. [https://brisbaneangels.com.au/investor-mixer/2019/12/3/ba-members-meeting-invite-only-ynmhr-wk9nn-zx9e3-mswxk-3rtst-rlzdy](https://brisbaneangels.com.au/investor-mixer/2019/12/3/ba-members-meeting-invite-only-ynmhr-wk9nn-zx9e3-mswxk-3rtst-rlzdy) — `en`, 57 tokens, 0 env hits
15. [https://brisbaneangels.com.au/investor-mixer/2019/12/3/ba-members-meeting-invite-only-ynmhr-wk9nn-zx9e3-mswxk-3rtst](https://brisbaneangels.com.au/investor-mixer/2019/12/3/ba-members-meeting-invite-only-ynmhr-wk9nn-zx9e3-mswxk-3rtst) — `en`, 52 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2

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
