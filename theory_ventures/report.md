# Word Count Report: https://theoryvc.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 16,476
- **env_word_count:** 3
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://theoryvc.com/](https://theoryvc.com/)

## Sources cited (pages crawled)

1. [https://theoryvc.com/](https://theoryvc.com/) — `en`, 26 tokens, 0 env hits
2. [https://theoryvc.com/about](https://theoryvc.com/about) — `en`, 89 tokens, 0 env hits
3. [https://theoryvc.com/portfolio](https://theoryvc.com/portfolio) — `en`, 221 tokens, 0 env hits
4. [https://theoryvc.com/blog](https://theoryvc.com/blog) — `en`, 148 tokens, 0 env hits
5. [https://theoryvc.com/team](https://theoryvc.com/team) — `en`, 140 tokens, 0 env hits
6. [https://theoryvc.com/blog-posts/degrading-changes-what-do-you-do-when-a-better-model-is-worse](https://theoryvc.com/blog-posts/degrading-changes-what-do-you-do-when-a-better-model-is-worse) — `en`, 1,479 tokens, 0 env hits
7. [https://theoryvc.com/blog-posts/does-venture-care-about-developers](https://theoryvc.com/blog-posts/does-venture-care-about-developers) — `en`, 990 tokens, 1 env hits — keywords: `natural`×1
8. [https://theoryvc.com/blog-posts/an-agent-skills-platform-for-the-real-world-our-investment-in-backops](https://theoryvc.com/blog-posts/an-agent-skills-platform-for-the-real-world-our-investment-in-backops) — `en`, 1,276 tokens, 1 env hits — keywords: `water`×1
9. [https://theoryvc.com/blog-posts/security-giants-data-platforms-are-not-built-for-ai-what-will-happen-to-them](https://theoryvc.com/blog-posts/security-giants-data-platforms-are-not-built-for-ai-what-will-happen-to-them) — `en`, 1,442 tokens, 0 env hits
10. [https://theoryvc.com/blog-posts/from-context-engineering-to-context-platforms](https://theoryvc.com/blog-posts/from-context-engineering-to-context-platforms) — `en`, 1,353 tokens, 0 env hits
11. [https://theoryvc.com/blog-posts/composable-software-platforms-in-practice](https://theoryvc.com/blog-posts/composable-software-platforms-in-practice) — `en`, 1,862 tokens, 0 env hits
12. [https://theoryvc.com/blog-posts/every-llm-company-is-a-search-company-and-search-is-hard-the-future-of-llm-retrieval-systems](https://theoryvc.com/blog-posts/every-llm-company-is-a-search-company-and-search-is-hard-the-future-of-llm-retrieval-systems) — `en`, 1,670 tokens, 0 env hits
13. [https://theoryvc.com/blog-posts/taste-driven-development](https://theoryvc.com/blog-posts/taste-driven-development) — `en`, 2,531 tokens, 0 env hits
14. [https://theoryvc.com/blog-posts/a-proactive-system-of-intelligence-for-security-our-investment-in-artemis](https://theoryvc.com/blog-posts/a-proactive-system-of-intelligence-for-security-our-investment-in-artemis) — `en`, 1,316 tokens, 1 env hits — keywords: `environment`×1
15. [https://theoryvc.com/blog-posts/saas-might-be-dead-but-primitives-arent](https://theoryvc.com/blog-posts/saas-might-be-dead-but-primitives-arent) — `en`, 1,933 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 1
- `water` × 1
- `environment` × 1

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
