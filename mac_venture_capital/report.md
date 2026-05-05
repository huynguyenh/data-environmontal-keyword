# Word Count Report: https://macventurecapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,412
- **env_word_count:** 41
- **env_orientation_raw:** 0.36%

## Multi-language alternates declared by site

- `en` → [https://macventurecapital.com/](https://macventurecapital.com/)

## Sources cited (pages crawled)

1. [https://macventurecapital.com/](https://macventurecapital.com/) — `en`, 513 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://macventurecapital.com/about](https://macventurecapital.com/about) — `en`, 566 tokens, 0 env hits
3. [https://macventurecapital.com/team](https://macventurecapital.com/team) — `en`, 239 tokens, 0 env hits
4. [https://macventurecapital.com/annual-general-meeting](https://macventurecapital.com/annual-general-meeting) — `en`, 128 tokens, 0 env hits
5. [https://macventurecapital.com/portfolio](https://macventurecapital.com/portfolio) — `en`, 4,892 tokens, 19 env hits — keywords: `energy`×5, `carbon`×5, `solar`×3, `sustainable`×2, `wasteful`×1, `natural`×1, `energy-efficient`×1, `waste`×1
6. [https://macventurecapital.com/membership-login](https://macventurecapital.com/membership-login) — `de`, 6 tokens, 0 env hits
7. [https://macventurecapital.com/news](https://macventurecapital.com/news) — `en`, 275 tokens, 1 env hits — keywords: `energy`×1
8. [https://macventurecapital.com/annual-general-meeting-2025](https://macventurecapital.com/annual-general-meeting-2025) — `en`, 799 tokens, 1 env hits — keywords: `solar`×1
9. [https://macventurecapital.com/annual-general-meeting-2024](https://macventurecapital.com/annual-general-meeting-2024) — `en`, 929 tokens, 0 env hits
10. [https://macventurecapital.com/annual-general-meeting-2023](https://macventurecapital.com/annual-general-meeting-2023) — `en`, 866 tokens, 4 env hits — keywords: `carbon`×3, `environment`×1
11. [https://macventurecapital.com/portfolio?category=aerospace](https://macventurecapital.com/portfolio?category=aerospace) — `en`, 490 tokens, 3 env hits — keywords: `energy`×2, `sustainable`×1
12. [https://macventurecapital.com/portfolio?category=ai-ml](https://macventurecapital.com/portfolio?category=ai-ml) — `en`, 525 tokens, 3 env hits — keywords: `energy`×2, `natural`×1
13. [https://macventurecapital.com/portfolio?category=cyber-security](https://macventurecapital.com/portfolio?category=cyber-security) — `en`, 118 tokens, 2 env hits — keywords: `energy`×2
14. [https://macventurecapital.com/portfolio?category=deep-tech](https://macventurecapital.com/portfolio?category=deep-tech) — `en`, 628 tokens, 5 env hits — keywords: `energy`×2, `wasteful`×1, `waste`×1, `sustainable`×1
15. [https://macventurecapital.com/portfolio?category=ecommerce](https://macventurecapital.com/portfolio?category=ecommerce) — `en`, 438 tokens, 2 env hits — keywords: `energy`×2

## Env-word breakdown (matched, in original language)

- `energy` × 16
- `carbon` × 8
- `sustainable` × 5
- `solar` × 4
- `wasteful` × 2
- `natural` × 2
- `waste` × 2
- `energy-efficient` × 1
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
