# Word Count Report: https://kronikare.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,931
- **env_word_count:** 7
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://kronikare.ai/](https://kronikare.ai/)

## Sources cited (pages crawled)

1. [https://kronikare.ai/](https://kronikare.ai/) — `en`, 758 tokens, 0 env hits
2. [https://kronikare.ai/about-kronikare-pte-ltd](https://kronikare.ai/about-kronikare-pte-ltd) — `en`, 589 tokens, 4 env hits — keywords: `environment`×2, `carbon`×2
3. [https://kronikare.ai/smart-nation-u-exhibition-from-30th-november-2019-to-1st-december-2019-9-am-6-pm-downtown-east-free-admission](https://kronikare.ai/smart-nation-u-exhibition-from-30th-november-2019-to-1st-december-2019-9-am-6-pm-downtown-east-free-admission) — `en`, 517 tokens, 0 env hits
4. [https://kronikare.ai/product-support-training](https://kronikare.ai/product-support-training) — `en`, 574 tokens, 0 env hits
5. [https://kronikare.ai/kronikare-faq](https://kronikare.ai/kronikare-faq) — `en`, 1,612 tokens, 3 env hits — keywords: `environmental`×1, `environments`×1, `waterproof`×1
6. [https://kronikare.ai/news-and-events-updates](https://kronikare.ai/news-and-events-updates) — `en`, 1,206 tokens, 0 env hits
7. [https://kronikare.ai/ithermo](https://kronikare.ai/ithermo) — `en`, 293 tokens, 0 env hits
8. [https://kronikare.ai/kronikare-how-does-it-work](https://kronikare.ai/kronikare-how-does-it-work) — `en`, 821 tokens, 0 env hits
9. [https://kronikare.ai/launch-of-new-kronikare-website](https://kronikare.ai/launch-of-new-kronikare-website) — `en`, 365 tokens, 0 env hits
10. [https://kronikare.ai/new-scanner-can-assess-wounds-in-seconds](https://kronikare.ai/new-scanner-can-assess-wounds-in-seconds) — `en`, 489 tokens, 0 env hits
11. [https://kronikare.ai/blog-post-1](https://kronikare.ai/blog-post-1) — `en`, 1,097 tokens, 0 env hits
12. [https://kronikare.ai/5-singapore-ai-initiatives-everyone-should-know](https://kronikare.ai/5-singapore-ai-initiatives-everyone-should-know) — `en`, 1,774 tokens, 0 env hits
13. [https://kronikare.ai/leg-up-for-ai-with-moves-to-develop-singaporean-talent](https://kronikare.ai/leg-up-for-ai-with-moves-to-develop-singaporean-talent) — `en`, 891 tokens, 0 env hits
14. [https://kronikare.ai/app-can-be-boon-to-diabetics](https://kronikare.ai/app-can-be-boon-to-diabetics) — `en`, 458 tokens, 0 env hits
15. [https://kronikare.ai/ai-startup-kronikare-diagnoses-wounds-with-smartphones](https://kronikare.ai/ai-startup-kronikare-diagnoses-wounds-with-smartphones) — `en`, 1,487 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 2
- `carbon` × 2
- `environmental` × 1
- `environments` × 1
- `waterproof` × 1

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
