# Word Count Report: https://www.getembed.ai

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 15,256
- **env_word_count:** 6
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://getembed.ai/](https://getembed.ai/)

## Sources cited (pages crawled)

1. [https://getembed.ai/](https://getembed.ai/) — `en`, 1,276 tokens, 0 env hits
2. [https://getembed.ai/products/notifications](https://getembed.ai/products/notifications) — `en`, 1,738 tokens, 0 env hits
3. [https://getembed.ai/products/feeds](https://getembed.ai/products/feeds) — `en`, 1,528 tokens, 1 env hits — keywords: `natural`×1
4. [https://getembed.ai/blog](https://getembed.ai/blog) — `en`, 2,254 tokens, 1 env hits — keywords: `natural`×1
5. [https://getembed.ai/cdn-cgi/l/email-protection](https://getembed.ai/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
6. [https://getembed.ai/categories/product](https://getembed.ai/categories/product) — `en`, 845 tokens, 1 env hits — keywords: `natural`×1
7. [https://getembed.ai/products/agents](https://getembed.ai/products/agents) — `?`, 0 tokens, 0 env hits
8. [https://getembed.ai/categories/research](https://getembed.ai/categories/research) — `en`, 564 tokens, 0 env hits
9. [https://getembed.ai/categories/market](https://getembed.ai/categories/market) — `en`, 318 tokens, 0 env hits
10. [https://getembed.ai/categories/announcement](https://getembed.ai/categories/announcement) — `en`, 674 tokens, 0 env hits
11. [https://getembed.ai/blog/foundation-models-for-finance](https://getembed.ai/blog/foundation-models-for-finance) — `en`, 4,178 tokens, 3 env hits — keywords: `preserves`×2, `natural`×1
12. [https://getembed.ai/blog/personalized-prediction-market-recommendations-for-every-wallet](https://getembed.ai/blog/personalized-prediction-market-recommendations-for-every-wallet) — `en`, 676 tokens, 0 env hits
13. [https://getembed.ai/blog/how-ai-agents-can-get-smarter-with-embed](https://getembed.ai/blog/how-ai-agents-can-get-smarter-with-embed) — `en`, 642 tokens, 0 env hits
14. [https://getembed.ai/categories/guide](https://getembed.ai/categories/guide) — `en`, 325 tokens, 0 env hits
15. [https://getembed.ai/categories/case-study](https://getembed.ai/categories/case-study) — `en`, 238 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 4
- `preserves` × 2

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
