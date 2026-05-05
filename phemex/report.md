# Word Count Report: https://www.phemex.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,549
- **env_word_count:** 3
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://phemex.com:443/](https://phemex.com:443/)

## Sources cited (pages crawled)

1. [https://phemex.com:443/](https://phemex.com:443/) — `en`, 786 tokens, 2 env hits — keywords: `environment`×2
2. [https://phemex.com:443/tradfi](https://phemex.com:443/tradfi) — `en`, 197 tokens, 0 env hits
3. [https://phemex.com:443/rewards-hub](https://phemex.com:443/rewards-hub) — `en`, 55 tokens, 0 env hits
4. [https://phemex.com:443/earn-crypto/onchain-earn](https://phemex.com:443/earn-crypto/onchain-earn) — `en`, 321 tokens, 0 env hits
5. [https://phemex.com:443/institutional-clients](https://phemex.com:443/institutional-clients) — `en`, 360 tokens, 0 env hits
6. [https://phemex.com:443/events/futures](https://phemex.com:443/events/futures) — `en`, 128 tokens, 0 env hits
7. [https://phemex.com:443/vip](https://phemex.com:443/vip) — `en`, 414 tokens, 1 env hits — keywords: `preserved`×1
8. [https://phemex.com:443/broker](https://phemex.com:443/broker) — `en`, 176 tokens, 0 env hits
9. [https://phemex.com:443/affiliate-program](https://phemex.com:443/affiliate-program) — `en`, 468 tokens, 0 env hits
10. [https://phemex.com:443/futures/XAU-USDT](https://phemex.com:443/futures/XAU-USDT) — `en`, 9 tokens, 0 env hits
11. [https://phemex.com:443/earn-crypto](https://phemex.com:443/earn-crypto) — `en`, 89 tokens, 0 env hits
12. [https://phemex.com:443/earn-crypto/savings](https://phemex.com:443/earn-crypto/savings) — `en`, 277 tokens, 0 env hits
13. [https://phemex.com:443/home-api](https://phemex.com:443/home-api) — `en`, 338 tokens, 0 env hits
14. [https://phemex.com:443/vip-portal](https://phemex.com:443/vip-portal) — `en`, 52 tokens, 0 env hits
15. [https://phemex.com:443/help-center/tradfi-futures](https://phemex.com:443/help-center/tradfi-futures) — `en`, 879 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 2
- `preserved` × 1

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
