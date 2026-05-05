# Word Count Report: https://www.civils.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 15,109
- **env_word_count:** 34
- **env_orientation_raw:** 0.23%

## Multi-language alternates declared by site

- `en` → [https://civils.ai/](https://civils.ai/)

## Sources cited (pages crawled)

1. [https://civils.ai/](https://civils.ai/) — `en`, 1,266 tokens, 4 env hits — keywords: `landscaping`×2, `carbon`×1, `environment`×1
2. [https://civils.ai/about](https://civils.ai/about) — `en`, 701 tokens, 0 env hits
3. [https://civils.ai/environmental-impact-assessment-ai-automation](https://civils.ai/environmental-impact-assessment-ai-automation) — `en`, 1,222 tokens, 11 env hits — keywords: `environmental`×9, `air`×1, `water`×1
4. [https://civils.ai/blog](https://civils.ai/blog) — `en`, 601 tokens, 2 env hits — keywords: `water`×2
5. [https://civils.ai/ai-for-searching-construction-specifications](https://civils.ai/ai-for-searching-construction-specifications) — `en`, 710 tokens, 0 env hits
6. [https://civils.ai/ai-for-quantity-takeoffs-estimation](https://civils.ai/ai-for-quantity-takeoffs-estimation) — `en`, 963 tokens, 3 env hits — keywords: `landscaping`×3
7. [https://civils.ai/pricing](https://civils.ai/pricing) — `en`, 763 tokens, 0 env hits
8. [https://civils.ai/ai-takeoffs-for-earthworks-landscaping-and-subsurface-data](https://civils.ai/ai-takeoffs-for-earthworks-landscaping-and-subsurface-data) — `en`, 887 tokens, 2 env hits — keywords: `landscaping`×2
9. [https://civils.ai/user-license-agreement](https://civils.ai/user-license-agreement) — `en`, 1,740 tokens, 0 env hits
10. [https://civils.ai/free-civil-engineering-design-software](https://civils.ai/free-civil-engineering-design-software) — `en`, 287 tokens, 3 env hits — keywords: `carbon`×2, `emissions`×1
11. [https://civils.ai/ai-for-construction-consultants](https://civils.ai/ai-for-construction-consultants) — `en`, 1,116 tokens, 4 env hits — keywords: `natural`×4
12. [https://civils.ai/ai-for-construction-contractors](https://civils.ai/ai-for-construction-contractors) — `en`, 781 tokens, 0 env hits
13. [https://civils.ai/ai-for-construction-project-management](https://civils.ai/ai-for-construction-project-management) — `en`, 1,353 tokens, 4 env hits — keywords: `natural`×3, `environmental`×1
14. [https://civils.ai/construction-engineering-ai-automation](https://civils.ai/construction-engineering-ai-automation) — `en`, 780 tokens, 1 env hits — keywords: `natural`×1
15. [https://civils.ai/ai-in-construction-training-course](https://civils.ai/ai-in-construction-training-course) — `en`, 1,939 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 10
- `natural` × 8
- `landscaping` × 7
- `carbon` × 3
- `water` × 3
- `environment` × 1
- `air` × 1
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
