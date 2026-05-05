# Word Count Report: https://www.javelinwealth.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,052
- **env_word_count:** 8
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://javelinwealth.com/](https://javelinwealth.com/)

## Sources cited (pages crawled)

1. [https://javelinwealth.com/](https://javelinwealth.com/) — `en`, 1,841 tokens, 0 env hits
2. [https://javelinwealth.com/how-to-prepare-for-compliance-rather-than-complain-about-it](https://javelinwealth.com/how-to-prepare-for-compliance-rather-than-complain-about-it) — `en`, 1,177 tokens, 1 env hits — keywords: `wasting`×1
3. [https://javelinwealth.com/ajax.txt](https://javelinwealth.com/ajax.txt) — `?`, 0 tokens, 0 env hits
4. [https://javelinwealth.com/blog](https://javelinwealth.com/blog) — `en`, 623 tokens, 0 env hits
5. [https://javelinwealth.com/ceo-of-javelin-wealth-mangement-on-bloomberg-daybreak-asia](https://javelinwealth.com/ceo-of-javelin-wealth-mangement-on-bloomberg-daybreak-asia) — `en`, 722 tokens, 0 env hits
6. [https://javelinwealth.com/how-ultra-high-net-worth-individuals-can-plan-fortheir-future](https://javelinwealth.com/how-ultra-high-net-worth-individuals-can-plan-fortheir-future) — `en`, 814 tokens, 0 env hits
7. [https://javelinwealth.com/better-than-it-seemed-q1-2023-review](https://javelinwealth.com/better-than-it-seemed-q1-2023-review) — `en`, 803 tokens, 0 env hits
8. [https://javelinwealth.com/inflation-and-more-inflation](https://javelinwealth.com/inflation-and-more-inflation) — `en`, 790 tokens, 0 env hits
9. [https://javelinwealth.com/polka-mishra-at-eicns](https://javelinwealth.com/polka-mishra-at-eicns) — `en`, 924 tokens, 2 env hits — keywords: `energy`×1, `environment`×1
10. [https://javelinwealth.com/hanging-onto-fundamentals-2023investment-climate](https://javelinwealth.com/hanging-onto-fundamentals-2023investment-climate) — `en`, 700 tokens, 2 env hits — keywords: `climate`×2
11. [https://javelinwealth.com/creating-opportunities-out-of-risks](https://javelinwealth.com/creating-opportunities-out-of-risks) — `en`, 721 tokens, 0 env hits
12. [https://javelinwealth.com/2022-year-in-review](https://javelinwealth.com/2022-year-in-review) — `en`, 827 tokens, 0 env hits
13. [https://javelinwealth.com/resilient-against-inflation-oil](https://javelinwealth.com/resilient-against-inflation-oil) — `en`, 717 tokens, 0 env hits
14. [https://javelinwealth.com/turn-a-recession-into-investment-opportunities](https://javelinwealth.com/turn-a-recession-into-investment-opportunities) — `en`, 699 tokens, 3 env hits — keywords: `preserve`×1, `environment`×1, `natural`×1
15. [https://javelinwealth.com/the-true-cost-of-a-family-office](https://javelinwealth.com/the-true-cost-of-a-family-office) — `en`, 694 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 2
- `climate` × 2
- `wasting` × 1
- `energy` × 1
- `preserve` × 1
- `natural` × 1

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
