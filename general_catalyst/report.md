# Word Count Report: https://www.generalcatalyst.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 14,990
- **env_word_count:** 45
- **env_orientation_raw:** 0.30%

## Multi-language alternates declared by site

- `en` → [https://generalcatalyst.com/](https://generalcatalyst.com/)

## Sources cited (pages crawled)

1. [https://generalcatalyst.com/](https://generalcatalyst.com/) — `en`, 631 tokens, 1 env hits — keywords: `energy`×1
2. [https://generalcatalyst.com/stories/a-manifesto-for-responsible-ai](https://generalcatalyst.com/stories/a-manifesto-for-responsible-ai) — `en`, 3,450 tokens, 7 env hits — keywords: `preserving`×1, `environment`×1, `environmental`×1, `sustainability`×1, `preserve`×1, `environments`×1, `watermarking`×1
3. [https://generalcatalyst.com/stories/an-open-invitation-to-embrace-responsible-innovation](https://generalcatalyst.com/stories/an-open-invitation-to-embrace-responsible-innovation) — `en`, 1,508 tokens, 3 env hits — keywords: `sustainable`×1, `environment`×1, `sustainability`×1
4. [https://generalcatalyst.com/stories/development-environments-move-to-the-cloud](https://generalcatalyst.com/stories/development-environments-move-to-the-cloud) — `en`, 673 tokens, 10 env hits — keywords: `environments`×8, `environment`×1, `waste`×1
5. [https://generalcatalyst.com/stories/general-catalyst-welcomes-new-members-to-responsible-innovation-labs](https://generalcatalyst.com/stories/general-catalyst-welcomes-new-members-to-responsible-innovation-labs) — `en`, 811 tokens, 1 env hits — keywords: `climate`×1
6. [https://generalcatalyst.com/stories/responsible-innovation-in-india](https://generalcatalyst.com/stories/responsible-innovation-in-india) — `en`, 1,261 tokens, 4 env hits — keywords: `sustainable`×3, `energy`×1
7. [https://generalcatalyst.com/companies/mission-control-games](https://generalcatalyst.com/companies/mission-control-games) — `en`, 293 tokens, 0 env hits
8. [https://generalcatalyst.com/gcamplified/development-environments-move-to-the-cloud](https://generalcatalyst.com/gcamplified/development-environments-move-to-the-cloud) — `en`, 673 tokens, 10 env hits — keywords: `environments`×8, `environment`×1, `waste`×1
9. [https://generalcatalyst.com/solutions](https://generalcatalyst.com/solutions) — `en`, 618 tokens, 0 env hits
10. [https://generalcatalyst.com/stories/the-future-of-services](https://generalcatalyst.com/stories/the-future-of-services) — `en`, 2,044 tokens, 1 env hits — keywords: `environments`×1
11. [https://generalcatalyst.com/portfolio](https://generalcatalyst.com/portfolio) — `en`, 590 tokens, 3 env hits — keywords: `energy`×3
12. [https://generalcatalyst.com/stories?category=Insights&tab=categories](https://generalcatalyst.com/stories?category=Insights&tab=categories) — `en`, 1,255 tokens, 2 env hits — keywords: `energy`×2
13. [https://generalcatalyst.com/companies/anthropic](https://generalcatalyst.com/companies/anthropic) — `en`, 290 tokens, 0 env hits
14. [https://generalcatalyst.com/portfolio?sector=Fintech](https://generalcatalyst.com/portfolio?sector=Fintech) — `en`, 590 tokens, 3 env hits — keywords: `energy`×3
15. [https://generalcatalyst.com/companies/anduril](https://generalcatalyst.com/companies/anduril) — `en`, 303 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 18
- `energy` × 10
- `environment` × 4
- `sustainable` × 4
- `sustainability` × 2
- `waste` × 2
- `preserving` × 1
- `environmental` × 1
- `preserve` × 1
- `watermarking` × 1
- `climate` × 1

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
