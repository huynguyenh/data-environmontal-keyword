# Word Count Report: https://www.thaiwah.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,238
- **env_word_count:** 11
- **env_orientation_raw:** 0.21%

## Multi-language alternates declared by site

- `en` → [https://thaiwah.com/en/intro-page](https://thaiwah.com/en/intro-page)

## Sources cited (pages crawled)

1. [https://thaiwah.com/en/intro-page](https://thaiwah.com/en/intro-page) — `en`, 324 tokens, 0 env hits
2. [https://thaiwah.com/en/about-thai-wah/our-business](https://thaiwah.com/en/about-thai-wah/our-business) — `en`, 722 tokens, 0 env hits
3. [https://thaiwah.com/th/about-thai-wah/our-business](https://thaiwah.com/th/about-thai-wah/our-business) — `th`, 32 tokens, 0 env hits
4. [https://thaiwah.com/en/about-thai-wah/vision-mission](https://thaiwah.com/en/about-thai-wah/vision-mission) — `en`, 341 tokens, 0 env hits
5. [https://thaiwah.com/th/about-thai-wah/vision-mission](https://thaiwah.com/th/about-thai-wah/vision-mission) — `th`, 12 tokens, 0 env hits
6. [https://thaiwah.com/en/about-thai-wah/thai-wah-story](https://thaiwah.com/en/about-thai-wah/thai-wah-story) — `en`, 966 tokens, 1 env hits — keywords: `biogas`×1
7. [https://thaiwah.com/th/about-thai-wah/thai-wah-story](https://thaiwah.com/th/about-thai-wah/thai-wah-story) — `en`, 581 tokens, 1 env hits — keywords: `biogas`×1
8. [https://thaiwah.com/en/about-thai-wah/organization-structure](https://thaiwah.com/en/about-thai-wah/organization-structure) — `en`, 329 tokens, 0 env hits
9. [https://thaiwah.com/th/about-thai-wah/organization-structure](https://thaiwah.com/th/about-thai-wah/organization-structure) — `th`, 12 tokens, 0 env hits
10. [https://thaiwah.com/en/about-thai-wah/awards-certificates](https://thaiwah.com/en/about-thai-wah/awards-certificates) — `en`, 334 tokens, 0 env hits
11. [https://thaiwah.com/th/about-thai-wah/awards-certificates](https://thaiwah.com/th/about-thai-wah/awards-certificates) — `th`, 18 tokens, 0 env hits
12. [https://thaiwah.com/en/about-thai-wah/message-from-ceo](https://thaiwah.com/en/about-thai-wah/message-from-ceo) — `en`, 1,157 tokens, 9 env hits — keywords: `sustainability`×3, `sustainable`×2, `energy`×2, `solar`×1, `climate`×1
13. [https://thaiwah.com/th/about-thai-wah/message-from-ceo](https://thaiwah.com/th/about-thai-wah/message-from-ceo) — `th`, 54 tokens, 0 env hits
14. [https://thaiwah.com/en/about-thai-wah/shareholding-structure](https://thaiwah.com/en/about-thai-wah/shareholding-structure) — `en`, 339 tokens, 0 env hits
15. [https://thaiwah.com/th/about-thai-wah/shareholding-structure](https://thaiwah.com/th/about-thai-wah/shareholding-structure) — `th`, 17 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 3
- `biogas` × 2
- `sustainable` × 2
- `energy` × 2
- `solar` × 1
- `climate` × 1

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
