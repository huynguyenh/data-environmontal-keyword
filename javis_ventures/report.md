# Word Count Report: https://www.javis-ventures.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,970
- **env_word_count:** 31
- **env_orientation_raw:** 0.52%

## Multi-language alternates declared by site

- `en` → [https://javis-ventures.com/](https://javis-ventures.com/)

## Sources cited (pages crawled)

1. [https://javis-ventures.com/](https://javis-ventures.com/) — `en`, 188 tokens, 1 env hits — keywords: `environmental`×1
2. [https://javis-ventures.com/about](https://javis-ventures.com/about) — `en`, 250 tokens, 0 env hits
3. [https://javis-ventures.com/cdn-cgi/l/email-protection](https://javis-ventures.com/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
4. [https://javis-ventures.com/portfolio](https://javis-ventures.com/portfolio) — `en`, 95 tokens, 0 env hits
5. [https://javis-ventures.com/news](https://javis-ventures.com/news) — `en`, 703 tokens, 3 env hits — keywords: `environmental`×2, `sustainability`×1
6. [https://javis-ventures.com/feed](https://javis-ventures.com/feed) — `?`, 0 tokens, 0 env hits
7. [https://javis-ventures.com/our-team](https://javis-ventures.com/our-team) — `en`, 39 tokens, 0 env hits
8. [https://javis-ventures.com/home-4-page-builder](https://javis-ventures.com/home-4-page-builder) — `en`, 15 tokens, 0 env hits
9. [https://javis-ventures.com/homepage](https://javis-ventures.com/homepage) — `en`, 176 tokens, 0 env hits
10. [https://javis-ventures.com/news/javis-ventures-invests-in-wecare247-to-support-the-caregiver-market-in-vietnam](https://javis-ventures.com/news/javis-ventures-invests-in-wecare247-to-support-the-caregiver-market-in-vietnam) — `en`, 405 tokens, 1 env hits — keywords: `environmental`×1
11. [https://javis-ventures.com/news/javis-ventures-completed-seed-investment-to-vietnams-bnpl-easygop](https://javis-ventures.com/news/javis-ventures-completed-seed-investment-to-vietnams-bnpl-easygop) — `en`, 641 tokens, 3 env hits — keywords: `sustainable`×2, `environmental`×1
12. [https://javis-ventures.com/news/esg-environmental-social-and-governance-investing](https://javis-ventures.com/news/esg-environmental-social-and-governance-investing) — `en`, 737 tokens, 16 env hits — keywords: `environmental`×6, `sustainability`×3, `water`×2, `climate`×2, `sustainable`×1, `carbon`×1, `pollution`×1
13. [https://javis-ventures.com/news/startup-advice-from-successful-entrepreneurs](https://javis-ventures.com/news/startup-advice-from-successful-entrepreneurs) — `en`, 1,785 tokens, 4 env hits — keywords: `sustainable`×2, `environmental`×2
14. [https://javis-ventures.com/news/typical-funding-stages-for-startup](https://javis-ventures.com/news/typical-funding-stages-for-startup) — `en`, 697 tokens, 1 env hits — keywords: `environmental`×1
15. [https://javis-ventures.com/news/special-funding-bridge-for-southeast-asia-tech-startups](https://javis-ventures.com/news/special-funding-bridge-for-southeast-asia-tech-startups) — `en`, 239 tokens, 2 env hits — keywords: `sustainability`×1, `environmental`×1

## Env-word breakdown (matched, in original language)

- `environmental` × 15
- `sustainability` × 5
- `sustainable` × 5
- `water` × 2
- `climate` × 2
- `carbon` × 1
- `pollution` × 1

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
