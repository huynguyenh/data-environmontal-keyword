# Word Count Report: https://www.hivedata.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,399
- **env_word_count:** 28
- **env_orientation_raw:** 0.27%

## Multi-language alternates declared by site

- `en` → [https://hivedata.com/](https://hivedata.com/)

## Sources cited (pages crawled)

1. [https://hivedata.com/](https://hivedata.com/) — `en`, 492 tokens, 0 env hits
2. [https://hivedata.com/about](https://hivedata.com/about) — `en`, 685 tokens, 0 env hits
3. [https://hivedata.com/everything-to-know-about-fractional-cfos](https://hivedata.com/everything-to-know-about-fractional-cfos) — `en`, 816 tokens, 3 env hits — keywords: `environment`×1, `environments`×1, `sustainable`×1
4. [https://hivedata.com/batista-makes-emotional-confession-about-personal-75](https://hivedata.com/batista-makes-emotional-confession-about-personal-75) — `en`, 2,173 tokens, 1 env hits — keywords: `environment`×1
5. [https://hivedata.com/debunking-common-myths-about-gambling-what-hard](https://hivedata.com/debunking-common-myths-about-gambling-what-hard) — `en`, 528 tokens, 2 env hits — keywords: `environment`×2
6. [https://hivedata.com/understanding-responsible-gambling-how-to-enjoy](https://hivedata.com/understanding-responsible-gambling-how-to-enjoy) — `en`, 577 tokens, 1 env hits — keywords: `environment`×1
7. [https://hivedata.com/understanding-the-allure-of-casino-promotions-and-how-they-impact-players](https://hivedata.com/understanding-the-allure-of-casino-promotions-and-how-they-impact-players) — `en`, 718 tokens, 2 env hits — keywords: `environment`×1, `water`×1
8. [https://hivedata.com/exploring-the-future-of-casinos-what-unknown-can-teach-us-about-gaming-trends](https://hivedata.com/exploring-the-future-of-casinos-what-unknown-can-teach-us-about-gaming-trends) — `en`, 588 tokens, 2 env hits — keywords: `environments`×1, `environment`×1
9. [https://hivedata.com/the-impact-of-technology-on-modern-gambling](https://hivedata.com/the-impact-of-technology-on-modern-gambling) — `en`, 614 tokens, 4 env hits — keywords: `environment`×3, `sustainable`×1
10. [https://hivedata.com/the-impact-of-technology-on-gambling-how-chicken-4](https://hivedata.com/the-impact-of-technology-on-gambling-how-chicken-4) — `en`, 672 tokens, 1 env hits — keywords: `environment`×1
11. [https://hivedata.com/responsible-gambling-tips-and-techniques-you](https://hivedata.com/responsible-gambling-tips-and-techniques-you) — `th`, 38 tokens, 0 env hits
12. [https://hivedata.com/the-impact-of-gambling-on-mental-health-and-its](https://hivedata.com/the-impact-of-gambling-on-mental-health-and-its) — `ar`, 47 tokens, 0 env hits
13. [https://hivedata.com/understanding-gambling-addiction-signs-impacts-and](https://hivedata.com/understanding-gambling-addiction-signs-impacts-and) — `en`, 555 tokens, 3 env hits — keywords: `environment`×2, `environments`×1
14. [https://hivedata.com/l-x27-impact-des-technologies-modernes-sur-l-x27](https://hivedata.com/l-x27-impact-des-technologies-modernes-sur-l-x27) — `fr`, 1,336 tokens, 0 env hits
15. [https://hivedata.com/embracing-responsible-gambling-key-practices-for-a](https://hivedata.com/embracing-responsible-gambling-key-practices-for-a) — `en`, 560 tokens, 9 env hits — keywords: `sustainable`×6, `environment`×3

## Env-word breakdown (matched, in original language)

- `environment` × 16
- `sustainable` × 8
- `environments` × 3
- `water` × 1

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
