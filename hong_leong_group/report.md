# Word Count Report: https://www.hongleong.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,244
- **env_word_count:** 14
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `en` → [https://hongleong.com/](https://hongleong.com/)

## Sources cited (pages crawled)

1. [https://hongleong.com/](https://hongleong.com/) — `en`, 34 tokens, 0 env hits
2. [https://hongleong.com/values](https://hongleong.com/values) — `en`, 122 tokens, 0 env hits
3. [https://hongleong.com/csr](https://hongleong.com/csr) — `en`, 172 tokens, 2 env hits — keywords: `sustainable`×1, `sustainability`×1
4. [https://hongleong.com/our-story](https://hongleong.com/our-story) — `en`, 394 tokens, 1 env hits — keywords: `sustainable`×1
5. [https://hongleong.com/investors](https://hongleong.com/investors) — `en`, 56 tokens, 0 env hits
6. [https://hongleong.com/policies](https://hongleong.com/policies) — `en`, 38 tokens, 0 env hits
7. [https://hongleong.com/businesses](https://hongleong.com/businesses) — `en`, 2,555 tokens, 5 env hits — keywords: `natural`×3, `preserve`×1, `sustainable`×1
8. [https://hongleong.com/pdpp](https://hongleong.com/pdpp) — `en`, 39 tokens, 0 env hits
9. [https://hongleong.com/our-story-new](https://hongleong.com/our-story-new) — `en`, 395 tokens, 1 env hits — keywords: `sustainable`×1
10. [https://hongleong.com/home-new](https://hongleong.com/home-new) — `en`, 35 tokens, 0 env hits
11. [https://hongleong.com/businesses-new](https://hongleong.com/businesses-new) — `en`, 2,642 tokens, 4 env hits — keywords: `natural`×2, `preserve`×1, `sustainable`×1
12. [https://hongleong.com/investors-new](https://hongleong.com/investors-new) — `en`, 57 tokens, 0 env hits
13. [https://hongleong.com/policies-old-2](https://hongleong.com/policies-old-2) — `en`, 32 tokens, 0 env hits
14. [https://hongleong.com/hlmc-whistleblowing-policy-old](https://hongleong.com/hlmc-whistleblowing-policy-old) — `en`, 642 tokens, 1 env hits — keywords: `natural`×1
15. [https://hongleong.com/hlmc-whistleblowing-policy](https://hongleong.com/hlmc-whistleblowing-policy) — `en`, 31 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 6
- `sustainable` × 5
- `preserve` × 2
- `sustainability` × 1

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
