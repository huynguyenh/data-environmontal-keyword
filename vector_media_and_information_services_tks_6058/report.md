# Word Count Report: https://www.vectorinc.co.jp

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ja
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 7,265
- **env_word_count:** 114
- **env_orientation_raw:** 1.57%

## Sources cited (pages crawled)

1. [https://vectorinc.co.jp:443/](https://vectorinc.co.jp:443/) — `ja`, 239 tokens, 0 env hits
2. [https://vectorinc.co.jp:443/sdgs/materiality/environment](https://vectorinc.co.jp:443/sdgs/materiality/environment) — `ja`, 152 tokens, 0 env hits
3. [https://vectorinc.co.jp:443/external-transmission](https://vectorinc.co.jp:443/external-transmission) — `ja`, 203 tokens, 0 env hits
4. [https://vectorinc.co.jp:443/sdgs/sustainability](https://vectorinc.co.jp:443/sdgs/sustainability) — `ja`, 114 tokens, 0 env hits
5. [https://vectorinc.co.jp:443/company/about](https://vectorinc.co.jp:443/company/about) — `ja`, 268 tokens, 0 env hits
6. [https://vectorinc.co.jp:443/sdgs/environment_attempt](https://vectorinc.co.jp:443/sdgs/environment_attempt) — `ja`, 432 tokens, 0 env hits
7. [https://vectorinc.co.jp:443/business/new_business/esg_sdgs_consulting](https://vectorinc.co.jp:443/business/new_business/esg_sdgs_consulting) — `ja`, 0 tokens, 0 env hits
8. [https://vectorinc.co.jp:443/en/sdgs/materiality/environment](https://vectorinc.co.jp:443/en/sdgs/materiality/environment) — `en`, 950 tokens, 21 env hits — keywords: `environment`×6, `environmental`×5, `waste`×4, `sustainability`×2, `climate`×2, `emissions`×2
9. [https://vectorinc.co.jp:443/en/external-transmission](https://vectorinc.co.jp:443/en/external-transmission) — `en`, 1,024 tokens, 7 env hits — keywords: `environment`×3, `sustainability`×2, `environmental`×2
10. [https://vectorinc.co.jp:443/en/sdgs/sustainability](https://vectorinc.co.jp:443/en/sdgs/sustainability) — `en`, 340 tokens, 15 env hits — keywords: `sustainability`×9, `environment`×2, `environmental`×2, `sustainable`×2
11. [https://vectorinc.co.jp:443/en/company/about](https://vectorinc.co.jp:443/en/company/about) — `en`, 615 tokens, 6 env hits — keywords: `environment`×2, `sustainability`×2, `environmental`×2
12. [https://vectorinc.co.jp:443/en/sdgs/environment_attempt](https://vectorinc.co.jp:443/en/sdgs/environment_attempt) — `en`, 1,922 tokens, 65 env hits — keywords: `emissions`×29, `environmental`×8, `energy`×6, `climate`×5, `waste`×5, `sustainability`×4, `environment`×3, `emission`×2, `carbon`×1, `natural`×1, `environmentally`×1
13. [https://vectorinc.co.jp:443/company/history](https://vectorinc.co.jp:443/company/history) — `ja`, 244 tokens, 0 env hits
14. [https://vectorinc.co.jp:443/business?category=web_solution_SI](https://vectorinc.co.jp:443/business?category=web_solution_SI) — `ja`, 381 tokens, 0 env hits
15. [https://vectorinc.co.jp:443/business?category=overseas_company](https://vectorinc.co.jp:443/business?category=overseas_company) — `ja`, 381 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `emissions` × 31
- `sustainability` × 19
- `environmental` × 19
- `environment` × 16
- `waste` × 9
- `climate` × 7
- `energy` × 6
- `sustainable` × 2
- `emission` × 2
- `carbon` × 1
- `natural` × 1
- `environmentally` × 1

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
