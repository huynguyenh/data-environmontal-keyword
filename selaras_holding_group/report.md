# Word Count Report: https://www.selarasholding.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,759
- **env_word_count:** 2
- **env_orientation_raw:** 0.01%

## Multi-language alternates declared by site

- `en` → [https://selarasholding.com/](https://selarasholding.com/)

## Sources cited (pages crawled)

1. [https://selarasholding.com/](https://selarasholding.com/) — `en`, 1,024 tokens, 0 env hits
2. [https://selarasholding.com/about-us-2](https://selarasholding.com/about-us-2) — `en`, 1,057 tokens, 1 env hits — keywords: `environmental`×1
3. [https://selarasholding.com/subsidiary](https://selarasholding.com/subsidiary) — `en`, 1,103 tokens, 1 env hits — keywords: `environment`×1
4. [https://selarasholding.com/development](https://selarasholding.com/development) — `en`, 1,117 tokens, 0 env hits
5. [https://selarasholding.com/2015/08/21/nine-reasons-to-buy-condo-unit-at-grande-valore](https://selarasholding.com/2015/08/21/nine-reasons-to-buy-condo-unit-at-grande-valore) — `en`, 937 tokens, 0 env hits
6. [https://selarasholding.com/2018/01/21/mandaya-medical-group-plans-to-build-mandaya-royal-hospital-puri-metland-cyber-city](https://selarasholding.com/2018/01/21/mandaya-medical-group-plans-to-build-mandaya-royal-hospital-puri-metland-cyber-city) — `en`, 807 tokens, 0 env hits
7. [https://selarasholding.com/executive-team](https://selarasholding.com/executive-team) — `en`, 864 tokens, 0 env hits
8. [https://selarasholding.com/2016/02/22/launching-holidya-in-cikarang-jababeka](https://selarasholding.com/2016/02/22/launching-holidya-in-cikarang-jababeka) — `en`, 799 tokens, 0 env hits
9. [https://selarasholding.com/videos](https://selarasholding.com/videos) — `en`, 812 tokens, 0 env hits
10. [https://selarasholding.com/investment](https://selarasholding.com/investment) — `en`, 948 tokens, 0 env hits
11. [https://selarasholding.com/news](https://selarasholding.com/news) — `en`, 996 tokens, 0 env hits
12. [https://selarasholding.com/cdn-cgi/l/email-protection](https://selarasholding.com/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
13. [https://selarasholding.com/2015/08/07/gande-valore-condominium-an-oasis-in-the-industrial-park](https://selarasholding.com/2015/08/07/gande-valore-condominium-an-oasis-in-the-industrial-park) — `en`, 803 tokens, 0 env hits
14. [https://selarasholding.com/category/uncategorized](https://selarasholding.com/category/uncategorized) — `en`, 1,246 tokens, 0 env hits
15. [https://selarasholding.com/author/adminlogin](https://selarasholding.com/author/adminlogin) — `en`, 1,246 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 1
- `environment` × 1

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
