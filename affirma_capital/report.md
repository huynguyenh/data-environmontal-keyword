# Word Count Report: https://www.affirmacapital.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 10
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,907
- **env_word_count:** 18
- **env_orientation_raw:** 0.62%

## Multi-language alternates declared by site

- `en` → [https://affirmacapital.com/](https://affirmacapital.com/)

## Sources cited (pages crawled)

1. [https://affirmacapital.com/](https://affirmacapital.com/) — `en`, 366 tokens, 0 env hits
2. [https://affirmacapital.com/impact.html](https://affirmacapital.com/impact.html) — `en`, 610 tokens, 15 env hits — keywords: `sustainable`×6, `climate`×3, `environmental`×2, `sustainability`×2, `energy`×1, `waste`×1
3. [https://affirmacapital.com/kr/about.html](https://affirmacapital.com/kr/about.html) — `mixed`, 128 tokens, 0 env hits
4. [https://affirmacapital.com/kr/impact.html](https://affirmacapital.com/kr/impact.html) — `ko`, 77 tokens, 2 env hits — keywords: `sustainability`×2
5. [https://affirmacapital.com/kr/responsible_investment_esg.html](https://affirmacapital.com/kr/responsible_investment_esg.html) — `it`, 2 tokens, 0 env hits
6. [https://affirmacapital.com/india_investor_information.html](https://affirmacapital.com/india_investor_information.html) — `en`, 258 tokens, 0 env hits
7. [https://affirmacapital.com/kr/partnershipapproach.html](https://affirmacapital.com/kr/partnershipapproach.html) — `it`, 2 tokens, 0 env hits
8. [https://affirmacapital.com/affirma-celebrates-5-years.html](https://affirmacapital.com/affirma-celebrates-5-years.html) — `en`, 172 tokens, 1 env hits — keywords: `environment`×1
9. [https://affirmacapital.com/fraudulent_marketing.html](https://affirmacapital.com/fraudulent_marketing.html) — `en`, 611 tokens, 0 env hits
10. [https://affirmacapital.com/fraudulent-activities.html](https://affirmacapital.com/fraudulent-activities.html) — `en`, 681 tokens, 0 env hits
11. [https://affirmacapital.com/ourimpact.html](https://affirmacapital.com/ourimpact.html) — `?`, 0 tokens, 0 env hits
12. [https://affirmacapital.com/about.html](https://affirmacapital.com/about.html) — `?`, 0 tokens, 0 env hits
13. [https://affirmacapital.com/responsible_investment_esg.html](https://affirmacapital.com/responsible_investment_esg.html) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 6
- `sustainability` × 4
- `climate` × 3
- `environmental` × 2
- `energy` × 1
- `waste` × 1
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
