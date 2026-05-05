# Word Count Report: https://www.kickstart.ph

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,060
- **env_word_count:** 14
- **env_orientation_raw:** 0.68%

## Multi-language alternates declared by site

- `en` → [https://kickstart.ph/](https://kickstart.ph/)

## Sources cited (pages crawled)

1. [https://kickstart.ph/](https://kickstart.ph/) — `en`, 106 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://kickstart.ph/investment-focus](https://kickstart.ph/investment-focus) — `en`, 41 tokens, 0 env hits
3. [https://kickstart.ph/team](https://kickstart.ph/team) — `en`, 262 tokens, 1 env hits — keywords: `sustainability`×1
4. [https://kickstart.ph/companies](https://kickstart.ph/companies) — `en`, 18 tokens, 0 env hits
5. [https://kickstart.ph/insights](https://kickstart.ph/insights) — `en`, 69 tokens, 1 env hits — keywords: `climate`×1
6. [https://kickstart.ph/value-creation](https://kickstart.ph/value-creation) — `en`, 234 tokens, 0 env hits
7. [https://kickstart.ph/staging/home](https://kickstart.ph/staging/home) — `en`, 214 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://kickstart.ph/home](https://kickstart.ph/home) — `en`, 106 tokens, 1 env hits — keywords: `sustainable`×1
9. [https://kickstart.ph/investment-focus/active-fund](https://kickstart.ph/investment-focus/active-fund) — `en`, 330 tokens, 6 env hits — keywords: `energy`×3, `water`×1, `waste`×1, `environmental`×1
10. [https://kickstart.ph/investment-focus/fund-one](https://kickstart.ph/investment-focus/fund-one) — `en`, 114 tokens, 0 env hits
11. [https://kickstart.ph/investment-focus/fund-two](https://kickstart.ph/investment-focus/fund-two) — `en`, 126 tokens, 0 env hits
12. [https://kickstart.ph/home-1](https://kickstart.ph/home-1) — `en`, 150 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://kickstart.ph/insights/bridging-the-credit-and-protection-gaps](https://kickstart.ph/insights/bridging-the-credit-and-protection-gaps) — `en`, 99 tokens, 2 env hits — keywords: `environmental`×1, `climate`×1
14. [https://kickstart.ph/insights/southeast-asia-startup-funding-report](https://kickstart.ph/insights/southeast-asia-startup-funding-report) — `en`, 85 tokens, 0 env hits
15. [https://kickstart.ph/insights/gen-z-and-the-future-of-teams](https://kickstart.ph/insights/gen-z-and-the-future-of-teams) — `en`, 106 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 4
- `energy` × 3
- `climate` × 2
- `environmental` × 2
- `sustainability` × 1
- `water` × 1
- `waste` × 1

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
