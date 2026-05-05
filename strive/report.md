# Word Count Report: https://strive.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 19,310
- **env_word_count:** 175
- **env_orientation_raw:** 0.91%

## Multi-language alternates declared by site

- `en` → [https://strive.com/](https://strive.com/)

## Sources cited (pages crawled)

1. [https://strive.com/](https://strive.com/) — `en`, 867 tokens, 0 env hits
2. [https://strive.com/401k](https://strive.com/401k) — `en`, 926 tokens, 1 env hits — keywords: `emissions`×1
3. [https://strive.com/corporate-governance](https://strive.com/corporate-governance) — `en`, 1,582 tokens, 3 env hits — keywords: `environmental`×2, `emissions`×1
4. [https://strive.com/story](https://strive.com/story) — `en`, 707 tokens, 2 env hits — keywords: `eroded`×1, `natural`×1
5. [https://strive.com/article/strive_merger_resources](https://strive.com/article/strive_merger_resources) — `en`, 1,705 tokens, 0 env hits
6. [https://strive.com/direct-indexing](https://strive.com/direct-indexing) — `en`, 377 tokens, 0 env hits
7. [https://strive.com/team](https://strive.com/team) — `en`, 194 tokens, 0 env hits
8. [https://strive.com/media](https://strive.com/media) — `en`, 1,918 tokens, 0 env hits
9. [https://strive.com/article/smart_money._simplified_podcast_episode_45__stakeholders_vs_shareholders_the_politicalization_within_esg_with_matt_cole](https://strive.com/article/smart_money._simplified_podcast_episode_45__stakeholders_vs_shareholders_the_politicalization_within_esg_with_matt_cole) — `en`, 433 tokens, 7 env hits — keywords: `energy`×5, `conservation`×1, `environmental`×1
10. [https://strive.com/article/common_sense_with_dr._ben_carson_the_trouble_with_esg__investing_with_justin_danhof](https://strive.com/article/common_sense_with_dr._ben_carson_the_trouble_with_esg__investing_with_justin_danhof) — `en`, 166 tokens, 0 env hits
11. [https://strive.com/article/positive_alternative_to_esg_investing](https://strive.com/article/positive_alternative_to_esg_investing) — `en`, 157 tokens, 0 env hits
12. [https://strive.com/article/the_esg_backlash](https://strive.com/article/the_esg_backlash) — `en`, 155 tokens, 0 env hits
13. [https://strive.com/social-media-disclosure](https://strive.com/social-media-disclosure) — `en`, 599 tokens, 0 env hits
14. [https://strive.com/resource-center](https://strive.com/resource-center) — `en`, 7,086 tokens, 100 env hits — keywords: `energy`×56, `climate`×26, `natural`×5, `carbon`×3, `emissions`×2, `sustainability`×2, `environmental`×2, `waters`×1, `sustainable`×1, `water`×1, `solar`×1
15. [https://strive.com/article/shareholder_proposals_targeting_net_zero_emissions__white_paper](https://strive.com/article/shareholder_proposals_targeting_net_zero_emissions__white_paper) — `en`, 2,438 tokens, 62 env hits — keywords: `climate`×37, `emissions`×14, `environmental`×2, `carbon`×2, `environmentalists`×2, `sustainable`×2, `environment`×1, `salvage`×1, `energy`×1

## Env-word breakdown (matched, in original language)

- `climate` × 63
- `energy` × 62
- `emissions` × 18
- `environmental` × 7
- `natural` × 6
- `carbon` × 5
- `sustainable` × 3
- `sustainability` × 2
- `environmentalists` × 2
- `eroded` × 1
- `conservation` × 1
- `waters` × 1
- `water` × 1
- `solar` × 1
- `environment` × 1
- `salvage` × 1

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
