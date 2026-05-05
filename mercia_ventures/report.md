# Word Count Report: https://merciaventures.co.uk

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,226
- **env_word_count:** 9
- **env_orientation_raw:** 0.17%

## Multi-language alternates declared by site

- `en` → [https://merciaventures.co.uk/](https://merciaventures.co.uk/)

## Sources cited (pages crawled)

1. [https://merciaventures.co.uk/](https://merciaventures.co.uk/) — `en`, 535 tokens, 0 env hits
2. [https://merciaventures.co.uk/founders/go-to-market/webinar-what-is-performance-marketing-and-how-it-will-impact-your-bottom-line](https://merciaventures.co.uk/founders/go-to-market/webinar-what-is-performance-marketing-and-how-it-will-impact-your-bottom-line) — `en`, 262 tokens, 2 env hits — keywords: `natural`×2
3. [https://merciaventures.co.uk/founders/go-to-market/how-should-i-think-about-pricing](https://merciaventures.co.uk/founders/go-to-market/how-should-i-think-about-pricing) — `en`, 559 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://merciaventures.co.uk/platform](https://merciaventures.co.uk/platform) — `en`, 418 tokens, 0 env hits
5. [https://merciaventures.co.uk/our-approach](https://merciaventures.co.uk/our-approach) — `en`, 523 tokens, 0 env hits
6. [https://merciaventures.co.uk/founders](https://merciaventures.co.uk/founders) — `en`, 88 tokens, 0 env hits
7. [https://merciaventures.co.uk/who-we-back/ai-software](https://merciaventures.co.uk/who-we-back/ai-software) — `en`, 480 tokens, 0 env hits
8. [https://merciaventures.co.uk/meet-the-team](https://merciaventures.co.uk/meet-the-team) — `en`, 110 tokens, 0 env hits
9. [https://merciaventures.co.uk/who-we-back/deep-tech](https://merciaventures.co.uk/who-we-back/deep-tech) — `en`, 480 tokens, 3 env hits — keywords: `environments`×2, `environmental`×1
10. [https://merciaventures.co.uk/who-we-back](https://merciaventures.co.uk/who-we-back) — `en`, 158 tokens, 0 env hits
11. [https://merciaventures.co.uk/start-the-conversation](https://merciaventures.co.uk/start-the-conversation) — `en`, 215 tokens, 0 env hits
12. [https://merciaventures.co.uk/insights](https://merciaventures.co.uk/insights) — `en`, 288 tokens, 0 env hits
13. [https://merciaventures.co.uk/who-we-back/consumer](https://merciaventures.co.uk/who-we-back/consumer) — `en`, 466 tokens, 0 env hits
14. [https://merciaventures.co.uk/who-we-back/life-sciences](https://merciaventures.co.uk/who-we-back/life-sciences) — `en`, 504 tokens, 3 env hits — keywords: `environments`×3
15. [https://merciaventures.co.uk/policies](https://merciaventures.co.uk/policies) — `en`, 140 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 5
- `natural` × 2
- `sustainable` × 1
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
