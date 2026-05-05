# Word Count Report: https://www.haikini.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,342
- **env_word_count:** 35
- **env_orientation_raw:** 0.34%

## Multi-language alternates declared by site

- `en` → [https://haikini.co/](https://haikini.co/)

## Sources cited (pages crawled)

1. [https://haikini.co/](https://haikini.co/) — `en`, 429 tokens, 0 env hits
2. [https://haikini.co/pages/about-us](https://haikini.co/pages/about-us) — `en`, 520 tokens, 3 env hits — keywords: `environmental`×1, `wastage`×1, `waste`×1
3. [https://haikini.co/collections/all-products](https://haikini.co/collections/all-products) — `en`, 1,136 tokens, 0 env hits
4. [https://haikini.co/products/chocolate-reverie-surf-suit-reversible-front-back](https://haikini.co/products/chocolate-reverie-surf-suit-reversible-front-back) — `en`, 883 tokens, 4 env hits — keywords: `recycled`×2, `water`×2
5. [https://haikini.co/products/pink-hibiscus-britney-bikini-bottom](https://haikini.co/products/pink-hibiscus-britney-bikini-bottom) — `en`, 802 tokens, 2 env hits — keywords: `water`×2
6. [https://haikini.co/products/elysian-chocolate](https://haikini.co/products/elysian-chocolate) — `en`, 742 tokens, 3 env hits — keywords: `water`×2, `recycled`×1
7. [https://haikini.co/products/elysian-blossom](https://haikini.co/products/elysian-blossom) — `en`, 730 tokens, 3 env hits — keywords: `water`×2, `recycled`×1
8. [https://haikini.co/products/elysian-tropicana](https://haikini.co/products/elysian-tropicana) — `en`, 841 tokens, 3 env hits — keywords: `water`×2, `recycled`×1
9. [https://haikini.co/products/chocolate-london-surf-bikini-bottom](https://haikini.co/products/chocolate-london-surf-bikini-bottom) — `en`, 816 tokens, 5 env hits — keywords: `water`×4, `recycled`×1
10. [https://haikini.co/products/haikini-gift-card](https://haikini.co/products/haikini-gift-card) — `en`, 429 tokens, 0 env hits
11. [https://haikini.co/products/chocolate-london-surf-bikini-top](https://haikini.co/products/chocolate-london-surf-bikini-top) — `en`, 857 tokens, 5 env hits — keywords: `water`×4, `recycled`×1
12. [https://haikini.co/products/pink-hibiscus-britney-triangle-bikini-top](https://haikini.co/products/pink-hibiscus-britney-triangle-bikini-top) — `en`, 819 tokens, 2 env hits — keywords: `water`×2
13. [https://haikini.co/pages/our-community](https://haikini.co/pages/our-community) — `en`, 307 tokens, 0 env hits
14. [https://haikini.co/pages/the-haikini-story](https://haikini.co/pages/the-haikini-story) — `en`, 681 tokens, 3 env hits — keywords: `environment`×1, `energy`×1, `water`×1
15. [https://haikini.co/pages/fit-size-guide-2023](https://haikini.co/pages/fit-size-guide-2023) — `en`, 350 tokens, 2 env hits — keywords: `water`×2

## Env-word breakdown (matched, in original language)

- `water` × 23
- `recycled` × 7
- `environmental` × 1
- `wastage` × 1
- `waste` × 1
- `environment` × 1
- `energy` × 1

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
