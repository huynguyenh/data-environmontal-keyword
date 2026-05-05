# Word Count Report: https://www.consoliads.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en, ar, cn, ru (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,227
- **env_word_count:** 26
- **env_orientation_raw:** 0.25%

## Multi-language alternates declared by site

- `en` → [https://consoliads.com/](https://consoliads.com/)
- `ar` → [https://consoliads.com/ar/](https://consoliads.com/ar/)
- `cn` → [https://consoliads.com/zh-hans/](https://consoliads.com/zh-hans/)
- `ru` → [https://consoliads.com/ru/](https://consoliads.com/ru/)

## Sources cited (pages crawled)

1. [https://consoliads.com/](https://consoliads.com/) — `en`, 1,116 tokens, 4 env hits — keywords: `waterfalls`×2, `waterfall`×2
2. [https://consoliads.com/embrace-valuable-blended-in-game-advertising-with-the-immersive-adstm](https://consoliads.com/embrace-valuable-blended-in-game-advertising-with-the-immersive-adstm) — `en`, 1,044 tokens, 6 env hits — keywords: `environment`×4, `environments`×1, `natural`×1
3. [https://consoliads.com/gdpr-regulations](https://consoliads.com/gdpr-regulations) — `en`, 194 tokens, 0 env hits
4. [https://consoliads.com/ar](https://consoliads.com/ar) — `ar`, 103 tokens, 0 env hits
5. [https://consoliads.com/partner-program](https://consoliads.com/partner-program) — `en`, 375 tokens, 0 env hits
6. [https://consoliads.com/advertisers](https://consoliads.com/advertisers) — `en`, 521 tokens, 0 env hits
7. [https://consoliads.com/ru](https://consoliads.com/ru) — `ru`, 105 tokens, 0 env hits
8. [https://consoliads.com/knowledge-base](https://consoliads.com/knowledge-base) — `en`, 156 tokens, 0 env hits
9. [https://consoliads.com/publishers](https://consoliads.com/publishers) — `en`, 598 tokens, 2 env hits — keywords: `environment`×2
10. [https://consoliads.com/media-centre](https://consoliads.com/media-centre) — `en`, 535 tokens, 0 env hits
11. [https://consoliads.com/zh-hans](https://consoliads.com/zh-hans) — `en`, 121 tokens, 0 env hits
12. [https://consoliads.com/in-game-advertising-in-vr-2022-how-things-might-be](https://consoliads.com/in-game-advertising-in-vr-2022-how-things-might-be) — `en`, 1,519 tokens, 10 env hits — keywords: `environment`×7, `environments`×2, `energy`×1
13. [https://consoliads.com/accelerate](https://consoliads.com/accelerate) — `en`, 2,099 tokens, 3 env hits — keywords: `environment`×2, `waterfall`×1
14. [https://consoliads.com/what-will-advertising-in-metaverse-be-like](https://consoliads.com/what-will-advertising-in-metaverse-be-like) — `en`, 1,741 tokens, 1 env hits — keywords: `environment`×1
15. [https://consoliads.com/mobile-game-monetization-platform](https://consoliads.com/mobile-game-monetization-platform) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 16
- `waterfall` × 3
- `environments` × 3
- `waterfalls` × 2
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
