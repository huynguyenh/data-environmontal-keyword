# Word Count Report: https://www.iberiscapital.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,291
- **env_word_count:** 48
- **env_orientation_raw:** 0.47%

## Multi-language alternates declared by site

- `en` → [https://iberiscapital.com/](https://iberiscapital.com/)

## Sources cited (pages crawled)

1. [https://iberiscapital.com/](https://iberiscapital.com/) — `en`, 404 tokens, 1 env hits — keywords: `environment`×1
2. [https://iberiscapital.com/about-iberis](https://iberiscapital.com/about-iberis) — `en`, 535 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://iberiscapital.com/about-iberis?lang=en](https://iberiscapital.com/about-iberis?lang=en) — `en`, 535 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://iberiscapital.com/sustainable_investments](https://iberiscapital.com/sustainable_investments) — `en`, 317 tokens, 14 env hits — keywords: `sustainable`×8, `energy`×3, `environmental`×2, `sustainability`×1
5. [https://iberiscapital.com/growth-and-buyout](https://iberiscapital.com/growth-and-buyout) — `en`, 1,007 tokens, 12 env hits — keywords: `energy`×6, `sustainable`×3, `natural`×2, `waste`×1
6. [https://iberiscapital.com/team?lang=en](https://iberiscapital.com/team?lang=en) — `en`, 935 tokens, 0 env hits
7. [https://iberiscapital.com/greentechii-fund](https://iberiscapital.com/greentechii-fund) — `en`, 377 tokens, 6 env hits — keywords: `sustainable`×4, `environmental`×1, `sustainability`×1
8. [https://iberiscapital.com/greytech-iii](https://iberiscapital.com/greytech-iii) — `en`, 331 tokens, 0 env hits
9. [https://iberiscapital.com/team](https://iberiscapital.com/team) — `en`, 935 tokens, 0 env hits
10. [https://iberiscapital.com/yielding-investments](https://iberiscapital.com/yielding-investments) — `en`, 131 tokens, 0 env hits
11. [https://iberiscapital.com/venture-capital](https://iberiscapital.com/venture-capital) — `en`, 3,651 tokens, 13 env hits — keywords: `environments`×4, `energy`×2, `natural`×2, `carbon`×2, `sustainability`×2, `water`×1
12. [https://iberiscapital.com/mid-market](https://iberiscapital.com/mid-market) — `?`, 0 tokens, 0 env hits
13. [https://iberiscapital.com/greytech-co-investment-fund](https://iberiscapital.com/greytech-co-investment-fund) — `en`, 334 tokens, 0 env hits
14. [https://iberiscapital.com/portugal-golden-visa-funds](https://iberiscapital.com/portugal-golden-visa-funds) — `en`, 799 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 17
- `energy` × 11
- `sustainability` × 4
- `natural` × 4
- `environments` × 4
- `environmental` × 3
- `carbon` × 2
- `environment` × 1
- `waste` × 1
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
