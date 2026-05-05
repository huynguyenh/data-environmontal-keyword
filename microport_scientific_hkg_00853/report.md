# Word Count Report: https://www.microport.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,955
- **env_word_count:** 32
- **env_orientation_raw:** 0.46%

## Multi-language alternates declared by site

- `en` → [https://microport.com/](https://microport.com/)

## Sources cited (pages crawled)

1. [https://microport.com/](https://microport.com/) — `en`, 552 tokens, 0 env hits
2. [https://microport.com/about-us/code-of-conduct-1](https://microport.com/about-us/code-of-conduct-1) — `en`, 167 tokens, 0 env hits
3. [https://microport.com/about-us](https://microport.com/about-us) — `en`, 385 tokens, 0 env hits
4. [https://microport.com/about-us/leadership-team](https://microport.com/about-us/leadership-team) — `en`, 156 tokens, 0 env hits
5. [https://microport.com/about-us/purpose-and-values](https://microport.com/about-us/purpose-and-values) — `en`, 301 tokens, 1 env hits — keywords: `energy`×1
6. [https://microport.com/about-us/history](https://microport.com/about-us/history) — `en`, 2,425 tokens, 0 env hits
7. [https://microport.com/about-us/corporate-social-responsibility](https://microport.com/about-us/corporate-social-responsibility) — `en`, 151 tokens, 2 env hits — keywords: `sustainable`×1, `environment`×1
8. [https://microport.com/healthcare-professional/cardiac-rhythm-management-home-page/ethics/ethics-hotline](https://microport.com/healthcare-professional/cardiac-rhythm-management-home-page/ethics/ethics-hotline) — `en`, 173 tokens, 0 env hits
9. [https://microport.com/documents/2022-microport-esg-report](https://microport.com/documents/2022-microport-esg-report) — `en`, 156 tokens, 0 env hits
10. [https://microport.com/healthcare-professional/cardiac-rhythm-management-home-page/ethics](https://microport.com/healthcare-professional/cardiac-rhythm-management-home-page/ethics) — `en`, 21 tokens, 0 env hits
11. [https://microport.com/about-us/leadership-team/orthopedic-leadership-team](https://microport.com/about-us/leadership-team/orthopedic-leadership-team) — `en`, 125 tokens, 0 env hits
12. [https://microport.com/about-us/corporate-social-responsibility/corporate-compliance](https://microport.com/about-us/corporate-social-responsibility/corporate-compliance) — `en`, 519 tokens, 0 env hits
13. [https://microport.com/about-us/corporate-social-responsibility/employer](https://microport.com/about-us/corporate-social-responsibility/employer) — `en`, 471 tokens, 9 env hits — keywords: `environment`×8, `sustainable`×1
14. [https://microport.com/about-us/corporate-social-responsibility/corporate-citizenship](https://microport.com/about-us/corporate-social-responsibility/corporate-citizenship) — `en`, 464 tokens, 20 env hits — keywords: `environmental`×6, `environment`×4, `energy`×3, `carbon`×3, `conservation`×2, `waste`×1, `emissions`×1
15. [https://microport.com/healthcare-professional/cardiac-rhythm-management-home-page/ethics/ethics-hotline/sistema-interno-de-informacion](https://microport.com/healthcare-professional/cardiac-rhythm-management-home-page/ethics/ethics-hotline/sistema-interno-de-informacion) — `es`, 889 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 13
- `environmental` × 6
- `energy` × 4
- `carbon` × 3
- `sustainable` × 2
- `conservation` × 2
- `waste` × 1
- `emissions` × 1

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
