# Word Count Report: https://www.wiz.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,438
- **env_word_count:** 10
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://wiz.ai/](https://wiz.ai/)

## Sources cited (pages crawled)

1. [https://wiz.ai/](https://wiz.ai/) — `en`, 953 tokens, 4 env hits — keywords: `natural`×4
2. [https://wiz.ai/about-us](https://wiz.ai/about-us) — `en`, 491 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://wiz.ai/game-changing-communication-how-llms-are-impacting-southeast-asian-telcos](https://wiz.ai/game-changing-communication-how-llms-are-impacting-southeast-asian-telcos) — `en`, 657 tokens, 1 env hits — keywords: `natural`×1
4. [https://wiz.ai/revolutionizing-hr-the-transformative-impact-of-ai-assistant-in-human-resources](https://wiz.ai/revolutionizing-hr-the-transformative-impact-of-ai-assistant-in-human-resources) — `en`, 820 tokens, 1 env hits — keywords: `environment`×1
5. [https://wiz.ai/wiz-platform](https://wiz.ai/wiz-platform) — `en`, 446 tokens, 0 env hits
6. [https://wiz.ai/pldt-pioneers-ai-powered-customer-care-with-wiz-ai-voice-ai-solution-on-azure](https://wiz.ai/pldt-pioneers-ai-powered-customer-care-with-wiz-ai-voice-ai-solution-on-azure) — `en`, 1,344 tokens, 1 env hits — keywords: `natural`×1
7. [https://wiz.ai/wiz-insights](https://wiz.ai/wiz-insights) — `en`, 418 tokens, 0 env hits
8. [https://wiz.ai/wiz-privacy-policy-bsp](https://wiz.ai/wiz-privacy-policy-bsp) — `en`, 1,548 tokens, 0 env hits
9. [https://wiz.ai/join-us](https://wiz.ai/join-us) — `en`, 993 tokens, 2 env hits — keywords: `environment`×2
10. [https://wiz.ai/client-stories](https://wiz.ai/client-stories) — `en`, 244 tokens, 0 env hits
11. [https://wiz.ai/wiz-engage](https://wiz.ai/wiz-engage) — `en`, 444 tokens, 0 env hits
12. [https://wiz.ai/insurance](https://wiz.ai/insurance) — `en`, 222 tokens, 0 env hits
13. [https://wiz.ai/business-process-outsourcing](https://wiz.ai/business-process-outsourcing) — `en`, 329 tokens, 0 env hits
14. [https://wiz.ai/news](https://wiz.ai/news) — `en`, 266 tokens, 0 env hits
15. [https://wiz.ai/fmcg](https://wiz.ai/fmcg) — `en`, 263 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 6
- `environment` × 3
- `sustainable` × 1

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
