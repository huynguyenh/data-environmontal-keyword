# Word Count Report: https://www.aquanow.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,757
- **env_word_count:** 35
- **env_orientation_raw:** 0.33%

## Multi-language alternates declared by site

- `en` → [https://aquanow.com/](https://aquanow.com/)

## Sources cited (pages crawled)

1. [https://aquanow.com/](https://aquanow.com/) — `en`, 414 tokens, 0 env hits
2. [https://aquanow.com/company/about](https://aquanow.com/company/about) — `en`, 308 tokens, 0 env hits
3. [https://aquanow.com/news-insights/crypto-and-esg-lets-make-a-splash](https://aquanow.com/news-insights/crypto-and-esg-lets-make-a-splash) — `en`, 2,130 tokens, 22 env hits — keywords: `environmental`×3, `emissions`×3, `sustainable`×3, `ecological`×2, `energy`×2, `externalities`×2, `sustainability`×1, `carbon`×1, `emitted`×1, `climate`×1, `environment`×1, `environmentally`×1, `natural`×1
4. [https://aquanow.com/news-insights/decoding-the-genius-act-the-impact-on-digital-finance](https://aquanow.com/news-insights/decoding-the-genius-act-the-impact-on-digital-finance) — `en`, 1,013 tokens, 3 env hits — keywords: `watershed`×1, `environments`×1, `preserving`×1
5. [https://aquanow.com/news-insights/digitaldives-lets-talk-about-n-f-ts](https://aquanow.com/news-insights/digitaldives-lets-talk-about-n-f-ts) — `en`, 1,985 tokens, 8 env hits — keywords: `environmental`×3, `energy`×2, `sustainability`×1, `eco-friendly`×1, `waters`×1
6. [https://aquanow.com/news-insights/how-should-investors-think-about-risk-and-return-in-digital-asset-markets](https://aquanow.com/news-insights/how-should-investors-think-about-risk-and-return-in-digital-asset-markets) — `en`, 219 tokens, 0 env hits
7. [https://aquanow.com/infrastructure/technology](https://aquanow.com/infrastructure/technology) — `en`, 358 tokens, 1 env hits — keywords: `environments`×1
8. [https://aquanow.com/products/hold](https://aquanow.com/products/hold) — `en`, 438 tokens, 0 env hits
9. [https://aquanow.com/products/pay](https://aquanow.com/products/pay) — `en`, 486 tokens, 0 env hits
10. [https://aquanow.com/products/trade](https://aquanow.com/products/trade) — `en`, 454 tokens, 0 env hits
11. [https://aquanow.com/products/send](https://aquanow.com/products/send) — `en`, 446 tokens, 0 env hits
12. [https://aquanow.com/company/news](https://aquanow.com/company/news) — `en`, 1,290 tokens, 0 env hits
13. [https://aquanow.com/aquanow-ventures](https://aquanow.com/aquanow-ventures) — `en`, 318 tokens, 0 env hits
14. [https://aquanow.com/developer](https://aquanow.com/developer) — `en`, 234 tokens, 1 env hits — keywords: `environment`×1
15. [https://aquanow.com/news-insights/emirates-nbd-enters-the-digital-asset-space-offering-crypto-on-the-liv-x-app](https://aquanow.com/news-insights/emirates-nbd-enters-the-digital-asset-space-offering-crypto-on-the-liv-x-app) — `en`, 664 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 6
- `energy` × 4
- `emissions` × 3
- `sustainable` × 3
- `sustainability` × 2
- `ecological` × 2
- `environment` × 2
- `externalities` × 2
- `environments` × 2
- `carbon` × 1
- `emitted` × 1
- `climate` × 1
- `environmentally` × 1
- `natural` × 1
- `watershed` × 1
- `preserving` × 1
- `eco-friendly` × 1
- `waters` × 1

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
