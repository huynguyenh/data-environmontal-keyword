# Word Count Report: https://www.piventures.in

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,042
- **env_word_count:** 36
- **env_orientation_raw:** 0.33%

## Multi-language alternates declared by site

- `en` → [https://piventures.in/](https://piventures.in/)

## Sources cited (pages crawled)

1. [https://piventures.in/](https://piventures.in/) — `en`, 1,080 tokens, 2 env hits — keywords: `energy`×1, `sustainability`×1
2. [https://piventures.in/about](https://piventures.in/about) — `en`, 394 tokens, 0 env hits
3. [https://piventures.in/website-pages/investor-relations](https://piventures.in/website-pages/investor-relations) — `en`, 358 tokens, 0 env hits
4. [https://piventures.in/website-pages/term-sheet](https://piventures.in/website-pages/term-sheet) — `en`, 42 tokens, 0 env hits
5. [https://piventures.in/insights](https://piventures.in/insights) — `en`, 2,527 tokens, 2 env hits — keywords: `natural`×2
6. [https://piventures.in/blog-article/global-impact-a-natural-impact-of-deeptech](https://piventures.in/blog-article/global-impact-a-natural-impact-of-deeptech) — `en`, 1,054 tokens, 13 env hits — keywords: `sustainable`×4, `natural`×3, `climate`×3, `carbon`×2, `emissions`×1
7. [https://piventures.in/blog-article/pranos-forging-indias-path-to-commercial-nuclear-fusion](https://piventures.in/blog-article/pranos-forging-indias-path-to-commercial-nuclear-fusion) — `en`, 591 tokens, 7 env hits — keywords: `energy`×5, `solar`×1, `waste`×1
8. [https://piventures.in/portfolio](https://piventures.in/portfolio) — `en`, 364 tokens, 5 env hits — keywords: `energy`×5
9. [https://piventures.in/blog-article/deeptech-investment-architecture-part-3-portfolio-application-example](https://piventures.in/blog-article/deeptech-investment-architecture-part-3-portfolio-application-example) — `en`, 980 tokens, 1 env hits — keywords: `climate`×1
10. [https://piventures.in/team](https://piventures.in/team) — `en`, 620 tokens, 4 env hits — keywords: `solar`×2, `solaris`×1, `energy`×1
11. [https://piventures.in/blog-article/deeptech-investment-architecture-part-2-market-centricity-framework](https://piventures.in/blog-article/deeptech-investment-architecture-part-2-market-centricity-framework) — `en`, 903 tokens, 1 env hits — keywords: `energy`×1
12. [https://piventures.in/blog-article/next-gen-computing-platform-by-quanfluence](https://piventures.in/blog-article/next-gen-computing-platform-by-quanfluence) — `en`, 585 tokens, 0 env hits
13. [https://piventures.in/blog-article/pixis-an-ai-powered-full-stack-marketing-platform-raises-85m](https://piventures.in/blog-article/pixis-an-ai-powered-full-stack-marketing-platform-raises-85m) — `en`, 36 tokens, 0 env hits
14. [https://piventures.in/blog-article/preimage-ai-led-3d-reconstruction-platform](https://piventures.in/blog-article/preimage-ai-led-3d-reconstruction-platform) — `en`, 581 tokens, 1 env hits — keywords: `environments`×1
15. [https://piventures.in/blog-article/our-seed-investment-in-silence-laboratories-decentralized-security-solutions-platform](https://piventures.in/blog-article/our-seed-investment-in-silence-laboratories-decentralized-security-solutions-platform) — `en`, 927 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 13
- `natural` × 5
- `sustainable` × 4
- `climate` × 4
- `solar` × 3
- `carbon` × 2
- `sustainability` × 1
- `emissions` × 1
- `waste` × 1
- `solaris` × 1
- `environments` × 1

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
