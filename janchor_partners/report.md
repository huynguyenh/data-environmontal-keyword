# Word Count Report: https://www.janchorpartners.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,778
- **env_word_count:** 22
- **env_orientation_raw:** 0.46%

## Multi-language alternates declared by site

- `en` → [https://janchorpartners.com/](https://janchorpartners.com/)

## Sources cited (pages crawled)

1. [https://janchorpartners.com/](https://janchorpartners.com/) — `en`, 172 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://janchorpartners.com/about-us](https://janchorpartners.com/about-us) — `en`, 387 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://janchorpartners.com/sustainability](https://janchorpartners.com/sustainability) — `en`, 369 tokens, 9 env hits — keywords: `sustainability`×2, `sustainable`×1, `environmental`×1, `environment`×1, `recharge`×1, `recycles`×1, `waste`×1, `recycling`×1
4. [https://janchorpartners.com/zh-hans/sustainability](https://janchorpartners.com/zh-hans/sustainability) — `zh-cn`, 12 tokens, 1 env hits — keywords: `recycles`×1
5. [https://janchorpartners.com/zh-hans/about-us](https://janchorpartners.com/zh-hans/about-us) — `zh-cn`, 9 tokens, 0 env hits
6. [https://janchorpartners.com/ja](https://janchorpartners.com/ja) — `ja`, 17 tokens, 0 env hits
7. [https://janchorpartners.com/industrialist-investing](https://janchorpartners.com/industrialist-investing) — `en`, 408 tokens, 2 env hits — keywords: `sustainable`×2
8. [https://janchorpartners.com/zh-hans](https://janchorpartners.com/zh-hans) — `zh-cn`, 5 tokens, 0 env hits
9. [https://janchorpartners.com/stewardship](https://janchorpartners.com/stewardship) — `en`, 822 tokens, 1 env hits — keywords: `sustainable`×1
10. [https://janchorpartners.com/partner-login](https://janchorpartners.com/partner-login) — `en`, 8 tokens, 0 env hits
11. [https://janchorpartners.com/team](https://janchorpartners.com/team) — `en`, 944 tokens, 3 env hits — keywords: `energy`×3
12. [https://janchorpartners.com/zh-hans/partner-login](https://janchorpartners.com/zh-hans/partner-login) — `en`, 8 tokens, 0 env hits
13. [https://janchorpartners.com/zh-hant/%e5%af%a6%e6%a5%ad%e5%ae%b6%e6%8a%95%e8%b3%87](https://janchorpartners.com/zh-hant/%e5%af%a6%e6%a5%ad%e5%ae%b6%e6%8a%95%e8%b3%87) — `en`, 408 tokens, 2 env hits — keywords: `sustainable`×2
14. [https://janchorpartners.com/zh-hant/%e7%ae%a1%e7%90%86](https://janchorpartners.com/zh-hant/%e7%ae%a1%e7%90%86) — `en`, 822 tokens, 1 env hits — keywords: `sustainable`×1
15. [https://janchorpartners.com/zh-hant/%e9%97%9c%e6%96%bc%e6%88%91%e5%80%91](https://janchorpartners.com/zh-hant/%e9%97%9c%e6%96%bc%e6%88%91%e5%80%91) — `en`, 387 tokens, 1 env hits — keywords: `sustainable`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 10
- `energy` × 3
- `sustainability` × 2
- `recycles` × 2
- `environmental` × 1
- `environment` × 1
- `recharge` × 1
- `waste` × 1
- `recycling` × 1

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
