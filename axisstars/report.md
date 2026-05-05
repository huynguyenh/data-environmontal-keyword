# Word Count Report: https://www.axisstars.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,522
- **env_word_count:** 12
- **env_orientation_raw:** 0.18%

## Multi-language alternates declared by site

- `en` → [https://axisstars.com/](https://axisstars.com/)

## Sources cited (pages crawled)

1. [https://axisstars.com/](https://axisstars.com/) — `en`, 567 tokens, 1 env hits — keywords: `environment`×1
2. [https://axisstars.com/our-admissions-ethics-committee](https://axisstars.com/our-admissions-ethics-committee) — `en`, 993 tokens, 9 env hits — keywords: `sustainability`×4, `climate`×2, `environment`×1, `environmentalist`×1, `waste`×1
3. [https://axisstars.com/about](https://axisstars.com/about) — `en`, 409 tokens, 1 env hits — keywords: `environment`×1
4. [https://axisstars.com/sportel-louis-chats-about-axisstars](https://axisstars.com/sportel-louis-chats-about-axisstars) — `en`, 173 tokens, 0 env hits
5. [https://axisstars.com/fr/about](https://axisstars.com/fr/about) — `fr`, 499 tokens, 0 env hits
6. [https://axisstars.com/fr/our-admissions-ethics-committee](https://axisstars.com/fr/our-admissions-ethics-committee) — `fr`, 1,643 tokens, 0 env hits
7. [https://axisstars.com/partner-application-form](https://axisstars.com/partner-application-form) — `en`, 31 tokens, 0 env hits
8. [https://axisstars.com/partners](https://axisstars.com/partners) — `en`, 214 tokens, 0 env hits
9. [https://axisstars.com/talent](https://axisstars.com/talent) — `en`, 218 tokens, 1 env hits — keywords: `environment`×1
10. [https://axisstars.com/news](https://axisstars.com/news) — `en`, 309 tokens, 0 env hits
11. [https://axisstars.com/representative-application-form](https://axisstars.com/representative-application-form) — `en`, 52 tokens, 0 env hits
12. [https://axisstars.com/fr](https://axisstars.com/fr) — `fr`, 740 tokens, 0 env hits
13. [https://axisstars.com/talent-application-form](https://axisstars.com/talent-application-form) — `en`, 24 tokens, 0 env hits
14. [https://axisstars.com/axisstars-influencer-marketing-platform-with-uber-style-ratings](https://axisstars.com/axisstars-influencer-marketing-platform-with-uber-style-ratings) — `en`, 279 tokens, 0 env hits
15. [https://axisstars.com/fr/news](https://axisstars.com/fr/news) — `fr`, 371 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 4
- `sustainability` × 4
- `climate` × 2
- `environmentalist` × 1
- `waste` × 1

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
