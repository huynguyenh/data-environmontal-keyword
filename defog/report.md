# Word Count Report: https://www.defog.ai

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,964
- **env_word_count:** 10
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://defog.ai/](https://defog.ai/)

## Sources cited (pages crawled)

1. [https://defog.ai/](https://defog.ai/) — `en`, 412 tokens, 0 env hits
2. [https://defog.ai/product](https://defog.ai/product) — `en`, 424 tokens, 3 env hits — keywords: `environment`×3
3. [https://defog.ai/blog](https://defog.ai/blog) — `en`, 462 tokens, 0 env hits
4. [https://defog.ai/pricing](https://defog.ai/pricing) — `en`, 212 tokens, 0 env hits
5. [https://defog.ai/sqlcoder-downloads](https://defog.ai/sqlcoder-downloads) — `en`, 51 tokens, 0 env hits
6. [https://defog.ai/usecases](https://defog.ai/usecases) — `en`, 248 tokens, 0 env hits
7. [https://defog.ai/sqlcoder-demo](https://defog.ai/sqlcoder-demo) — `en`, 312 tokens, 1 env hits — keywords: `natural`×1
8. [https://defog.ai/blog/open-sourcing-sqleval](https://defog.ai/blog/open-sourcing-sqleval) — `en`, 2,179 tokens, 0 env hits
9. [https://defog.ai/blog/llm-writing-AI-assistant](https://defog.ai/blog/llm-writing-AI-assistant) — `en`, 2,748 tokens, 0 env hits
10. [https://defog.ai/blog/agents](https://defog.ai/blog/agents) — `en`, 549 tokens, 1 env hits — keywords: `environment`×1
11. [https://defog.ai/cdn-cgi/l/email-protection](https://defog.ai/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
12. [https://defog.ai/blog/open-sourcing-sqlcoder-70b](https://defog.ai/blog/open-sourcing-sqlcoder-70b) — `en`, 286 tokens, 0 env hits
13. [https://defog.ai/blog/pilot-program](https://defog.ai/blog/pilot-program) — `en`, 756 tokens, 3 env hits — keywords: `natural`×2, `waters`×1
14. [https://defog.ai/blog/yc-launch](https://defog.ai/blog/yc-launch) — `en`, 439 tokens, 2 env hits — keywords: `natural`×2
15. [https://defog.ai/blog/sqlcoder2-technical-details](https://defog.ai/blog/sqlcoder2-technical-details) — `en`, 886 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 5
- `environment` × 4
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
