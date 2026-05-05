# Word Count Report: https://www.trirec.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,477
- **env_word_count:** 209
- **env_orientation_raw:** 2.80%

## Multi-language alternates declared by site

- `en` → [https://trirec.co/](https://trirec.co/)

## Sources cited (pages crawled)

1. [https://trirec.co/](https://trirec.co/) — `en`, 211 tokens, 5 env hits — keywords: `climate`×2, `energy`×1, `emissions`×1, `natural`×1
2. [https://trirec.co/impact](https://trirec.co/impact) — `en`, 16 tokens, 2 env hits — keywords: `climate`×2
3. [https://trirec.co/impact-1](https://trirec.co/impact-1) — `en`, 16 tokens, 2 env hits — keywords: `climate`×2
4. [https://trirec.co/portfolio](https://trirec.co/portfolio) — `en`, 198 tokens, 17 env hits — keywords: `energy`×7, `carbon`×4, `solar`×2, `air`×2, `sustainable`×1, `waste`×1
5. [https://trirec.co/insights-fusionwhitepaper](https://trirec.co/insights-fusionwhitepaper) — `en`, 410 tokens, 6 env hits — keywords: `energy`×6
6. [https://trirec.co/sfdr](https://trirec.co/sfdr) — `en`, 2,626 tokens, 80 env hits — keywords: `sustainability`×29, `climate`×17, `environmental`×12, `energy`×9, `emissions`×8, `sustainable`×2, `carbon`×1, `waste`×1, `recycling`×1
7. [https://trirec.co/insights](https://trirec.co/insights) — `en`, 22 tokens, 1 env hits — keywords: `energy`×1
8. [https://trirec.co/sfdr-1](https://trirec.co/sfdr-1) — `en`, 2,626 tokens, 80 env hits — keywords: `sustainability`×29, `climate`×17, `environmental`×12, `energy`×9, `emissions`×8, `sustainable`×2, `carbon`×1, `waste`×1, `recycling`×1
9. [https://trirec.co/insights-main](https://trirec.co/insights-main) — `en`, 22 tokens, 1 env hits — keywords: `energy`×1
10. [https://trirec.co/people](https://trirec.co/people) — `en`, 101 tokens, 1 env hits — keywords: `sustainability`×1
11. [https://trirec.co/press](https://trirec.co/press) — `en`, 389 tokens, 9 env hits — keywords: `solar`×3, `carbon`×2, `sustainable`×1, `emissions`×1, `environmental`×1, `sustainability`×1
12. [https://trirec.co/sfdr-2](https://trirec.co/sfdr-2) — `en`, 29 tokens, 0 env hits
13. [https://trirec.co/our-story-4](https://trirec.co/our-story-4) — `ca`, 300 tokens, 0 env hits
14. [https://trirec.co/home](https://trirec.co/home) — `en`, 211 tokens, 5 env hits — keywords: `climate`×2, `energy`×1, `emissions`×1, `natural`×1
15. [https://trirec.co/our-story-1](https://trirec.co/our-story-1) — `ca`, 300 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 60
- `climate` × 42
- `energy` × 35
- `environmental` × 25
- `emissions` × 19
- `carbon` × 8
- `sustainable` × 6
- `solar` × 5
- `waste` × 3
- `natural` × 2
- `air` × 2
- `recycling` × 2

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
