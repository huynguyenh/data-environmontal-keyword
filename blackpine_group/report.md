# Word Count Report: https://www.bppe.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,440
- **env_word_count:** 43
- **env_orientation_raw:** 0.46%

## Multi-language alternates declared by site

- `en` → [https://bppe.com/](https://bppe.com/)

## Sources cited (pages crawled)

1. [https://bppe.com/](https://bppe.com/) — `en`, 246 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://bppe.com/about](https://bppe.com/about) — `en`, 291 tokens, 1 env hits — keywords: `carbon`×1
3. [https://bppe.com/community?web3](https://bppe.com/community?web3) — `en`, 491 tokens, 4 env hits — keywords: `sustainable`×2, `carbon`×1, `energy`×1
4. [https://bppe.com/perspectives/newsroom](https://bppe.com/perspectives/newsroom) — `en`, 1,480 tokens, 2 env hits — keywords: `environment`×1, `preserve`×1
5. [https://bppe.com/community](https://bppe.com/community) — `en`, 491 tokens, 4 env hits — keywords: `sustainable`×2, `carbon`×1, `energy`×1
6. [https://bppe.com/community?ai](https://bppe.com/community?ai) — `en`, 491 tokens, 4 env hits — keywords: `sustainable`×2, `carbon`×1, `energy`×1
7. [https://bppe.com/community?altprotein](https://bppe.com/community?altprotein) — `en`, 491 tokens, 4 env hits — keywords: `sustainable`×2, `carbon`×1, `energy`×1
8. [https://bppe.com/perspectives](https://bppe.com/perspectives) — `en`, 316 tokens, 0 env hits
9. [https://bppe.com/perspectives?visionaries](https://bppe.com/perspectives?visionaries) — `en`, 316 tokens, 0 env hits
10. [https://bppe.com/perspectives/sensetime-launches-senserobot-smart-lamp-modernize-family-life-with-advanced-ai-technology](https://bppe.com/perspectives/sensetime-launches-senserobot-smart-lamp-modernize-family-life-with-advanced-ai-technology) — `en`, 1,101 tokens, 10 env hits — keywords: `environment`×3, `natural`×2, `environmental`×2, `solar`×2, `energy`×1
11. [https://bppe.com/perspectives/metahuman-monoc-conjures-ai-creativity-surrealist-vision-for-landmark-debut-at-the-hong-kong-digital-art-fair](https://bppe.com/perspectives/metahuman-monoc-conjures-ai-creativity-surrealist-vision-for-landmark-debut-at-the-hong-kong-digital-art-fair) — `en`, 1,112 tokens, 0 env hits
12. [https://bppe.com/iwa-sake](https://bppe.com/iwa-sake) — `en`, 651 tokens, 2 env hits — keywords: `water`×1, `sustainable`×1
13. [https://bppe.com/alternative-protein](https://bppe.com/alternative-protein) — `en`, 647 tokens, 5 env hits — keywords: `sustainability`×1, `preservation`×1, `natural`×1, `climate`×1, `sustainable`×1
14. [https://bppe.com/esports](https://bppe.com/esports) — `en`, 658 tokens, 3 env hits — keywords: `energy`×1, `watershed`×1, `sustainable`×1
15. [https://bppe.com/esports-2](https://bppe.com/esports-2) — `en`, 658 tokens, 3 env hits — keywords: `energy`×1, `watershed`×1, `sustainable`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 13
- `energy` × 7
- `carbon` × 5
- `environment` × 4
- `natural` × 3
- `environmental` × 2
- `solar` × 2
- `watershed` × 2
- `preserve` × 1
- `water` × 1
- `sustainability` × 1
- `preservation` × 1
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
