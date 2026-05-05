# Word Count Report: https://www.ryder.id

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,363
- **env_word_count:** 15
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://ryder.id/](https://ryder.id/)

## Sources cited (pages crawled)

1. [https://ryder.id/](https://ryder.id/) — `en`, 1,355 tokens, 5 env hits — keywords: `natural`×2, `waterproof`×2, `water`×1
2. [https://ryder.id/pages/about-us](https://ryder.id/pages/about-us) — `en`, 982 tokens, 1 env hits — keywords: `natural`×1
3. [https://ryder.id/blogs/post/ryder-will-integrate-solana-joining-the-mission-for-mainstream-web3-adoption](https://ryder.id/blogs/post/ryder-will-integrate-solana-joining-the-mission-for-mainstream-web3-adoption) — `en`, 501 tokens, 0 env hits
4. [https://ryder.id/blogs/post/what-ftx-taught-us-about-self-custody](https://ryder.id/blogs/post/what-ftx-taught-us-about-self-custody) — `en`, 1,471 tokens, 0 env hits
5. [https://ryder.id/products/ryder-one](https://ryder.id/products/ryder-one) — `en`, 1,597 tokens, 2 env hits — keywords: `natural`×2
6. [https://ryder.id/collections/products](https://ryder.id/collections/products) — `en`, 99 tokens, 0 env hits
7. [https://ryder.id/pages/tapsafe](https://ryder.id/pages/tapsafe) — `en`, 1,697 tokens, 7 env hits — keywords: `water`×5, `waterproof`×1, `waterproofing`×1
8. [https://ryder.id/customer_authentication/redirect?locale=en&region_country=VN](https://ryder.id/customer_authentication/redirect?locale=en&region_country=VN) — `?`, 0 tokens, 0 env hits
9. [https://ryder.id/pages/reviews](https://ryder.id/pages/reviews) — `en`, 1,089 tokens, 0 env hits
10. [https://ryder.id/pages/coins](https://ryder.id/pages/coins) — `en`, 86 tokens, 0 env hits
11. [https://ryder.id/pages/why-ryder](https://ryder.id/pages/why-ryder) — `en`, 687 tokens, 0 env hits
12. [https://ryder.id/blogs/post](https://ryder.id/blogs/post) — `en`, 366 tokens, 0 env hits
13. [https://ryder.id/sitemap_products_1.xml?from=10265446482223&amp;to=13093922308399](https://ryder.id/sitemap_products_1.xml?from=10265446482223&amp;to=13093922308399) — `?`, 0 tokens, 0 env hits
14. [https://ryder.id/blogs/post/ryders-exciting-q1-2023-progress-report-a-look-back-on-a-productive-quarter](https://ryder.id/blogs/post/ryders-exciting-q1-2023-progress-report-a-look-back-on-a-productive-quarter) — `en`, 716 tokens, 0 env hits
15. [https://ryder.id/blogs/post/ryder-and-alchemy-pay-bridging-170-countries-with-comprehensive-crypto-on-ramp-and-off-ramp-solutions](https://ryder.id/blogs/post/ryder-and-alchemy-pay-bridging-170-countries-with-comprehensive-crypto-on-ramp-and-off-ramp-solutions) — `en`, 717 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 6
- `natural` × 5
- `waterproof` × 3
- `waterproofing` × 1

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
