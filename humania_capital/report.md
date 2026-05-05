# Word Count Report: https://www.humaniacap.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,588
- **env_word_count:** 7
- **env_orientation_raw:** 0.20%

## Multi-language alternates declared by site

- `en` → [https://humaniacap.com/](https://humaniacap.com/)

## Sources cited (pages crawled)

1. [https://humaniacap.com/](https://humaniacap.com/) — `en`, 184 tokens, 0 env hits
2. [https://humaniacap.com/about-us](https://humaniacap.com/about-us) — `en`, 525 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://humaniacap.com/investment-strategy](https://humaniacap.com/investment-strategy) — `en`, 373 tokens, 0 env hits
4. [https://humaniacap.com/team](https://humaniacap.com/team) — `en`, 669 tokens, 2 env hits — keywords: `environmental`×1, `sustainability`×1
5. [https://humaniacap.com/news](https://humaniacap.com/news) — `en`, 9 tokens, 0 env hits
6. [https://humaniacap.com/author/humanadmin](https://humaniacap.com/author/humanadmin) — `en`, 184 tokens, 0 env hits
7. [https://humaniacap.com/team/dr-makarem-s-batterjee](https://humaniacap.com/team/dr-makarem-s-batterjee) — `en`, 214 tokens, 0 env hits
8. [https://humaniacap.com/team/akbar-naqi](https://humaniacap.com/team/akbar-naqi) — `en`, 193 tokens, 0 env hits
9. [https://humaniacap.com/team/seifallah-zoghbi](https://humaniacap.com/team/seifallah-zoghbi) — `en`, 245 tokens, 1 env hits — keywords: `fertilizer`×1
10. [https://humaniacap.com/team/omar-ansari](https://humaniacap.com/team/omar-ansari) — `en`, 224 tokens, 3 env hits — keywords: `energy`×2, `environment`×1
11. [https://humaniacap.com/team/aamir-rehan](https://humaniacap.com/team/aamir-rehan) — `en`, 250 tokens, 0 env hits
12. [https://humaniacap.com/team/sheraz-tarar](https://humaniacap.com/team/sheraz-tarar) — `en`, 183 tokens, 0 env hits
13. [https://humaniacap.com/team/eng-sobhi-a-batterjee](https://humaniacap.com/team/eng-sobhi-a-batterjee) — `en`, 225 tokens, 0 env hits
14. [https://humaniacap.com/team/lenin-joseph](https://humaniacap.com/team/lenin-joseph) — `en`, 52 tokens, 0 env hits
15. [https://humaniacap.com/team/mohamed-ali-khan](https://humaniacap.com/team/mohamed-ali-khan) — `en`, 58 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2
- `sustainable` × 1
- `environmental` × 1
- `sustainability` × 1
- `fertilizer` × 1
- `environment` × 1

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
