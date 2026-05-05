# Word Count Report: https://www.epistemecap.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,917
- **env_word_count:** 2
- **env_orientation_raw:** 0.01%

## Multi-language alternates declared by site

- `en` → [https://epistemecap.com/](https://epistemecap.com/)

## Sources cited (pages crawled)

1. [https://epistemecap.com/](https://epistemecap.com/) — `en`, 903 tokens, 0 env hits
2. [https://epistemecap.com/about/philosophy](https://epistemecap.com/about/philosophy) — `en`, 930 tokens, 0 env hits
3. [https://epistemecap.com/about](https://epistemecap.com/about) — `en`, 930 tokens, 0 env hits
4. [https://epistemecap.com/about/team](https://epistemecap.com/about/team) — `en`, 1,604 tokens, 0 env hits
5. [https://epistemecap.com/about/culture](https://epistemecap.com/about/culture) — `en`, 907 tokens, 1 env hits — keywords: `environment`×1
6. [https://epistemecap.com/investment-programs/investment-solutions](https://epistemecap.com/investment-programs/investment-solutions) — `en`, 931 tokens, 0 env hits
7. [https://epistemecap.com/investment-programs/risk-management](https://epistemecap.com/investment-programs/risk-management) — `en`, 998 tokens, 0 env hits
8. [https://epistemecap.com/cdn-cgi/l/email-protection](https://epistemecap.com/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
9. [https://epistemecap.com/investor-login](https://epistemecap.com/investor-login) — `en`, 868 tokens, 0 env hits
10. [https://epistemecap.com/news](https://epistemecap.com/news) — `en`, 886 tokens, 0 env hits
11. [https://epistemecap.com/investment-programs/episteme-systematic-quest](https://epistemecap.com/investment-programs/episteme-systematic-quest) — `en`, 1,083 tokens, 1 env hits — keywords: `environments`×1
12. [https://epistemecap.com/investment-programs](https://epistemecap.com/investment-programs) — `en`, 936 tokens, 0 env hits
13. [https://epistemecap.com/news/hfm-european-performance-awards-2021](https://epistemecap.com/news/hfm-european-performance-awards-2021) — `en`, 1,011 tokens, 0 env hits
14. [https://epistemecap.com/news/hfm-european-quant-hedge-fund-performance-awards-2020](https://epistemecap.com/news/hfm-european-quant-hedge-fund-performance-awards-2020) — `en`, 1,024 tokens, 0 env hits
15. [https://epistemecap.com/news/epistemes-us-office-has-moved](https://epistemecap.com/news/epistemes-us-office-has-moved) — `en`, 906 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 1
- `environments` × 1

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
