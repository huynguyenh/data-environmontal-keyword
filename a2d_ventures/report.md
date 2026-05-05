# Word Count Report: https://www.a2dventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, id, th (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,342
- **env_word_count:** 17
- **env_orientation_raw:** 0.16%

## Multi-language alternates declared by site

- `en` → [https://www.a2dventures.com/](https://www.a2dventures.com/)
- `id` → [https://www.a2dventures.com/id](https://www.a2dventures.com/id)
- `th` → [https://www.a2dventures.com/th](https://www.a2dventures.com/th)

## Sources cited (pages crawled)

1. [https://a2dventures.com/](https://a2dventures.com/) — `en`, 751 tokens, 1 env hits — keywords: `energy`×1
2. [https://a2dventures.com/about](https://a2dventures.com/about) — `en`, 718 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://a2dventures.com/submit-a-pitch](https://a2dventures.com/submit-a-pitch) — `en`, 449 tokens, 0 env hits
4. [https://a2dventures.com/welcome](https://a2dventures.com/welcome) — `en`, 727 tokens, 1 env hits — keywords: `energy`×1
5. [https://a2dventures.com/blog](https://a2dventures.com/blog) — `en`, 162 tokens, 0 env hits
6. [https://a2dventures.com/risk-factors](https://a2dventures.com/risk-factors) — `en`, 2,824 tokens, 0 env hits
7. [https://a2dventures.com/general-disclaimer](https://a2dventures.com/general-disclaimer) — `en`, 783 tokens, 0 env hits
8. [https://a2dventures.com/portfolio](https://a2dventures.com/portfolio) — `en`, 522 tokens, 7 env hits — keywords: `sustainability`×1, `waterfront`×1, `environmental`×1, `toxic`×1, `waste`×1, `eco-friendly`×1, `sustainable`×1
9. [https://a2dventures.com/dashboard](https://a2dventures.com/dashboard) — `de`, 3 tokens, 0 env hits
10. [https://a2dventures.com/press-and-media](https://a2dventures.com/press-and-media) — `en`, 365 tokens, 5 env hits — keywords: `sustainable`×2, `waterfront`×2, `sustainability`×1
11. [https://a2dventures.com/internet-security](https://a2dventures.com/internet-security) — `en`, 482 tokens, 0 env hits
12. [https://a2dventures.com/post/achieving-product-market-fit-key-steps-for-startups](https://a2dventures.com/post/achieving-product-market-fit-key-steps-for-startups) — `en`, 519 tokens, 2 env hits — keywords: `sustainable`×2
13. [https://a2dventures.com/post/6-essential-tips-for-achieving-product-market-fit](https://a2dventures.com/post/6-essential-tips-for-achieving-product-market-fit) — `en`, 590 tokens, 0 env hits
14. [https://a2dventures.com/post/proof-of-concept-and-minumum-viable-product](https://a2dventures.com/post/proof-of-concept-and-minumum-viable-product) — `en`, 856 tokens, 0 env hits
15. [https://a2dventures.com/post/how-to-calculate-company-valuation](https://a2dventures.com/post/how-to-calculate-company-valuation) — `en`, 591 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 6
- `waterfront` × 3
- `energy` × 2
- `sustainability` × 2
- `environmental` × 1
- `toxic` × 1
- `waste` × 1
- `eco-friendly` × 1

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
