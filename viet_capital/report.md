# Word Count Report: https://www.vietcapital.com.vn

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** vi
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 14,391
- **env_word_count:** 33
- **env_orientation_raw:** 0.23%

## Multi-language alternates declared by site

- `en` → [https://vietcapital.com.vn/](https://vietcapital.com.vn/)

## Sources cited (pages crawled)

1. [https://vietcapital.com.vn/](https://vietcapital.com.vn/) — `vi`, 414 tokens, 1 env hits — keywords: `bền vững`×1
2. [https://vietcapital.com.vn/about-us](https://vietcapital.com.vn/about-us) — `vi`, 2,031 tokens, 10 env hits — keywords: `nước`×5, `môi trường`×2, `bền vững`×2, `bảo vệ`×1
3. [https://vietcapital.com.vn/about-us?locale=en](https://vietcapital.com.vn/about-us?locale=en) — `en`, 2,485 tokens, 2 env hits — keywords: `environment`×1, `sustainable`×1
4. [https://vietcapital.com.vn/about-us?locale=vi](https://vietcapital.com.vn/about-us?locale=vi) — `vi`, 2,031 tokens, 10 env hits — keywords: `nước`×5, `môi trường`×2, `bền vững`×2, `bảo vệ`×1
5. [https://vietcapital.com.vn/customers/sign_in](https://vietcapital.com.vn/customers/sign_in) — `vi`, 152 tokens, 0 env hits
6. [https://vietcapital.com.vn/risk-statement](https://vietcapital.com.vn/risk-statement) — `vi`, 192 tokens, 0 env hits
7. [https://vietcapital.com.vn/purchase_orders/transactions/buy](https://vietcapital.com.vn/purchase_orders/transactions/buy) — `vi`, 152 tokens, 0 env hits
8. [https://vietcapital.com.vn/cdn-cgi/l/email-protection](https://vietcapital.com.vn/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
9. [https://vietcapital.com.vn/reports](https://vietcapital.com.vn/reports) — `vi`, 3,383 tokens, 0 env hits
10. [https://vietcapital.com.vn/funds/vietcap_fund](https://vietcapital.com.vn/funds/vietcap_fund) — `vi`, 998 tokens, 4 env hits — keywords: `nước`×3, `bền vững`×1
11. [https://vietcapital.com.vn/funds/healthcare](https://vietcapital.com.vn/funds/healthcare) — `vi`, 906 tokens, 3 env hits — keywords: `môi trường`×1, `bền vững`×1, `nước`×1
12. [https://vietcapital.com.vn/funds/private_wealth](https://vietcapital.com.vn/funds/private_wealth) — `vi`, 441 tokens, 1 env hits — keywords: `nước`×1
13. [https://vietcapital.com.vn/customer_surveys/new](https://vietcapital.com.vn/customer_surveys/new) — `vi`, 147 tokens, 0 env hits
14. [https://vietcapital.com.vn/funds/vcamdf](https://vietcapital.com.vn/funds/vcamdf) — `vi`, 801 tokens, 2 env hits — keywords: `nước`×2
15. [https://vietcapital.com.vn/what-news](https://vietcapital.com.vn/what-news) — `vi`, 258 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `nước` × 17
- `bền vững` × 7
- `môi trường` × 5
- `bảo vệ` × 2
- `environment` × 1
- `sustainable` × 1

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
