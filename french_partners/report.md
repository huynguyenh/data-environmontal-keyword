# Word Count Report: https://www.frenchpartners.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** fr
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,802
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://frenchpartners.com/](https://frenchpartners.com/)

## Sources cited (pages crawled)

1. [https://frenchpartners.com/](https://frenchpartners.com/) — `fr`, 391 tokens, 0 env hits
2. [https://frenchpartners.com/portefeuille](https://frenchpartners.com/portefeuille) — `fr`, 343 tokens, 0 env hits
3. [https://frenchpartners.com/archinvest](https://frenchpartners.com/archinvest) — `fr`, 218 tokens, 0 env hits
4. [https://frenchpartners.com/track-record](https://frenchpartners.com/track-record) — `fr`, 147 tokens, 0 env hits
5. [https://frenchpartners.com/hello-world-2](https://frenchpartners.com/hello-world-2) — `en`, 209 tokens, 0 env hits
6. [https://frenchpartners.com/80-days-around-the-world](https://frenchpartners.com/80-days-around-the-world) — `en`, 305 tokens, 0 env hits
7. [https://frenchpartners.com/theres-a-voice-that-keeps-on-calling-me](https://frenchpartners.com/theres-a-voice-that-keeps-on-calling-me) — `en`, 319 tokens, 0 env hits
8. [https://frenchpartners.com/hello-world](https://frenchpartners.com/hello-world) — `en`, 140 tokens, 0 env hits
9. [https://frenchpartners.com/bonjour-tout-le-monde](https://frenchpartners.com/bonjour-tout-le-monde) — `fr`, 157 tokens, 0 env hits
10. [https://frenchpartners.com/a-propos](https://frenchpartners.com/a-propos) — `en`, 27 tokens, 0 env hits
11. [https://frenchpartners.com/\"https:/gravatar.com\"](https://frenchpartners.com/\"https:/gravatar.com\") — `?`, 0 tokens, 0 env hits
12. [https://frenchpartners.com/2024/05](https://frenchpartners.com/2024/05) — `en`, 96 tokens, 0 env hits
13. [https://frenchpartners.com/2018/07](https://frenchpartners.com/2018/07) — `en`, 97 tokens, 0 env hits
14. [https://frenchpartners.com/2018/02](https://frenchpartners.com/2018/02) — `en`, 215 tokens, 0 env hits
15. [https://frenchpartners.com/2017/11](https://frenchpartners.com/2017/11) — `en`, 138 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

_No environmental keywords detected._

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
