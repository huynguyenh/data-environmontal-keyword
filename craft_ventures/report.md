# Word Count Report: https://www.craftventures.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 6,631
- **env_word_count:** 1
- **env_orientation_raw:** 0.02%

## Sources cited (pages crawled)

1. [https://craftventures.com/](https://craftventures.com/) — `en`, 425 tokens, 0 env hits
2. [https://craftventures.com/portfolio](https://craftventures.com/portfolio) — `en`, 838 tokens, 0 env hits
3. [https://craftventures.com/cdn-cgi/l/email-protection](https://craftventures.com/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
4. [https://craftventures.com/team](https://craftventures.com/team) — `en`, 536 tokens, 0 env hits
5. [https://craftventures.com/founder](https://craftventures.com/founder) — `en`, 402 tokens, 1 env hits — keywords: `natural`×1
6. [https://craftventures.com/portfolio?2c49f499_page=2](https://craftventures.com/portfolio?2c49f499_page=2) — `en`, 356 tokens, 0 env hits
7. [https://craftventures.com/exec-network](https://craftventures.com/exec-network) — `en`, 497 tokens, 0 env hits
8. [https://craftventures.com/portfolio?2c49f499_page=1](https://craftventures.com/portfolio?2c49f499_page=1) — `en`, 838 tokens, 0 env hits
9. [https://craftventures.com/articles/workos-investing-in-developer-infrastructure-for-enterprise-readiness](https://craftventures.com/articles/workos-investing-in-developer-infrastructure-for-enterprise-readiness) — `en`, 576 tokens, 0 env hits
10. [https://craftventures.com/blog/all](https://craftventures.com/blog/all) — `en`, 905 tokens, 0 env hits
11. [https://craftventures.com/portfolio/clickup](https://craftventures.com/portfolio/clickup) — `en`, 40 tokens, 0 env hits
12. [https://craftventures.com/articles/investing-in-comfy-the-operating-system-for-generative-media](https://craftventures.com/articles/investing-in-comfy-the-operating-system-for-generative-media) — `en`, 1,092 tokens, 0 env hits
13. [https://craftventures.com/portfolio/vanta](https://craftventures.com/portfolio/vanta) — `en`, 55 tokens, 0 env hits
14. [https://craftventures.com/portfolio/norm-ai](https://craftventures.com/portfolio/norm-ai) — `en`, 46 tokens, 0 env hits
15. [https://craftventures.com/articles/craft-ventures-opens-austin-office](https://craftventures.com/articles/craft-ventures-opens-austin-office) — `en`, 25 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 1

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
