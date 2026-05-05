# Word Count Report: https://www.avendi.me

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,902
- **env_word_count:** 21
- **env_orientation_raw:** 0.21%

## Multi-language alternates declared by site

- `en` → [https://avendi.me/](https://avendi.me/)

## Sources cited (pages crawled)

1. [https://avendi.me/](https://avendi.me/) — `en`, 446 tokens, 0 env hits
2. [https://avendi.me/who-we-are](https://avendi.me/who-we-are) — `en`, 265 tokens, 0 env hits
3. [https://avendi.me/kathmandu/en/pashmina](https://avendi.me/kathmandu/en/pashmina) — `en`, 1,391 tokens, 1 env hits — keywords: `water`×1
4. [https://avendi.me/kathmandu/en](https://avendi.me/kathmandu/en) — `en`, 712 tokens, 3 env hits — keywords: `natural`×2, `recycled`×1
5. [https://avendi.me/kathmandu/en/mad-honey](https://avendi.me/kathmandu/en/mad-honey) — `en`, 658 tokens, 2 env hits — keywords: `natural`×2
6. [https://avendi.me/kathmandu/en/shop-like-a-local](https://avendi.me/kathmandu/en/shop-like-a-local) — `en`, 521 tokens, 0 env hits
7. [https://avendi.me/kathmandu/en/mithila-art](https://avendi.me/kathmandu/en/mithila-art) — `en`, 1,747 tokens, 4 env hits — keywords: `natural`×3, `preserve`×1
8. [https://avendi.me/cities](https://avendi.me/cities) — `en`, 438 tokens, 2 env hits — keywords: `natural`×2
9. [https://avendi.me/kathmandu/en/order-tracker](https://avendi.me/kathmandu/en/order-tracker) — `en`, 48 tokens, 0 env hits
10. [https://avendi.me/trust](https://avendi.me/trust) — `en`, 432 tokens, 0 env hits
11. [https://avendi.me/partner](https://avendi.me/partner) — `en`, 354 tokens, 0 env hits
12. [https://avendi.me/kathmandu/en/local-makers](https://avendi.me/kathmandu/en/local-makers) — `en`, 610 tokens, 5 env hits — keywords: `preserve`×1, `sustainability`×1, `recycled`×1, `sustainable`×1, `natural`×1
13. [https://avendi.me/kathmandu/en/nepali-tea](https://avendi.me/kathmandu/en/nepali-tea) — `en`, 1,032 tokens, 4 env hits — keywords: `water`×3, `climate`×1
14. [https://avendi.me/singapore/en](https://avendi.me/singapore/en) — `en`, 754 tokens, 0 env hits
15. [https://avendi.me/vendor](https://avendi.me/vendor) — `en`, 494 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 10
- `water` × 4
- `recycled` × 2
- `preserve` × 2
- `sustainability` × 1
- `sustainable` × 1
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
