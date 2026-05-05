# Word Count Report: https://www.fifthera.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,839
- **env_word_count:** 15
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `en` → [https://fifthera.com/](https://fifthera.com/)

## Sources cited (pages crawled)

1. [https://fifthera.com/](https://fifthera.com/) — `en`, 471 tokens, 0 env hits
2. [https://fifthera.com/values](https://fifthera.com/values) — `en`, 335 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://fifthera.com/newsletter/keep-your-head-when-all-about-you-are-losing-theirs](https://fifthera.com/newsletter/keep-your-head-when-all-about-you-are-losing-theirs) — `en`, 2,290 tokens, 1 env hits — keywords: `preserving`×1
4. [https://fifthera.com/about](https://fifthera.com/about) — `en`, 471 tokens, 0 env hits
5. [https://fifthera.com/partners/cvicudiomu4srlv956jereul7yx5lq](https://fifthera.com/partners/cvicudiomu4srlv956jereul7yx5lq) — `en`, 39 tokens, 0 env hits
6. [https://fifthera.com/blocktalk-2025](https://fifthera.com/blocktalk-2025) — `?`, 0 tokens, 0 env hits
7. [https://fifthera.com/newsletter/us-quietly-lays-foundation-for-next-generation-of-financial-markets](https://fifthera.com/newsletter/us-quietly-lays-foundation-for-next-generation-of-financial-markets) — `en`, 1,057 tokens, 0 env hits
8. [https://fifthera.com/webinars-upcoming](https://fifthera.com/webinars-upcoming) — `en`, 123 tokens, 0 env hits
9. [https://fifthera.com/newsletter/the-end-of-the-beginning-what-happens-next-and-a-tether-case-study](https://fifthera.com/newsletter/the-end-of-the-beginning-what-happens-next-and-a-tether-case-study) — `en`, 2,091 tokens, 3 env hits — keywords: `energy`×2, `erode`×1
10. [https://fifthera.com/newsletter/the-case-for-hope-in-the-age-of-ai](https://fifthera.com/newsletter/the-case-for-hope-in-the-age-of-ai) — `en`, 1,711 tokens, 10 env hits — keywords: `climate`×3, `energy`×2, `erode`×1, `erosion`×1, `environment`×1, `waste`×1, `ecological`×1
11. [https://fifthera.com/resources](https://fifthera.com/resources) — `en`, 518 tokens, 0 env hits
12. [https://fifthera.com/blockchain](https://fifthera.com/blockchain) — `en`, 560 tokens, 0 env hits
13. [https://fifthera.com/partners/xxz2u9wuvc06cpxo20g7nt2pmqgvqb](https://fifthera.com/partners/xxz2u9wuvc06cpxo20g7nt2pmqgvqb) — `en`, 39 tokens, 0 env hits
14. [https://fifthera.com/adoption](https://fifthera.com/adoption) — `en`, 75 tokens, 0 env hits
15. [https://fifthera.com/scenarios](https://fifthera.com/scenarios) — `en`, 59 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 4
- `climate` × 3
- `erode` × 2
- `sustainable` × 1
- `preserving` × 1
- `erosion` × 1
- `environment` × 1
- `waste` × 1
- `ecological` × 1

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
