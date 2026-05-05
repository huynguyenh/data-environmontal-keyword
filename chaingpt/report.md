# Word Count Report: https://www.chaingpt.org

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en, ko (primary: `en`)
- **translated:** 0
- **total_word_count:** 30,239
- **env_word_count:** 13
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://www.chaingpt.org/](https://www.chaingpt.org/)
- `ko` → [https://www.chaingpt.org/ko](https://www.chaingpt.org/ko)

## Sources cited (pages crawled)

1. [https://chaingpt.org/](https://chaingpt.org/) — `en`, 7,647 tokens, 3 env hits — keywords: `carbon`×1, `environments`×1, `natural`×1
2. [https://chaingpt.org/o/isSMm3D18DgdZJzYQLAF/s/02IMVe3hN17zPTDRhn1f](https://chaingpt.org/o/isSMm3D18DgdZJzYQLAF/s/02IMVe3hN17zPTDRhn1f) — `?`, 0 tokens, 0 env hits
3. [https://chaingpt.org/ai-crypto-alerts](https://chaingpt.org/ai-crypto-alerts) — `en`, 1,365 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://chaingpt.org/partners-projects](https://chaingpt.org/partners-projects) — `en`, 740 tokens, 0 env hits
5. [https://chaingpt.org/cdn-cgi/l/email-protection](https://chaingpt.org/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
6. [https://chaingpt.org/crypto-compliance-assistant](https://chaingpt.org/crypto-compliance-assistant) — `en`, 1,593 tokens, 2 env hits — keywords: `climate`×1, `natural`×1
7. [https://chaingpt.org/ai-trading-assistant](https://chaingpt.org/ai-trading-assistant) — `en`, 1,255 tokens, 0 env hits
8. [https://chaingpt.org/ai-agents](https://chaingpt.org/ai-agents) — `en`, 1,003 tokens, 1 env hits — keywords: `environments`×1
9. [https://chaingpt.org/blog](https://chaingpt.org/blog) — `en`, 839 tokens, 0 env hits
10. [https://chaingpt.org/tos](https://chaingpt.org/tos) — `en`, 7,812 tokens, 0 env hits
11. [https://chaingpt.org/smart-contract-auditor](https://chaingpt.org/smart-contract-auditor) — `en`, 1,763 tokens, 3 env hits — keywords: `preserving`×1, `emissions`×1, `environments`×1
12. [https://chaingpt.org/smart-contract-generator](https://chaingpt.org/smart-contract-generator) — `en`, 1,548 tokens, 3 env hits — keywords: `natural`×3
13. [https://chaingpt.org/brand-kit](https://chaingpt.org/brand-kit) — `en`, 367 tokens, 0 env hits
14. [https://chaingpt.org/videos](https://chaingpt.org/videos) — `en`, 754 tokens, 0 env hits
15. [https://chaingpt.org/eligibility-policy](https://chaingpt.org/eligibility-policy) — `en`, 3,553 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 5
- `environments` × 3
- `carbon` × 1
- `sustainable` × 1
- `climate` × 1
- `preserving` × 1
- `emissions` × 1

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
