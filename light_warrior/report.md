# Word Count Report: https://www.lightwarrior.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,315
- **env_word_count:** 36
- **env_orientation_raw:** 0.83%

## Multi-language alternates declared by site

- `en` → [https://lightwarrior.com/](https://lightwarrior.com/)

## Sources cited (pages crawled)

1. [https://lightwarrior.com/](https://lightwarrior.com/) — `en`, 279 tokens, 1 env hits — keywords: `environmental`×1
2. [https://lightwarrior.com/about](https://lightwarrior.com/about) — `en`, 375 tokens, 4 env hits — keywords: `sustainable`×1, `environmental`×1, `natural`×1, `environment`×1
3. [https://lightwarrior.com/media](https://lightwarrior.com/media) — `en`, 121 tokens, 1 env hits — keywords: `carbon`×1
4. [https://lightwarrior.com/conscious-investment-management-releases-2023-impact-report](https://lightwarrior.com/conscious-investment-management-releases-2023-impact-report) — `en`, 233 tokens, 0 env hits
5. [https://lightwarrior.com/conscious-investment-management-recognised-by-riaa-as-a-responsible-investment-leader-2023](https://lightwarrior.com/conscious-investment-management-recognised-by-riaa-as-a-responsible-investment-leader-2023) — `en`, 168 tokens, 0 env hits
6. [https://lightwarrior.com/our-investments/investments](https://lightwarrior.com/our-investments/investments) — `en`, 67 tokens, 0 env hits
7. [https://lightwarrior.com/our-investments/ventures](https://lightwarrior.com/our-investments/ventures) — `en`, 595 tokens, 2 env hits — keywords: `sustainable`×1, `sustainability`×1
8. [https://lightwarrior.com/get-in-touch](https://lightwarrior.com/get-in-touch) — `en`, 153 tokens, 0 env hits
9. [https://lightwarrior.com/our-team](https://lightwarrior.com/our-team) — `en`, 706 tokens, 1 env hits — keywords: `environmentally`×1
10. [https://lightwarrior.com/our-businesses](https://lightwarrior.com/our-businesses) — `?`, 0 tokens, 0 env hits
11. [https://lightwarrior.com/our-investments/conscious-investment-management](https://lightwarrior.com/our-investments/conscious-investment-management) — `en`, 194 tokens, 5 env hits — keywords: `sustainable`×2, `environmental`×1, `environment`×1, `climate`×1
12. [https://lightwarrior.com/our-investments](https://lightwarrior.com/our-investments) — `en`, 157 tokens, 1 env hits — keywords: `environmental`×1
13. [https://lightwarrior.com/our-investments/community](https://lightwarrior.com/our-investments/community) — `en`, 548 tokens, 1 env hits — keywords: `climate`×1
14. [https://lightwarrior.com/our-investments/wanderlust](https://lightwarrior.com/our-investments/wanderlust) — `en`, 131 tokens, 1 env hits — keywords: `sustainable`×1
15. [https://lightwarrior.com/kullilli-people-acquire-thargomindah-station-backed-by-innovative-partnership](https://lightwarrior.com/kullilli-people-acquire-thargomindah-station-backed-by-innovative-partnership) — `en`, 588 tokens, 19 env hits — keywords: `carbon`×11, `climate`×5, `sustainable`×1, `energy`×1, `environmentally`×1

## Env-word breakdown (matched, in original language)

- `carbon` × 12
- `climate` × 7
- `sustainable` × 6
- `environmental` × 4
- `environment` × 2
- `environmentally` × 2
- `natural` × 1
- `sustainability` × 1
- `energy` × 1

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
