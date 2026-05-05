# Word Count Report: https://www.getbutler.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 17,542
- **env_word_count:** 73
- **env_orientation_raw:** 0.42%

## Multi-language alternates declared by site

- `en` → [https://getbutler.com/en/](https://getbutler.com/en/)
- `zh` → [https://getbutler.com/cn/](https://getbutler.com/cn/)

## Sources cited (pages crawled)

1. [https://getbutler.com/en](https://getbutler.com/en) — `en`, 1,023 tokens, 3 env hits — keywords: `sustainability`×2, `environment`×1
2. [https://getbutler.com/about-butler](https://getbutler.com/about-butler) — `en`, 1,900 tokens, 9 env hits — keywords: `sustainability`×3, `environment`×1, `environmental`×1, `sustainable`×1, `environmentally`×1, `carbon`×1, `emissions`×1
3. [https://getbutler.com/sustainability](https://getbutler.com/sustainability) — `en`, 490 tokens, 12 env hits — keywords: `sustainability`×3, `sustainable`×3, `environmental`×2, `carbon`×2, `environment`×1, `environmentally`×1
4. [https://getbutler.com/en/about-butler](https://getbutler.com/en/about-butler) — `en`, 1,900 tokens, 9 env hits — keywords: `sustainability`×3, `environment`×1, `environmental`×1, `sustainable`×1, `environmentally`×1, `carbon`×1, `emissions`×1
5. [https://getbutler.com/en/post/what-you-should-know-about-property-inspections-in-singapore](https://getbutler.com/en/post/what-you-should-know-about-property-inspections-in-singapore) — `en`, 1,051 tokens, 4 env hits — keywords: `sustainability`×2, `preserving`×1, `waters`×1
6. [https://getbutler.com/en/sustainability](https://getbutler.com/en/sustainability) — `en`, 490 tokens, 12 env hits — keywords: `sustainability`×3, `sustainable`×3, `environmental`×2, `carbon`×2, `environment`×1, `environmentally`×1
7. [https://getbutler.com/cn/about-butler](https://getbutler.com/cn/about-butler) — `en`, 1,216 tokens, 7 env hits — keywords: `environment`×1, `sustainability`×1, `environmental`×1, `sustainable`×1, `environmentally`×1, `carbon`×1, `emissions`×1
8. [https://getbutler.com/cn/sustainability](https://getbutler.com/cn/sustainability) — `mixed`, 193 tokens, 1 env hits — keywords: `sustainability`×1
9. [https://getbutler.com/cn/post/what-you-should-know-about-property-inspections-in-singapore](https://getbutler.com/cn/post/what-you-should-know-about-property-inspections-in-singapore) — `vi`, 262 tokens, 0 env hits
10. [https://getbutler.com/](https://getbutler.com/) — `en`, 1,023 tokens, 3 env hits — keywords: `sustainability`×2, `environment`×1
11. [https://getbutler.com/en/butler-housekeeping](https://getbutler.com/en/butler-housekeeping) — `en`, 802 tokens, 5 env hits — keywords: `environment`×3, `sustainability`×2
12. [https://getbutler.com/en/corporate-policies](https://getbutler.com/en/corporate-policies) — `en`, 5,487 tokens, 3 env hits — keywords: `sustainability`×2, `environment`×1
13. [https://getbutler.com/media-room](https://getbutler.com/media-room) — `en`, 290 tokens, 2 env hits — keywords: `sustainability`×2
14. [https://getbutler.com/cn](https://getbutler.com/cn) — `en`, 803 tokens, 1 env hits — keywords: `environment`×1
15. [https://getbutler.com/en/butler-prestige](https://getbutler.com/en/butler-prestige) — `en`, 612 tokens, 2 env hits — keywords: `sustainability`×2

## Env-word breakdown (matched, in original language)

- `sustainability` × 28
- `environment` × 12
- `sustainable` × 9
- `environmental` × 7
- `carbon` × 7
- `environmentally` × 5
- `emissions` × 3
- `preserving` × 1
- `waters` × 1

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
