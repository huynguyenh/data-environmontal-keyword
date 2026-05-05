# Word Count Report: https://www.smrt.com.sg

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 5,070
- **env_word_count:** 71
- **env_orientation_raw:** 1.40%

## Sources cited (pages crawled)

1. [https://smrt.com.sg/](https://smrt.com.sg/) — `en`, 721 tokens, 2 env hits — keywords: `sustainable`×1, `carbon`×1
2. [https://smrt.com.sg/sustainability/governance/responsible-practices](https://smrt.com.sg/sustainability/governance/responsible-practices) — `en`, 608 tokens, 8 env hits — keywords: `sustainability`×3, `sustainable`×2, `environmental`×1, `emissions`×1, `environment`×1
3. [https://smrt.com.sg/sustainability/social/engaging-local-communities](https://smrt.com.sg/sustainability/social/engaging-local-communities) — `en`, 513 tokens, 6 env hits — keywords: `sustainability`×2, `sustainable`×2, `environmental`×1, `climate`×1
4. [https://smrt.com.sg/sustainability/sustainability-at-smrt/our-commitments](https://smrt.com.sg/sustainability/sustainability-at-smrt/our-commitments) — `en`, 89 tokens, 7 env hits — keywords: `sustainability`×6, `environmental`×1
5. [https://smrt.com.sg/sustainability](https://smrt.com.sg/sustainability) — `en`, 135 tokens, 8 env hits — keywords: `sustainability`×4, `sustainable`×2, `environment`×1, `carbon`×1
6. [https://smrt.com.sg/sustainability/sustainability-at-smrt](https://smrt.com.sg/sustainability/sustainability-at-smrt) — `en`, 89 tokens, 7 env hits — keywords: `sustainability`×6, `environmental`×1
7. [https://smrt.com.sg/sustainability/social/people-development](https://smrt.com.sg/sustainability/social/people-development) — `en`, 456 tokens, 3 env hits — keywords: `sustainability`×2, `environment`×1
8. [https://smrt.com.sg/sustainability/environment](https://smrt.com.sg/sustainability/environment) — `en`, 369 tokens, 16 env hits — keywords: `energy`×8, `solar`×3, `environment`×2, `sustainability`×1, `carbon`×1, `sustainable`×1
9. [https://smrt.com.sg/sustainability/social/workplace-safety](https://smrt.com.sg/sustainability/social/workplace-safety) — `en`, 499 tokens, 2 env hits — keywords: `sustainability`×1, `waste`×1
10. [https://smrt.com.sg/sustainability/social](https://smrt.com.sg/sustainability/social) — `en`, 456 tokens, 3 env hits — keywords: `sustainability`×2, `environment`×1
11. [https://smrt.com.sg/sustainability/governance](https://smrt.com.sg/sustainability/governance) — `en`, 382 tokens, 1 env hits — keywords: `sustainability`×1
12. [https://smrt.com.sg/sustainability/social/encouraging-public-safety](https://smrt.com.sg/sustainability/social/encouraging-public-safety) — `en`, 370 tokens, 1 env hits — keywords: `sustainability`×1
13. [https://smrt.com.sg/news-publications/publications/sustainability-reports](https://smrt.com.sg/news-publications/publications/sustainability-reports) — `en`, 57 tokens, 6 env hits — keywords: `sustainable`×4, `sustainability`×2
14. [https://smrt.com.sg/sustainability/social/accessibility-and-inclusion](https://smrt.com.sg/sustainability/social/accessibility-and-inclusion) — `en`, 257 tokens, 1 env hits — keywords: `sustainability`×1
15. [https://smrt.com.sg/who-we-are/about-us](https://smrt.com.sg/who-we-are/about-us) — `en`, 69 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 32
- `sustainable` × 12
- `energy` × 8
- `environment` × 6
- `environmental` × 4
- `carbon` × 3
- `solar` × 3
- `emissions` × 1
- `climate` × 1
- `waste` × 1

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
