# Word Count Report: https://www.naluri.life

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, id, th (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,790
- **env_word_count:** 5
- **env_orientation_raw:** 0.28%

## Multi-language alternates declared by site

- `en` → [https://www.naluri.life](https://www.naluri.life)
- `id` → [https://www.naluri.life/id/](https://www.naluri.life/id/)
- `th` → [https://www.naluri.life/th/](https://www.naluri.life/th/)

## Sources cited (pages crawled)

1. [https://naluri.life/](https://naluri.life/) — `en`, 577 tokens, 0 env hits
2. [https://naluri.life/about-us/the-team](https://naluri.life/about-us/the-team) — `en`, 154 tokens, 0 env hits
3. [https://naluri.life/about-us/the-company](https://naluri.life/about-us/the-company) — `en`, 168 tokens, 0 env hits
4. [https://naluri.life/community/videos/talking-to-your-provider-about-copd-treatment](https://naluri.life/community/videos/talking-to-your-provider-about-copd-treatment) — `en`, 44 tokens, 0 env hits
5. [https://naluri.life/community/workouts/low-impact-cardio-workout](https://naluri.life/community/workouts/low-impact-cardio-workout) — `en`, 35 tokens, 0 env hits
6. [https://naluri.life/community/videos/speaking-to-loved-ones-about-my-addiction](https://naluri.life/community/videos/speaking-to-loved-ones-about-my-addiction) — `en`, 61 tokens, 0 env hits
7. [https://naluri.life/th/about-us/the-company](https://naluri.life/th/about-us/the-company) — `th`, 4 tokens, 0 env hits
8. [https://naluri.life/th/about-us/the-team](https://naluri.life/th/about-us/the-team) — `en`, 133 tokens, 0 env hits
9. [https://naluri.life/id/about-us/the-company](https://naluri.life/id/about-us/the-company) — `id`, 205 tokens, 0 env hits
10. [https://naluri.life/id/about-us/the-team](https://naluri.life/id/about-us/the-team) — `mixed`, 112 tokens, 0 env hits
11. [https://naluri.life/community/videos/talking-about-anxiety](https://naluri.life/community/videos/talking-about-anxiety) — `en`, 39 tokens, 0 env hits
12. [https://naluri.life/community/webinars/leading-teams-in-high-stress-environments](https://naluri.life/community/webinars/leading-teams-in-high-stress-environments) — `en`, 81 tokens, 4 env hits — keywords: `environments`×4
13. [https://naluri.life/community/webinars/all-about-therapy](https://naluri.life/community/webinars/all-about-therapy) — `en`, 47 tokens, 0 env hits
14. [https://naluri.life/community/webinars/mind-over-mattress-the-impact-of-sleep-on-health-and-wellbeing-naluri](https://naluri.life/community/webinars/mind-over-mattress-the-impact-of-sleep-on-health-and-wellbeing-naluri) — `en`, 84 tokens, 1 env hits — keywords: `environmental`×1
15. [https://naluri.life/community/workouts/low-impact-workout](https://naluri.life/community/workouts/low-impact-workout) — `en`, 46 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 4
- `environmental` × 1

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
