# Word Count Report: https://www.bumainternational.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,746
- **env_word_count:** 73
- **env_orientation_raw:** 0.53%

## Multi-language alternates declared by site

- `en` → [https://bumainternational.com/](https://bumainternational.com/)

## Sources cited (pages crawled)

1. [https://bumainternational.com/](https://bumainternational.com/) — `id`, 500 tokens, 0 env hits
2. [https://bumainternational.com/aboutus](https://bumainternational.com/aboutus) — `id`, 2,748 tokens, 7 env hits — keywords: `energy`×4, `carbon`×2, `water`×1
3. [https://bumainternational.com/esg](https://bumainternational.com/esg) — `id`, 773 tokens, 0 env hits
4. [https://bumainternational.com/lang.php?lang=id&url=/aboutus](https://bumainternational.com/lang.php?lang=id&url=/aboutus) — `id`, 2,748 tokens, 7 env hits — keywords: `energy`×4, `carbon`×2, `water`×1
5. [https://bumainternational.com/lang.php?lang=en&url=/aboutus](https://bumainternational.com/lang.php?lang=en&url=/aboutus) — `en`, 2,857 tokens, 29 env hits — keywords: `energy`×10, `sustainable`×7, `environmental`×2, `carbon`×2, `environments`×2, `environment`×2, `environmentally`×1, `sustainability`×1, `natural`×1, `water`×1
6. [https://bumainternational.com/lang.php?lang=id&url=/esg](https://bumainternational.com/lang.php?lang=id&url=/esg) — `id`, 773 tokens, 0 env hits
7. [https://bumainternational.com/lang.php?lang=en&url=/esg](https://bumainternational.com/lang.php?lang=en&url=/esg) — `en`, 780 tokens, 19 env hits — keywords: `sustainable`×6, `carbon`×3, `environment`×2, `sustainability`×2, `environmental`×1, `climate`×1, `emission`×1, `energy`×1, `waste`×1, `preserving`×1
8. [https://bumainternational.com/esg-decarbonization](https://bumainternational.com/esg-decarbonization) — `id`, 385 tokens, 0 env hits
9. [https://bumainternational.com/esg-advanced-mining-technology](https://bumainternational.com/esg-advanced-mining-technology) — `id`, 325 tokens, 0 env hits
10. [https://bumainternational.com/esg-education](https://bumainternational.com/esg-education) — `en`, 501 tokens, 0 env hits
11. [https://bumainternational.com/esg-livelihood](https://bumainternational.com/esg-livelihood) — `en`, 406 tokens, 11 env hits — keywords: `sustainable`×5, `environment`×1, `environmentally`×1, `sustainability`×1, `fertilizers`×1, `environmental`×1, `preservation`×1
12. [https://bumainternational.com/esg-gcg](https://bumainternational.com/esg-gcg) — `id`, 324 tokens, 0 env hits
13. [https://bumainternational.com/esg-bod-boc-work-guidelines](https://bumainternational.com/esg-bod-boc-work-guidelines) — `id`, 111 tokens, 0 env hits
14. [https://bumainternational.com/esg-code-of-conduct](https://bumainternational.com/esg-code-of-conduct) — `id`, 304 tokens, 0 env hits
15. [https://bumainternational.com/esg-risk-management-system](https://bumainternational.com/esg-risk-management-system) — `id`, 211 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 19
- `sustainable` × 18
- `carbon` × 9
- `environment` × 5
- `environmental` × 4
- `sustainability` × 4
- `water` × 3
- `environments` × 2
- `environmentally` × 2
- `natural` × 1
- `climate` × 1
- `emission` × 1
- `waste` × 1
- `preserving` × 1
- `fertilizers` × 1
- `preservation` × 1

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
