# Word Count Report: https://www.group.gmo

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ja
- **languages_available:** ja (primary: `ja`)
- **translated:** 0
- **total_word_count:** 7,059
- **env_word_count:** 166
- **env_orientation_raw:** 2.35%

## Multi-language alternates declared by site

- `ja` → [https://group.gmo/](https://group.gmo/)

## Sources cited (pages crawled)

1. [https://group.gmo/](https://group.gmo/) — `ja`, 248 tokens, 0 env hits
2. [https://group.gmo/csr/environment](https://group.gmo/csr/environment) — `ja`, 125 tokens, 1 env hits — keywords: `water`×1
3. [https://group.gmo/csr/social/customer-responsibility](https://group.gmo/csr/social/customer-responsibility) — `ja`, 10 tokens, 0 env hits
4. [https://group.gmo/en/csr/environment](https://group.gmo/en/csr/environment) — `en`, 2,137 tokens, 152 env hits — keywords: `water`×26, `climate`×18, `environmental`×17, `sustainability`×15, `environment`×12, `waste`×9, `emissions`×9, `energy`×9, `air`×6, `sustainable`×5, `pollution`×3, `natural`×3, `conservation`×3, `carbon`×3, `conserve`×3, `water-saving`×2, `preserving`×1, `environmentally`×1, `eco-friendly`×1, `emission`×1, `conserving`×1, `recycle`×1, `recycling`×1, `wasteful`×1, `wastewater`×1
5. [https://group.gmo/en/csr/social/customer-responsibility](https://group.gmo/en/csr/social/customer-responsibility) — `en`, 409 tokens, 11 env hits — keywords: `sustainability`×5, `environment`×4, `environmental`×1, `climate`×1
6. [https://group.gmo/service/search/4](https://group.gmo/service/search/4) — `ja`, 315 tokens, 0 env hits
7. [https://group.gmo/company-profile](https://group.gmo/company-profile) — `ja`, 27 tokens, 0 env hits
8. [https://group.gmo/company-profile/history](https://group.gmo/company-profile/history) — `ja`, 1,348 tokens, 2 env hits — keywords: `air`×2
9. [https://group.gmo/service/search/6](https://group.gmo/service/search/6) — `ja`, 610 tokens, 0 env hits
10. [https://group.gmo/company-profile/top-message](https://group.gmo/company-profile/top-message) — `ja`, 55 tokens, 0 env hits
11. [https://group.gmo/company-profile/library/group](https://group.gmo/company-profile/library/group) — `ja`, 17 tokens, 0 env hits
12. [https://group.gmo/company-profile/business](https://group.gmo/company-profile/business) — `ja`, 11 tokens, 0 env hits
13. [https://group.gmo/company-profile/groupinfo](https://group.gmo/company-profile/groupinfo) — `ja`, 1,667 tokens, 0 env hits
14. [https://group.gmo/company-profile/access-map/day](https://group.gmo/company-profile/access-map/day) — `ja`, 4 tokens, 0 env hits
15. [https://group.gmo/company-profile/profile](https://group.gmo/company-profile/profile) — `ja`, 76 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 27
- `sustainability` × 20
- `climate` × 19
- `environmental` × 18
- `environment` × 16
- `waste` × 9
- `emissions` × 9
- `energy` × 9
- `air` × 8
- `sustainable` × 5
- `pollution` × 3
- `natural` × 3
- `conservation` × 3
- `carbon` × 3
- `conserve` × 3
- `water-saving` × 2
- `preserving` × 1
- `environmentally` × 1
- `eco-friendly` × 1
- `emission` × 1
- `conserving` × 1
- `recycle` × 1
- `recycling` × 1
- `wasteful` × 1
- `wastewater` × 1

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
