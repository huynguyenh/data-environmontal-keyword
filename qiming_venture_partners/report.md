# Word Count Report: https://www.qimingvc.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** zh-cn
- **languages_available:** zh (primary: `zh`)
- **translated:** 0
- **total_word_count:** 11,097
- **env_word_count:** 6
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `zh` → [https://qimingvc.com/](https://qimingvc.com/)

## Sources cited (pages crawled)

1. [https://qimingvc.com/](https://qimingvc.com/) — `zh-cn`, 63 tokens, 0 env hits
2. [https://qimingvc.com/cn/about](https://qimingvc.com/cn/about) — `zh-cn`, 3,207 tokens, 0 env hits
3. [https://qimingvc.com/en/about](https://qimingvc.com/en/about) — `en`, 4,667 tokens, 6 env hits — keywords: `environmental`×2, `energy`×1, `conservation`×1, `environment`×1, `sustainable`×1
4. [https://qimingvc.com/en](https://qimingvc.com/en) — `en`, 748 tokens, 0 env hits
5. [https://qimingvc.com/cn/portfolio](https://qimingvc.com/cn/portfolio) — `zh-cn`, 1,918 tokens, 0 env hits
6. [https://qimingvc.com/cn/insights](https://qimingvc.com/cn/insights) — `zh-cn`, 68 tokens, 0 env hits
7. [https://qimingvc.com/cn/team](https://qimingvc.com/cn/team) — `zh-cn`, 36 tokens, 0 env hits
8. [https://qimingvc.com/cn/newsroom](https://qimingvc.com/cn/newsroom) — `zh-cn`, 186 tokens, 0 env hits
9. [https://qimingvc.com/cn](https://qimingvc.com/cn) — `zh-cn`, 63 tokens, 0 env hits
10. [https://qimingvc.com/sitemap](https://qimingvc.com/sitemap) — `?`, 0 tokens, 0 env hits
11. [https://qimingvc.com/cn/home](https://qimingvc.com/cn/home) — `zh-cn`, 63 tokens, 0 env hits
12. [https://qimingvc.com/cn/job-detail.html](https://qimingvc.com/cn/job-detail.html) — `zh-cn`, 27 tokens, 0 env hits
13. [https://qimingvc.com/cn/ceo-say/%E9%A9%AC%E8%9C%82%E7%AA%9D](https://qimingvc.com/cn/ceo-say/%E9%A9%AC%E8%9C%82%E7%AA%9D) — `zh-cn`, 17 tokens, 0 env hits
14. [https://qimingvc.com/cn/ceo-say/%E4%BA%91%E7%9F%A5%E5%A3%B0](https://qimingvc.com/cn/ceo-say/%E4%BA%91%E7%9F%A5%E5%A3%B0) — `zh-cn`, 17 tokens, 0 env hits
15. [https://qimingvc.com/cn/ceo-say/%E6%B5%B7%E5%8D%9A%E6%80%9D%E5%88%9B](https://qimingvc.com/cn/ceo-say/%E6%B5%B7%E5%8D%9A%E6%80%9D%E5%88%9B) — `zh-cn`, 17 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 2
- `energy` × 1
- `conservation` × 1
- `environment` × 1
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
