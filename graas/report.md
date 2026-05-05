# Word Count Report: https://www.graas.ai

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en, id, th (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,558
- **env_word_count:** 26
- **env_orientation_raw:** 0.22%

## Multi-language alternates declared by site

- `en` → [https://www.graas.ai/](https://www.graas.ai/)
- `id` → [https://www.graas.ai/id](https://www.graas.ai/id)
- `th` → [https://www.graas.ai/th](https://www.graas.ai/th)

## Sources cited (pages crawled)

1. [https://graas.ai/](https://graas.ai/) — `en`, 557 tokens, 1 env hits — keywords: `natural`×1
2. [https://graas.ai/about-us](https://graas.ai/about-us) — `en`, 263 tokens, 0 env hits
3. [https://graas.ai/id/about-us](https://graas.ai/id/about-us) — `id`, 256 tokens, 0 env hits
4. [https://graas.ai/th/about-us](https://graas.ai/th/about-us) — `th`, 105 tokens, 0 env hits
5. [https://graas.ai/in-the-news/sustainable-and-profitable-growth-for-ecommerce-brands-with-predictive-ai](https://graas.ai/in-the-news/sustainable-and-profitable-growth-for-ecommerce-brands-with-predictive-ai) — `en`, 606 tokens, 2 env hits — keywords: `sustainable`×2
6. [https://graas.ai/th/in-the-news/sustainable-and-profitable-growth-for-ecommerce-brands-with-predictive-ai](https://graas.ai/th/in-the-news/sustainable-and-profitable-growth-for-ecommerce-brands-with-predictive-ai) — `en`, 589 tokens, 2 env hits — keywords: `sustainable`×2
7. [https://graas.ai/in-the-news/unravelling-the-impact-of-ai-and-machine-learning-on-the-future-of-ecommerce](https://graas.ai/in-the-news/unravelling-the-impact-of-ai-and-machine-learning-on-the-future-of-ecommerce) — `en`, 1,008 tokens, 0 env hits
8. [https://graas.ai/th/in-the-news/unravelling-the-impact-of-ai-and-machine-learning-on-the-future-of-ecommerce](https://graas.ai/th/in-the-news/unravelling-the-impact-of-ai-and-machine-learning-on-the-future-of-ecommerce) — `en`, 991 tokens, 0 env hits
9. [https://graas.ai/blogs](https://graas.ai/blogs) — `en`, 1,143 tokens, 4 env hits — keywords: `sustainable`×2, `waste`×1, `wasted`×1
10. [https://graas.ai/pricing](https://graas.ai/pricing) — `en`, 558 tokens, 2 env hits — keywords: `natural`×2
11. [https://graas.ai/?r=0](https://graas.ai/?r=0) — `en`, 557 tokens, 1 env hits — keywords: `natural`×1
12. [https://graas.ai/turbo](https://graas.ai/turbo) — `en`, 640 tokens, 0 env hits
13. [https://graas.ai/ecommerce-performance-marketing](https://graas.ai/ecommerce-performance-marketing) — `en`, 510 tokens, 2 env hits — keywords: `sustainable`×2
14. [https://graas.ai/chattr](https://graas.ai/chattr) — `?`, 0 tokens, 0 env hits
15. [https://graas.ai/data-processing-agreement](https://graas.ai/data-processing-agreement) — `en`, 3,775 tokens, 12 env hits — keywords: `natural`×6, `environment`×5, `environments`×1

## Env-word breakdown (matched, in original language)

- `natural` × 10
- `sustainable` × 8
- `environment` × 5
- `waste` × 1
- `wasted` × 1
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
