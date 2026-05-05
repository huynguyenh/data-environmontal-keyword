# Word Count Report: https://www.digitalx.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,172
- **env_word_count:** 4
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://digitalx.com/](https://digitalx.com/)

## Sources cited (pages crawled)

1. [https://digitalx.com/](https://digitalx.com/) — `en`, 382 tokens, 0 env hits
2. [https://digitalx.com/the-transformational-impact-a-spot-bitcoin-etf-will-have-on-the-asset-class](https://digitalx.com/the-transformational-impact-a-spot-bitcoin-etf-will-have-on-the-asset-class) — `en`, 717 tokens, 0 env hits
3. [https://digitalx.com/bitcoin-treasury](https://digitalx.com/bitcoin-treasury) — `en`, 211 tokens, 0 env hits
4. [https://digitalx.com/bitcoin-etf](https://digitalx.com/bitcoin-etf) — `en`, 1,800 tokens, 1 env hits — keywords: `environment`×1
5. [https://digitalx.com/team](https://digitalx.com/team) — `en`, 164 tokens, 0 env hits
6. [https://digitalx.com/trading](https://digitalx.com/trading) — `en`, 212 tokens, 0 env hits
7. [https://digitalx.com/investor-centre](https://digitalx.com/investor-centre) — `en`, 1,700 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://digitalx.com/simple-issuance-and-transfer-of-company-shares-using-daml-smart-contracts](https://digitalx.com/simple-issuance-and-transfer-of-company-shares-using-daml-smart-contracts) — `en`, 51 tokens, 0 env hits
9. [https://digitalx.com/what-is-blockchain-technology](https://digitalx.com/what-is-blockchain-technology) — `en`, 822 tokens, 2 env hits — keywords: `energy`×1, `environmental`×1
10. [https://digitalx.com/digitalx-and-the-vision-for-a-democratized-financial-ecosystem](https://digitalx.com/digitalx-and-the-vision-for-a-democratized-financial-ecosystem) — `en`, 227 tokens, 0 env hits
11. [https://digitalx.com/digitalx-flags-1-64m-ma-deal-tied-to-its-regtech-platform-for-director-trades](https://digitalx.com/digitalx-flags-1-64m-ma-deal-tied-to-its-regtech-platform-for-director-trades) — `en`, 60 tokens, 0 env hits
12. [https://digitalx.com/asx-listed-client-companies-will-be-able-to-access-the-sell-my-shares-service-through-the-automic-investor-portal-pic-via-getty-images-digitalx-partners-with-automic-for-sell-my-shares-service](https://digitalx.com/asx-listed-client-companies-will-be-able-to-access-the-sell-my-shares-service-through-the-automic-investor-portal-pic-via-getty-images-digitalx-partners-with-automic-for-sell-my-shares-service) — `en`, 377 tokens, 0 env hits
13. [https://digitalx.com/company](https://digitalx.com/company) — `en`, 382 tokens, 0 env hits
14. [https://digitalx.com/digitalx-weekly-crypto-update-market-trends-and-analysis-42](https://digitalx.com/digitalx-weekly-crypto-update-market-trends-and-analysis-42) — `en`, 38 tokens, 0 env hits
15. [https://digitalx.com/digitalx-monthly-crypto-update-march-2025](https://digitalx.com/digitalx-monthly-crypto-update-march-2025) — `en`, 29 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 1
- `sustainable` × 1
- `energy` × 1
- `environmental` × 1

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
