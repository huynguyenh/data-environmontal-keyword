# Word Count Report: https://www.destinationoutpost.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,504
- **env_word_count:** 17
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `en` → [https://destinationoutpost.co/](https://destinationoutpost.co/)

## Sources cited (pages crawled)

1. [https://destinationoutpost.co/](https://destinationoutpost.co/) — `en`, 662 tokens, 0 env hits
2. [https://destinationoutpost.co/event/impact-trip-canang-making-class-melukat](https://destinationoutpost.co/event/impact-trip-canang-making-class-melukat) — `en`, 330 tokens, 0 env hits
3. [https://destinationoutpost.co/event/impact-trip-picnic-secret-waterfall-tour](https://destinationoutpost.co/event/impact-trip-picnic-secret-waterfall-tour) — `en`, 241 tokens, 4 env hits — keywords: `waterfall`×3, `waters`×1
4. [https://destinationoutpost.co/event/skillshare-workshop-insight-to-impact-designing-social-project-with-purpose](https://destinationoutpost.co/event/skillshare-workshop-insight-to-impact-designing-social-project-with-purpose) — `en`, 381 tokens, 1 env hits — keywords: `sustainable`×1
5. [https://destinationoutpost.co/company-setup](https://destinationoutpost.co/company-setup) — `en`, 1,106 tokens, 0 env hits
6. [https://destinationoutpost.co/business-operations](https://destinationoutpost.co/business-operations) — `en`, 1,114 tokens, 0 env hits
7. [https://destinationoutpost.co/location/weligama-bay](https://destinationoutpost.co/location/weligama-bay) — `en`, 1,459 tokens, 4 env hits — keywords: `water`×2, `waters`×1, `air`×1
8. [https://destinationoutpost.co/the-post](https://destinationoutpost.co/the-post) — `en`, 294 tokens, 0 env hits
9. [https://destinationoutpost.co/location/ubud](https://destinationoutpost.co/location/ubud) — `en`, 1,262 tokens, 4 env hits — keywords: `water`×3, `air`×1
10. [https://destinationoutpost.co/colive](https://destinationoutpost.co/colive) — `en`, 646 tokens, 1 env hits — keywords: `natural`×1
11. [https://destinationoutpost.co/the-post/remote-work-challenges-and-tips-to-help-you-and-your-team](https://destinationoutpost.co/the-post/remote-work-challenges-and-tips-to-help-you-and-your-team) — `en`, 1,768 tokens, 2 env hits — keywords: `water`×1, `environment`×1
12. [https://destinationoutpost.co/the-post/selina](https://destinationoutpost.co/the-post/selina) — `en`, 572 tokens, 1 env hits — keywords: `energy`×1
13. [https://destinationoutpost.co/accounting-back-office](https://destinationoutpost.co/accounting-back-office) — `en`, 823 tokens, 0 env hits
14. [https://destinationoutpost.co/perks](https://destinationoutpost.co/perks) — `en`, 630 tokens, 0 env hits
15. [https://destinationoutpost.co/events](https://destinationoutpost.co/events) — `en`, 216 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 6
- `waterfall` × 3
- `waters` × 2
- `air` × 2
- `sustainable` × 1
- `natural` × 1
- `environment` × 1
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
