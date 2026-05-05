# Word Count Report: https://www.garage.co.jp

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ja
- **languages_available:** ja (primary: `ja`)
- **translated:** 0
- **total_word_count:** 6,556
- **env_word_count:** 176
- **env_orientation_raw:** 2.68%

## Multi-language alternates declared by site

- `ja` → [https://garage.co.jp/](https://garage.co.jp/)

## Sources cited (pages crawled)

1. [https://garage.co.jp/](https://garage.co.jp/) — `ja`, 351 tokens, 1 env hits — keywords: `sustainability`×1
2. [https://garage.co.jp/sustainability/environment](https://garage.co.jp/sustainability/environment) — `ja`, 99 tokens, 3 env hits — keywords: `sustainability`×3
3. [https://garage.co.jp/sustainability/management](https://garage.co.jp/sustainability/management) — `ja`, 101 tokens, 3 env hits — keywords: `sustainability`×2, `environment`×1
4. [https://garage.co.jp/sustainability/social](https://garage.co.jp/sustainability/social) — `ja`, 105 tokens, 4 env hits — keywords: `sustainability`×3, `environment`×1
5. [https://garage.co.jp/sustainability/governance](https://garage.co.jp/sustainability/governance) — `ja`, 101 tokens, 4 env hits — keywords: `sustainability`×3, `environment`×1
6. [https://garage.co.jp/sustainability/related-policies-and-guidelines](https://garage.co.jp/sustainability/related-policies-and-guidelines) — `ja`, 106 tokens, 4 env hits — keywords: `sustainability`×3, `environment`×1
7. [https://garage.co.jp/sustainability](https://garage.co.jp/sustainability) — `ja`, 131 tokens, 9 env hits — keywords: `sustainability`×8, `environment`×1
8. [https://garage.co.jp/company/about-us](https://garage.co.jp/company/about-us) — `ja`, 147 tokens, 1 env hits — keywords: `sustainability`×1
9. [https://garage.co.jp/sustainability/data](https://garage.co.jp/sustainability/data) — `ja`, 683 tokens, 3 env hits — keywords: `sustainability`×2, `environment`×1
10. [https://garage.co.jp/sustainability/management/approach](https://garage.co.jp/sustainability/management/approach) — `ja`, 65 tokens, 1 env hits — keywords: `sustainability`×1
11. [https://garage.co.jp/en/sustainability/social/human-rights](https://garage.co.jp/en/sustainability/social/human-rights) — `en`, 879 tokens, 19 env hits — keywords: `sustainability`×13, `environment`×4, `sustainable`×2
12. [https://garage.co.jp/en/sustainability/social/with-our-employees](https://garage.co.jp/en/sustainability/social/with-our-employees) — `en`, 1,195 tokens, 22 env hits — keywords: `sustainability`×13, `environment`×9
13. [https://garage.co.jp/en/sustainability/management/approach](https://garage.co.jp/en/sustainability/management/approach) — `en`, 475 tokens, 24 env hits — keywords: `sustainability`×16, `sustainable`×5, `environment`×3
14. [https://garage.co.jp/en/sustainability/management/materiality](https://garage.co.jp/en/sustainability/management/materiality) — `en`, 1,708 tokens, 46 env hits — keywords: `sustainability`×17, `sustainable`×10, `environment`×8, `environmental`×3, `climate`×2, `emissions`×2, `environments`×1, `energy`×1, `conservation`×1, `carbon`×1
15. [https://garage.co.jp/en/sustainability/related-policies-and-guidelines](https://garage.co.jp/en/sustainability/related-policies-and-guidelines) — `en`, 410 tokens, 32 env hits — keywords: `sustainability`×21, `environment`×6, `environmental`×3, `climate`×2

## Env-word breakdown (matched, in original language)

- `sustainability` × 107
- `environment` × 36
- `sustainable` × 17
- `environmental` × 6
- `climate` × 4
- `emissions` × 2
- `environments` × 1
- `energy` × 1
- `conservation` × 1
- `carbon` × 1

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
