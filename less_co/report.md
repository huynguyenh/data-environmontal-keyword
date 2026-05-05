# Word Count Report: https://www.crust-group.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ja
- **languages_available:** ja (primary: `ja`)
- **translated:** 0
- **total_word_count:** 688
- **env_word_count:** 12
- **env_orientation_raw:** 1.74%

## Multi-language alternates declared by site

- `ja` → [https://crust-group.com/](https://crust-group.com/)

## Sources cited (pages crawled)

1. [https://crust-group.com/](https://crust-group.com/) — `ja`, 72 tokens, 0 env hits
2. [https://crust-group.com/about-crust](https://crust-group.com/about-crust) — `ja`, 64 tokens, 0 env hits
3. [https://crust-group.com/about-us](https://crust-group.com/about-us) — `ja`, 73 tokens, 0 env hits
4. [https://crust-group.com/post/【イベント登壇のお知らせ】7-10-木-sustainable-food-showcase-vol-7に参加します！](https://crust-group.com/post/【イベント登壇のお知らせ】7-10-木-sustainable-food-showcase-vol-7に参加します！) — `ja`, 67 tokens, 4 env hits — keywords: `sustainable`×4
5. [https://crust-group.com/post/sustainable-food-labさんでcrustビールが楽しめる！](https://crust-group.com/post/sustainable-food-labさんでcrustビールが楽しめる！) — `ja`, 36 tokens, 3 env hits — keywords: `sustainable`×3
6. [https://crust-group.com/media](https://crust-group.com/media) — `en`, 2 tokens, 0 env hits
7. [https://crust-group.com/crop](https://crust-group.com/crop) — `ja`, 35 tokens, 0 env hits
8. [https://crust-group.com/blog](https://crust-group.com/blog) — `ja`, 136 tokens, 3 env hits — keywords: `sustainable`×3
9. [https://crust-group.com/shopping-guide](https://crust-group.com/shopping-guide) — `en`, 2 tokens, 0 env hits
10. [https://crust-group.com/shop](https://crust-group.com/shop) — `ja`, 30 tokens, 0 env hits
11. [https://crust-group.com/news](https://crust-group.com/news) — `ja`, 23 tokens, 0 env hits
12. [https://crust-group.com/partnership](https://crust-group.com/partnership) — `ja`, 31 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://crust-group.com/product-page/crust-bba](https://crust-group.com/product-page/crust-bba) — `ja`, 52 tokens, 0 env hits
14. [https://crust-group.com/post/アップサイクルビールで日本市場に挑戦！nna様取材記事掲載のお知らせ](https://crust-group.com/post/アップサイクルビールで日本市場に挑戦！nna様取材記事掲載のお知らせ) — `ja`, 30 tokens, 0 env hits
15. [https://crust-group.com/post/クラフトビアマーケット虎ノ門さんでcrustビールが楽しめる！](https://crust-group.com/post/クラフトビアマーケット虎ノ門さんでcrustビールが楽しめる！) — `ja`, 35 tokens, 1 env hits — keywords: `sustainable`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 12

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
