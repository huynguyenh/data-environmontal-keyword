# Word Count Report: https://www.leo.capital

## Summary

- **crawl_status:** partial
- **pages_crawled:** 8
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,521
- **env_word_count:** 9
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://leo.capital/](https://leo.capital/)

## Sources cited (pages crawled)

1. [https://leo.capital/](https://leo.capital/) — `en`, 2,182 tokens, 2 env hits — keywords: `climate`×1, `sustainability`×1
2. [https://leo.capital/india-mufg-backed-raise-financial-acquires-trading-platform-stratzy](https://leo.capital/india-mufg-backed-raise-financial-acquires-trading-platform-stratzy) — `en`, 376 tokens, 0 env hits
3. [https://leo.capital/about-us](https://leo.capital/about-us) — `?`, 0 tokens, 0 env hits
4. [https://leo.capital/zeplyn-highlights-reliability-to-court-risk-sensitive-users-in-ai-notetaker-market](https://leo.capital/zeplyn-highlights-reliability-to-court-risk-sensitive-users-in-ai-notetaker-market) — `?`, 0 tokens, 0 env hits
5. [https://leo.capital/stories](https://leo.capital/stories) — `en`, 1,701 tokens, 2 env hits — keywords: `climate`×1, `sustainability`×1
6. [https://leo.capital/pitch-to-us](https://leo.capital/pitch-to-us) — `en`, 1,511 tokens, 2 env hits — keywords: `climate`×1, `sustainability`×1
7. [https://leo.capital/teleship](https://leo.capital/teleship) — `en`, 2,743 tokens, 0 env hits
8. [https://leo.capital/testmu-ai-and-quarks-technosoft-partner-to-power-the-next-era-of-autonomous-quality-engineering](https://leo.capital/testmu-ai-and-quarks-technosoft-partner-to-power-the-next-era-of-autonomous-quality-engineering) — `en`, 1,233 tokens, 1 env hits — keywords: `sustainability`×1
9. [https://leo.capital/company/about-us](https://leo.capital/company/about-us) — `?`, 0 tokens, 0 env hits
10. [https://leo.capital/company/corporate-sustainability](https://leo.capital/company/corporate-sustainability) — `?`, 0 tokens, 0 env hits
11. [https://leo.capital/resources](https://leo.capital/resources) — `en`, 1,701 tokens, 2 env hits — keywords: `climate`×1, `sustainability`×1
12. [https://leo.capital/testmu-ai-launches-kane-cli-the-new-browser-automation-tool-built-for-ai-agents-and-developers](https://leo.capital/testmu-ai-launches-kane-cli-the-new-browser-automation-tool-built-for-ai-agents-and-developers) — `en`, 1,074 tokens, 0 env hits
13. [https://leo.capital/news-releases/general-business-latest-news/environmental-social-governance-list](https://leo.capital/news-releases/general-business-latest-news/environmental-social-governance-list) — `?`, 0 tokens, 0 env hits
14. [https://leo.capital/news-releases/general-business-latest-news/socially-responsible-investing-list](https://leo.capital/news-releases/general-business-latest-news/socially-responsible-investing-list) — `?`, 0 tokens, 0 env hits
15. [https://leo.capital/news-releases/environment-latest-news](https://leo.capital/news-releases/environment-latest-news) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 5
- `climate` × 4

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
