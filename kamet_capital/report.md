# Word Count Report: https://kametcapital.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,079
- **env_word_count:** 9
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://kametcapital.com/](https://kametcapital.com/)

## Sources cited (pages crawled)

1. [https://kametcapital.com/](https://kametcapital.com/) — `en`, 592 tokens, 0 env hits
2. [https://kametcapital.com/about-us](https://kametcapital.com/about-us) — `en`, 977 tokens, 1 env hits — keywords: `preserving`×1
3. [https://kametcapital.com/index.php/about-us](https://kametcapital.com/index.php/about-us) — `en`, 977 tokens, 1 env hits — keywords: `preserving`×1
4. [https://kametcapital.com/kamet-capital-introduces-income-optimizer-portfolio-a-resilient-strategy-for-high-interest-rate-environments](https://kametcapital.com/kamet-capital-introduces-income-optimizer-portfolio-a-resilient-strategy-for-high-interest-rate-environments) — `en`, 1,096 tokens, 5 env hits — keywords: `environments`×3, `natural`×1, `environment`×1
5. [https://kametcapital.com/services](https://kametcapital.com/services) — `en`, 493 tokens, 0 env hits
6. [https://kametcapital.com/investment-managment](https://kametcapital.com/investment-managment) — `en`, 536 tokens, 1 env hits — keywords: `preserve`×1
7. [https://kametcapital.com/cdn-cgi/l/email-protection](https://kametcapital.com/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
8. [https://kametcapital.com/index.php/administrative-functions](https://kametcapital.com/index.php/administrative-functions) — `en`, 361 tokens, 0 env hits
9. [https://kametcapital.com/index.php/founders-fund](https://kametcapital.com/index.php/founders-fund) — `en`, 527 tokens, 0 env hits
10. [https://kametcapital.com/household-estate-management](https://kametcapital.com/household-estate-management) — `en`, 420 tokens, 0 env hits
11. [https://kametcapital.com/index.php/meet-the-team](https://kametcapital.com/index.php/meet-the-team) — `en`, 881 tokens, 0 env hits
12. [https://kametcapital.com/income-innovation-fund](https://kametcapital.com/income-innovation-fund) — `en`, 579 tokens, 1 env hits — keywords: `environment`×1
13. [https://kametcapital.com/index.php/long-term-capital-fund](https://kametcapital.com/index.php/long-term-capital-fund) — `en`, 539 tokens, 0 env hits
14. [https://kametcapital.com/insights](https://kametcapital.com/insights) — `en`, 545 tokens, 0 env hits
15. [https://kametcapital.com/investments](https://kametcapital.com/investments) — `en`, 556 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 3
- `preserving` × 2
- `environment` × 2
- `natural` × 1
- `preserve` × 1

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
