# Word Count Report: https://www.vouch-technologies.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, ko (primary: `en`)
- **translated:** 0
- **total_word_count:** 17,407
- **env_word_count:** 35
- **env_orientation_raw:** 0.20%

## Multi-language alternates declared by site

- `en` → [https://www.vouch-technologies.com/en/](https://www.vouch-technologies.com/en/)
- `ko` → [https://www.vouch-technologies.com/ko/](https://www.vouch-technologies.com/ko/)

## Sources cited (pages crawled)

1. [https://vouch-technologies.com/en](https://vouch-technologies.com/en) — `en`, 1,362 tokens, 2 env hits — keywords: `sustainability`×2
2. [https://vouch-technologies.com/en/about-us](https://vouch-technologies.com/en/about-us) — `en`, 664 tokens, 0 env hits
3. [https://vouch-technologies.com/ko/about-us](https://vouch-technologies.com/ko/about-us) — `mixed`, 102 tokens, 0 env hits
4. [https://vouch-technologies.com/en/guest-experience-platform](https://vouch-technologies.com/en/guest-experience-platform) — `en`, 872 tokens, 4 env hits — keywords: `sustainable`×2, `sustainability`×2
5. [https://vouch-technologies.com/en/success-stories](https://vouch-technologies.com/en/success-stories) — `en`, 1,011 tokens, 0 env hits
6. [https://vouch-technologies.com/en/room-item-request](https://vouch-technologies.com/en/room-item-request) — `en`, 676 tokens, 0 env hits
7. [https://vouch-technologies.com/en/rooms-operations-managers](https://vouch-technologies.com/en/rooms-operations-managers) — `en`, 1,416 tokens, 7 env hits — keywords: `sustainability`×7
8. [https://vouch-technologies.com/en/user-sitemap](https://vouch-technologies.com/en/user-sitemap) — `en`, 53 tokens, 0 env hits
9. [https://vouch-technologies.com/en/request-for-demo](https://vouch-technologies.com/en/request-for-demo) — `en`, 713 tokens, 0 env hits
10. [https://vouch-technologies.com/en/everything-you-need-to-know-about-data-analytics-for-hotels](https://vouch-technologies.com/en/everything-you-need-to-know-about-data-analytics-for-hotels) — `en`, 3,625 tokens, 4 env hits — keywords: `energy`×4
11. [https://vouch-technologies.com/en/digital-experiences](https://vouch-technologies.com/en/digital-experiences) — `en`, 1,312 tokens, 0 env hits
12. [https://vouch-technologies.com/en/double-revenue-save-cost-hyatt-regency-phnom-penh](https://vouch-technologies.com/en/double-revenue-save-cost-hyatt-regency-phnom-penh) — `en`, 1,866 tokens, 4 env hits — keywords: `sustainability`×2, `carbon`×2
13. [https://vouch-technologies.com/en/fnb-managers](https://vouch-technologies.com/en/fnb-managers) — `en`, 867 tokens, 0 env hits
14. [https://vouch-technologies.com/en/amara-sanctuary-digital-transformation-for-ops-efficiency](https://vouch-technologies.com/en/amara-sanctuary-digital-transformation-for-ops-efficiency) — `en`, 2,420 tokens, 12 env hits — keywords: `sustainable`×2, `eco-friendly`×2, `environment`×2, `carbon`×2, `sustainability`×2, `ecological`×2
15. [https://vouch-technologies.com/en/cybersecurity](https://vouch-technologies.com/en/cybersecurity) — `en`, 448 tokens, 2 env hits — keywords: `preserved`×2

## Env-word breakdown (matched, in original language)

- `sustainability` × 15
- `sustainable` × 4
- `energy` × 4
- `carbon` × 4
- `eco-friendly` × 2
- `environment` × 2
- `ecological` × 2
- `preserved` × 2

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
