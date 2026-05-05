# Word Count Report: https://www.pointnine.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,896
- **env_word_count:** 2
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://pointnine.com/](https://pointnine.com/)

## Sources cited (pages crawled)

1. [https://pointnine.com/](https://pointnine.com/) — `en`, 893 tokens, 1 env hits — keywords: `natural`×1
2. [https://pointnine.com/love](https://pointnine.com/love) — `en`, 1,475 tokens, 1 env hits — keywords: `energy`×1
3. [https://pointnine.com/imprint](https://pointnine.com/imprint) — `en`, 122 tokens, 0 env hits
4. [https://pointnine.com/companies](https://pointnine.com/companies) — `en`, 90 tokens, 0 env hits
5. [https://pointnine.com/team](https://pointnine.com/team) — `en`, 141 tokens, 0 env hits
6. [https://pointnine.com/library](https://pointnine.com/library) — `en`, 33 tokens, 0 env hits
7. [https://pointnine.com/article/the-state-of-ai-first-services-today](https://pointnine.com/article/the-state-of-ai-first-services-today) — `fr`, 4 tokens, 0 env hits
8. [https://pointnine.com/article/a-first-landscape-of-ai-first-service-businesses](https://pointnine.com/article/a-first-landscape-of-ai-first-service-businesses) — `fr`, 4 tokens, 0 env hits
9. [https://pointnine.com/companies?f34b63bd_page=2](https://pointnine.com/companies?f34b63bd_page=2) — `en`, 90 tokens, 0 env hits
10. [https://pointnine.com/article/the-right-to-switch-under-the-eu-data-act](https://pointnine.com/article/the-right-to-switch-under-the-eu-data-act) — `en`, 6 tokens, 0 env hits
11. [https://pointnine.com/article/ai-killed-my-saas-55646a9a7522](https://pointnine.com/article/ai-killed-my-saas-55646a9a7522) — `de`, 8 tokens, 0 env hits
12. [https://pointnine.com/article/some-learnings-from-vibe-coding-a-knowledge-hub-in-13-days](https://pointnine.com/article/some-learnings-from-vibe-coding-a-knowledge-hub-in-13-days) — `de`, 8 tokens, 0 env hits
13. [https://pointnine.com/article/i-like-everyone-else-have-vibe-coded-a-second-brain](https://pointnine.com/article/i-like-everyone-else-have-vibe-coded-a-second-brain) — `de`, 8 tokens, 0 env hits
14. [https://pointnine.com/article/how-chatgpt-became-my-task-manager-and-why-it-might-become-yours-too](https://pointnine.com/article/how-chatgpt-became-my-task-manager-and-why-it-might-become-yours-too) — `de`, 8 tokens, 0 env hits
15. [https://pointnine.com/article/the-best-code-you-never-wrote](https://pointnine.com/article/the-best-code-you-never-wrote) — `fr`, 6 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 1
- `energy` × 1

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
