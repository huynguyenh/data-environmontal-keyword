# Word Count Report: https://www.interviewer.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 26,490
- **env_word_count:** 27
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://interviewer.ai/](https://interviewer.ai/)

## Sources cited (pages crawled)

1. [https://interviewer.ai/](https://interviewer.ai/) — `en`, 1,891 tokens, 1 env hits — keywords: `natural`×1
2. [https://interviewer.ai/ai-video-interviews-university-admissions](https://interviewer.ai/ai-video-interviews-university-admissions) — `en`, 1,705 tokens, 2 env hits — keywords: `sustainability`×1, `environmental`×1
3. [https://interviewer.ai/about](https://interviewer.ai/about) — `en`, 1,044 tokens, 0 env hits
4. [https://interviewer.ai/testing-for-soft-skills-in-a-remote-environment](https://interviewer.ai/testing-for-soft-skills-in-a-remote-environment) — `en`, 1,264 tokens, 5 env hits — keywords: `environment`×4, `energy`×1
5. [https://interviewer.ai/thinking-about-hiring-internationally](https://interviewer.ai/thinking-about-hiring-internationally) — `en`, 915 tokens, 1 env hits — keywords: `environment`×1
6. [https://interviewer.ai/myths-about-ai-recruiting](https://interviewer.ai/myths-about-ai-recruiting) — `en`, 1,040 tokens, 0 env hits
7. [https://interviewer.ai/evolving-nature-of-work-and-how-it-is-impacting-remote-hiring](https://interviewer.ai/evolving-nature-of-work-and-how-it-is-impacting-remote-hiring) — `en`, 1,267 tokens, 1 env hits — keywords: `energy`×1
8. [https://interviewer.ai/what-to-look-for-in-candidates-for-a-hybrid-work-environment](https://interviewer.ai/what-to-look-for-in-candidates-for-a-hybrid-work-environment) — `en`, 1,497 tokens, 9 env hits — keywords: `environment`×7, `energy`×1, `environments`×1
9. [https://interviewer.ai/how-is-remote-work-impacting-how-we-work](https://interviewer.ai/how-is-remote-work-impacting-how-we-work) — `en`, 1,900 tokens, 2 env hits — keywords: `environmental`×1, `environment`×1
10. [https://interviewer.ai/what-is-adverse-impact](https://interviewer.ai/what-is-adverse-impact) — `en`, 2,786 tokens, 0 env hits
11. [https://interviewer.ai/interview-questions-about-communication](https://interviewer.ai/interview-questions-about-communication) — `en`, 2,831 tokens, 2 env hits — keywords: `wasted`×2
12. [https://interviewer.ai/ai-impact-on-hiring](https://interviewer.ai/ai-impact-on-hiring) — `en`, 2,849 tokens, 1 env hits — keywords: `natural`×1
13. [https://interviewer.ai/high-impact-sales-team](https://interviewer.ai/high-impact-sales-team) — `en`, 1,937 tokens, 2 env hits — keywords: `environments`×1, `environment`×1
14. [https://interviewer.ai/how-expungement-can-impact-guide-hr-professionals](https://interviewer.ai/how-expungement-can-impact-guide-hr-professionals) — `en`, 2,063 tokens, 0 env hits
15. [https://interviewer.ai/the-evolution-of-talent-pool-ai-interviews-impact](https://interviewer.ai/the-evolution-of-talent-pool-ai-interviews-impact) — `en`, 1,501 tokens, 1 env hits — keywords: `natural`×1

## Env-word breakdown (matched, in original language)

- `environment` × 14
- `natural` × 3
- `energy` × 3
- `environmental` × 2
- `environments` × 2
- `wasted` × 2
- `sustainability` × 1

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
