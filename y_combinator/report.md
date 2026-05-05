# Word Count Report: https://www.ycombinator.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,726
- **env_word_count:** 2
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://ycombinator.com/](https://ycombinator.com/)

## Sources cited (pages crawled)

1. [https://ycombinator.com/](https://ycombinator.com/) — `en`, 1,488 tokens, 1 env hits — keywords: `waterloo`×1
2. [https://ycombinator.com/about](https://ycombinator.com/about) — `en`, 1,323 tokens, 1 env hits — keywords: `energy`×1
3. [https://ycombinator.com/ethics](https://ycombinator.com/ethics) — `en`, 378 tokens, 0 env hits
4. [https://ycombinator.com/library?categories=Social%20Missions](https://ycombinator.com/library?categories=Social%20Missions) — `en`, 5 tokens, 0 env hits
5. [https://ycombinator.com/library/Kb-the-truth-about-building-ai-startups-today-lightcone-podcast-ep-1](https://ycombinator.com/library/Kb-the-truth-about-building-ai-startups-today-lightcone-podcast-ep-1) — `en`, 16 tokens, 0 env hits
6. [https://ycombinator.com/library/5O-building-a-startup-is-about-solving-a-problem](https://ycombinator.com/library/5O-building-a-startup-is-about-solving-a-problem) — `en`, 13 tokens, 0 env hits
7. [https://ycombinator.com/library/IU-dalton-michael-the-truth-about-y-combinator](https://ycombinator.com/library/IU-dalton-michael-the-truth-about-y-combinator) — `en`, 12 tokens, 0 env hits
8. [https://ycombinator.com/library/8L-what-s-different-about-unicorns](https://ycombinator.com/library/8L-what-s-different-about-unicorns) — `en`, 10 tokens, 0 env hits
9. [https://ycombinator.com/library/Ib-dalton-michael-what-basic-game-theory-teaches-us-about-startups](https://ycombinator.com/library/Ib-dalton-michael-what-basic-game-theory-teaches-us-about-startups) — `en`, 15 tokens, 0 env hits
10. [https://ycombinator.com/library/N1-what-everyone-is-getting-wrong-about-ai-and-jobs](https://ycombinator.com/library/N1-what-everyone-is-getting-wrong-about-ai-and-jobs) — `en`, 14 tokens, 0 env hits
11. [https://ycombinator.com/library/6p-all-about-pivoting](https://ycombinator.com/library/6p-all-about-pivoting) — `en`, 8 tokens, 0 env hits
12. [https://ycombinator.com/library/MK-why-every-founder-should-care-about-design](https://ycombinator.com/library/MK-why-every-founder-should-care-about-design) — `en`, 12 tokens, 0 env hits
13. [https://ycombinator.com/verify](https://ycombinator.com/verify) — `en`, 325 tokens, 0 env hits
14. [https://ycombinator.com/library/Lp-how-to-build-the-future-sam-altman](https://ycombinator.com/library/Lp-how-to-build-the-future-sam-altman) — `en`, 12 tokens, 0 env hits
15. [https://ycombinator.com/demoday](https://ycombinator.com/demoday) — `en`, 95 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waterloo` × 1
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
