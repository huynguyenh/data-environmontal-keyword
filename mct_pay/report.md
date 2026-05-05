# Word Count Report: https://www.mctpay.sg

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,195
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://mctpay.sg/](https://mctpay.sg/)

## Sources cited (pages crawled)

1. [https://mctpay.sg/](https://mctpay.sg/) — `en`, 781 tokens, 0 env hits
2. [https://mctpay.sg/customer-services](https://mctpay.sg/customer-services) — `en`, 856 tokens, 0 env hits
3. [https://mctpay.sg/company-profile](https://mctpay.sg/company-profile) — `en`, 496 tokens, 0 env hits
4. [https://mctpay.sg/mct-pay](https://mctpay.sg/mct-pay) — `en`, 925 tokens, 0 env hits
5. [https://mctpay.sg/compliance-and-aml](https://mctpay.sg/compliance-and-aml) — `en`, 544 tokens, 0 env hits
6. [https://mctpay.sg/important-advisory-scam-involving-fake-tradingview-youtube-channel](https://mctpay.sg/important-advisory-scam-involving-fake-tradingview-youtube-channel) — `en`, 433 tokens, 0 env hits
7. [https://mctpay.sg/notice-suspending-settlement-during-the-2025-spring-festival-holiday-%e5%85%b3%e4%ba%8e2025%e6%98%a5%e8%8a%82%e6%9c%9f%e9%97%b4%e6%9a%82%e5%81%9c%e7%bb%93%e7%ae%97%e7%9a%84%e9%80%9a%e7%9f%a5](https://mctpay.sg/notice-suspending-settlement-during-the-2025-spring-festival-holiday-%e5%85%b3%e4%ba%8e2025%e6%98%a5%e8%8a%82%e6%9c%9f%e9%97%b4%e6%9a%82%e5%81%9c%e7%bb%93%e7%ae%97%e7%9a%84%e9%80%9a%e7%9f%a5) — `en`, 314 tokens, 0 env hits
8. [https://mctpay.sg/notification](https://mctpay.sg/notification) — `en`, 284 tokens, 0 env hits
9. [https://mctpay.sg/suspending-settlement-during-may-day-holiday](https://mctpay.sg/suspending-settlement-during-may-day-holiday) — `en`, 303 tokens, 0 env hits
10. [https://mctpay.sg/Anti-Bribery-Corruption-Policy](https://mctpay.sg/Anti-Bribery-Corruption-Policy) — `en`, 669 tokens, 0 env hits
11. [https://mctpay.sg/whistle-blower-policy](https://mctpay.sg/whistle-blower-policy) — `en`, 695 tokens, 0 env hits
12. [https://mctpay.sg/remit](https://mctpay.sg/remit) — `en`, 522 tokens, 0 env hits
13. [https://mctpay.sg/alipay-payment-services](https://mctpay.sg/alipay-payment-services) — `en`, 744 tokens, 0 env hits
14. [https://mctpay.sg/wechat-payment-services](https://mctpay.sg/wechat-payment-services) — `en`, 818 tokens, 0 env hits
15. [https://mctpay.sg/union-pay-services](https://mctpay.sg/union-pay-services) — `en`, 811 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

_No environmental keywords detected._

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
