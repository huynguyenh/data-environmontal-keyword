# Word Count Report: https://www.floriventures.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 6,823
- **env_word_count:** 30
- **env_orientation_raw:** 0.44%

## Sources cited (pages crawled)

1. [https://floriventures.com/](https://floriventures.com/) — `en`, 294 tokens, 2 env hits — keywords: `climate`×1, `carbon`×1
2. [https://floriventures.com/companies](https://floriventures.com/companies) — `en`, 225 tokens, 3 env hits — keywords: `carbon`×2, `climate`×1
3. [https://floriventures.com/team](https://floriventures.com/team) — `en`, 91 tokens, 0 env hits
4. [https://floriventures.com/coming-soon](https://floriventures.com/coming-soon) — `en`, 33 tokens, 0 env hits
5. [https://floriventures.com/news/barcelona-blockchain-week](https://floriventures.com/news/barcelona-blockchain-week) — `en`, 762 tokens, 0 env hits
6. [https://floriventures.com/news/blockchain-bridges](https://floriventures.com/news/blockchain-bridges) — `en`, 810 tokens, 1 env hits — keywords: `environment`×1
7. [https://floriventures.com/about](https://floriventures.com/about) — `?`, 0 tokens, 0 env hits
8. [https://floriventures.com/news/defi](https://floriventures.com/news/defi) — `en`, 818 tokens, 1 env hits — keywords: `environment`×1
9. [https://floriventures.com/news/demo-day-1-recap](https://floriventures.com/news/demo-day-1-recap) — `en`, 1,217 tokens, 4 env hits — keywords: `climate`×2, `environmental`×1, `carbon`×1
10. [https://floriventures.com/news/end-of-year-recap](https://floriventures.com/news/end-of-year-recap) — `en`, 705 tokens, 0 env hits
11. [https://floriventures.com/community](https://floriventures.com/community) — `en`, 225 tokens, 3 env hits — keywords: `carbon`×2, `climate`×1
12. [https://floriventures.com/news/financial-regulation-explained-why-it-matters](https://floriventures.com/news/financial-regulation-explained-why-it-matters) — `en`, 57 tokens, 0 env hits
13. [https://floriventures.com/news/florish](https://floriventures.com/news/florish) — `en`, 79 tokens, 0 env hits
14. [https://floriventures.com/news/hello-world](https://floriventures.com/news/hello-world) — `en`, 749 tokens, 5 env hits — keywords: `ecological`×2, `carbon`×1, `pollution`×1, `natural`×1
15. [https://floriventures.com/news/my-next-step](https://floriventures.com/news/my-next-step) — `en`, 758 tokens, 11 env hits — keywords: `natural`×3, `sustainable`×2, `conservation`×2, `ecological`×1, `environmental`×1, `climate`×1, `carbon`×1

## Env-word breakdown (matched, in original language)

- `carbon` × 8
- `climate` × 6
- `natural` × 4
- `ecological` × 3
- `environment` × 2
- `environmental` × 2
- `sustainable` × 2
- `conservation` × 2
- `pollution` × 1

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
