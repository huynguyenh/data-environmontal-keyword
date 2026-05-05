# Word Count Report: https://www.supercandy.asia

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 3,107
- **env_word_count:** 14
- **env_orientation_raw:** 0.45%

## Sources cited (pages crawled)

1. [https://supercandy.asia/](https://supercandy.asia/) — `en`, 538 tokens, 3 env hits — keywords: `sustainable`×2, `environment`×1
2. [https://supercandy.asia/en/about-us](https://supercandy.asia/en/about-us) — `en`, 682 tokens, 5 env hits — keywords: `sustainable`×3, `environment`×2
3. [https://supercandy.asia/cn/home](https://supercandy.asia/cn/home) — `en`, 190 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://supercandy.asia/cn/about-us](https://supercandy.asia/cn/about-us) — `zh-cn`, 45 tokens, 0 env hits
5. [https://supercandy.asia/en/portfolio](https://supercandy.asia/en/portfolio) — `en`, 108 tokens, 0 env hits
6. [https://supercandy.asia/cn/portfolio](https://supercandy.asia/cn/portfolio) — `en`, 49 tokens, 0 env hits
7. [https://supercandy.asia/cn/portfolio?type=%E6%88%BF%E5%9C%B0%E4%BA%A7%E7%A7%81%E5%8B%9F%E8%82%A1%E6%9D%83%E6%8A%95%E8%B5%84](https://supercandy.asia/cn/portfolio?type=%E6%88%BF%E5%9C%B0%E4%BA%A7%E7%A7%81%E5%8B%9F%E8%82%A1%E6%9D%83%E6%8A%95%E8%B5%84) — `en`, 49 tokens, 0 env hits
8. [https://supercandy.asia/cn/portfolio?type=%E9%A3%8E%E9%99%A9%E6%8A%95%E8%B5%84](https://supercandy.asia/cn/portfolio?type=%E9%A3%8E%E9%99%A9%E6%8A%95%E8%B5%84) — `en`, 49 tokens, 0 env hits
9. [https://supercandy.asia/portfolio-en/the-pod-beach-road](https://supercandy.asia/portfolio-en/the-pod-beach-road) — `en`, 134 tokens, 0 env hits
10. [https://supercandy.asia/site/about-us](https://supercandy.asia/site/about-us) — `en`, 682 tokens, 5 env hits — keywords: `sustainable`×3, `environment`×2
11. [https://supercandy.asia/portfolio-en/landed-development-fund](https://supercandy.asia/portfolio-en/landed-development-fund) — `en`, 271 tokens, 0 env hits
12. [https://supercandy.asia/portfolio-cn/bo-de-hai-tan-lu](https://supercandy.asia/portfolio-cn/bo-de-hai-tan-lu) — `en`, 40 tokens, 0 env hits
13. [https://supercandy.asia/portfolio-cn/tu-di-kai-fa-ji-jin](https://supercandy.asia/portfolio-cn/tu-di-kai-fa-ji-jin) — `zh-cn`, 54 tokens, 0 env hits
14. [https://supercandy.asia/site/portfolio?type=Real+Estate](https://supercandy.asia/site/portfolio?type=Real+Estate) — `en`, 108 tokens, 0 env hits
15. [https://supercandy.asia/site/portfolio?type=Venture+Capital](https://supercandy.asia/site/portfolio?type=Venture+Capital) — `en`, 108 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 9
- `environment` × 5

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
