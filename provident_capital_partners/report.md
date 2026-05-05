# Word Count Report: https://www.procap-partners.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,403
- **env_word_count:** 11
- **env_orientation_raw:** 0.32%

## Multi-language alternates declared by site

- `en` → [https://procap-partners.com/](https://procap-partners.com/)

## Sources cited (pages crawled)

1. [https://procap-partners.com/](https://procap-partners.com/) — `en`, 93 tokens, 0 env hits
2. [https://procap-partners.com/about](https://procap-partners.com/about) — `en`, 272 tokens, 0 env hits
3. [https://procap-partners.com/post/merdeka-copper-gold-msci-esg-rating-upgraded-to-a](https://procap-partners.com/post/merdeka-copper-gold-msci-esg-rating-upgraded-to-a) — `en`, 67 tokens, 2 env hits — keywords: `environmental`×1, `sustainable`×1
4. [https://procap-partners.com/portfolio](https://procap-partners.com/portfolio) — `en`, 525 tokens, 2 env hits — keywords: `energy`×2
5. [https://procap-partners.com/partnerships](https://procap-partners.com/partnerships) — `en`, 270 tokens, 2 env hits — keywords: `environment`×2
6. [https://procap-partners.com/team](https://procap-partners.com/team) — `en`, 1,196 tokens, 0 env hits
7. [https://procap-partners.com/news](https://procap-partners.com/news) — `en`, 168 tokens, 1 env hits — keywords: `energy`×1
8. [https://procap-partners.com/technology](https://procap-partners.com/technology) — `en`, 230 tokens, 2 env hits — keywords: `energy`×2
9. [https://procap-partners.com/blog](https://procap-partners.com/blog) — `en`, 140 tokens, 1 env hits — keywords: `energy`×1
10. [https://procap-partners.com/post/tower-bersama-us-400-million-5-5-year-notes-offering](https://procap-partners.com/post/tower-bersama-us-400-million-5-5-year-notes-offering) — `en`, 45 tokens, 0 env hits
11. [https://procap-partners.com/post/merdeka-battery-materials-completion-of-hpal-financing](https://procap-partners.com/post/merdeka-battery-materials-completion-of-hpal-financing) — `en`, 141 tokens, 1 env hits — keywords: `energy`×1
12. [https://procap-partners.com/post/tower-bersama-full-year-2020-performance](https://procap-partners.com/post/tower-bersama-full-year-2020-performance) — `en`, 54 tokens, 0 env hits
13. [https://procap-partners.com/post/merdeka-copper-gold-moves-to-100-ownership-of-wetar-copper-mine](https://procap-partners.com/post/merdeka-copper-gold-moves-to-100-ownership-of-wetar-copper-mine) — `en`, 47 tokens, 0 env hits
14. [https://procap-partners.com/post/merdeka-copper-gold-announced-q3-2023-financial-performance](https://procap-partners.com/post/merdeka-copper-gold-announced-q3-2023-financial-performance) — `en`, 82 tokens, 0 env hits
15. [https://procap-partners.com/post/merdeka-copper-gold-announced-fy-2023-financial-performance](https://procap-partners.com/post/merdeka-copper-gold-announced-fy-2023-financial-performance) — `en`, 73 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 7
- `environment` × 2
- `environmental` × 1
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
