# Word Count Report: https://www.nakheel.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,793
- **env_word_count:** 39
- **env_orientation_raw:** 0.81%

## Multi-language alternates declared by site

- `en` → [https://nakheel.com/](https://nakheel.com/)

## Sources cited (pages crawled)

1. [https://nakheel.com/](https://nakheel.com/) — `en`, 491 tokens, 6 env hits — keywords: `waterfront`×5, `environment`×1
2. [https://nakheel.com/en/world-of-nakheel/csrsustainability](https://nakheel.com/en/world-of-nakheel/csrsustainability) — `en`, 168 tokens, 1 env hits — keywords: `environmental`×1
3. [https://nakheel.com/en/e-services/quick-pay](https://nakheel.com/en/e-services/quick-pay) — `en`, 22 tokens, 0 env hits
4. [https://nakheel.com/world-of-nakheel/csrsustainability](https://nakheel.com/world-of-nakheel/csrsustainability) — `en`, 168 tokens, 1 env hits — keywords: `environmental`×1
5. [https://nakheel.com/en/world-of-nakheel/who-we-are](https://nakheel.com/en/world-of-nakheel/who-we-are) — `en`, 344 tokens, 2 env hits — keywords: `waterfront`×2
6. [https://nakheel.com/en/e-services/online-services](https://nakheel.com/en/e-services/online-services) — `mixed`, 2 tokens, 0 env hits
7. [https://nakheel.com/en/e-services/meydan-online-services](https://nakheel.com/en/e-services/meydan-online-services) — `en`, 10 tokens, 0 env hits
8. [https://nakheel.com/en/developments/nakheel-projects/internationalcity](https://nakheel.com/en/developments/nakheel-projects/internationalcity) — `en`, 444 tokens, 2 env hits — keywords: `environment`×1, `recycling`×1
9. [https://nakheel.com/en/developments/nakheel-projects/club-vista-mare](https://nakheel.com/en/developments/nakheel-projects/club-vista-mare) — `en`, 363 tokens, 3 env hits — keywords: `waterfront`×2, `waterside`×1
10. [https://nakheel.com/en/developments/nakheel-projects/jumeirahvillagecircle](https://nakheel.com/en/developments/nakheel-projects/jumeirahvillagecircle) — `en`, 400 tokens, 1 env hits — keywords: `environment`×1
11. [https://nakheel.com/en/construction-progress/bay-villas-dubai-islands](https://nakheel.com/en/construction-progress/bay-villas-dubai-islands) — `en`, 391 tokens, 2 env hits — keywords: `natural`×1, `waterfront`×1
12. [https://nakheel.com/en/developments/nakheel-projects/jumeirah-heights](https://nakheel.com/en/developments/nakheel-projects/jumeirah-heights) — `en`, 350 tokens, 1 env hits — keywords: `recycling`×1
13. [https://nakheel.com/en/developments/nakheel-collections/dubaiislands](https://nakheel.com/en/developments/nakheel-collections/dubaiislands) — `en`, 660 tokens, 14 env hits — keywords: `waterfront`×10, `waters`×2, `environment`×1, `water`×1
14. [https://nakheel.com/en/under-construction/jebel-ali-village](https://nakheel.com/en/under-construction/jebel-ali-village) — `en`, 494 tokens, 3 env hits — keywords: `landscaping`×3
15. [https://nakheel.com/en/developments/nakheel-collections/theworld](https://nakheel.com/en/developments/nakheel-collections/theworld) — `en`, 486 tokens, 3 env hits — keywords: `waterfront`×2, `waters`×1

## Env-word breakdown (matched, in original language)

- `waterfront` × 22
- `environment` × 4
- `waters` × 3
- `landscaping` × 3
- `environmental` × 2
- `recycling` × 2
- `waterside` × 1
- `natural` × 1
- `water` × 1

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
