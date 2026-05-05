# Word Count Report: https://www.lysto.gg

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 18,860
- **env_word_count:** 17
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://lysto.gg:443/](https://lysto.gg:443/)

## Sources cited (pages crawled)

1. [https://lysto.gg:443/](https://lysto.gg:443/) — `en`, 1,532 tokens, 1 env hits — keywords: `environment`×1
2. [https://lysto.gg:443/about-us](https://lysto.gg:443/about-us) — `en`, 111 tokens, 0 env hits
3. [https://lysto.gg:443/product](https://lysto.gg:443/product) — `en`, 964 tokens, 1 env hits — keywords: `natural`×1
4. [https://lysto.gg:443/solutions](https://lysto.gg:443/solutions) — `en`, 1,132 tokens, 0 env hits
5. [https://lysto.gg:443/self-hosted-px-platform](https://lysto.gg:443/self-hosted-px-platform) — `en`, 1,571 tokens, 0 env hits
6. [https://lysto.gg:443/mobile-playtesting](https://lysto.gg:443/mobile-playtesting) — `en`, 2,022 tokens, 6 env hits — keywords: `environment`×5, `natural`×1
7. [https://lysto.gg:443/switch-to-lysto](https://lysto.gg:443/switch-to-lysto) — `en`, 914 tokens, 1 env hits — keywords: `environments`×1
8. [https://lysto.gg:443/concept-testing](https://lysto.gg:443/concept-testing) — `en`, 1,260 tokens, 2 env hits — keywords: `natural`×1, `environments`×1
9. [https://lysto.gg:443/lysto-care](https://lysto.gg:443/lysto-care) — `en`, 443 tokens, 0 env hits
10. [https://lysto.gg:443/player-interviews-fgd](https://lysto.gg:443/player-interviews-fgd) — `en`, 1,813 tokens, 0 env hits
11. [https://lysto.gg:443/security](https://lysto.gg:443/security) — `en`, 1,298 tokens, 1 env hits — keywords: `environments`×1
12. [https://lysto.gg:443/game-surveys](https://lysto.gg:443/game-surveys) — `en`, 1,689 tokens, 0 env hits
13. [https://lysto.gg:443/longitudinal-playtesting](https://lysto.gg:443/longitudinal-playtesting) — `en`, 1,220 tokens, 0 env hits
14. [https://lysto.gg:443/pc-playtesting](https://lysto.gg:443/pc-playtesting) — `en`, 1,527 tokens, 4 env hits — keywords: `natural`×2, `environment`×2
15. [https://lysto.gg:443/ai-playtest-analysis](https://lysto.gg:443/ai-playtest-analysis) — `en`, 1,364 tokens, 1 env hits — keywords: `natural`×1

## Env-word breakdown (matched, in original language)

- `environment` × 8
- `natural` × 6
- `environments` × 3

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
