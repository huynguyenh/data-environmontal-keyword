# Word Count Report: https://www.whitepapercapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 2,922
- **env_word_count:** 14
- **env_orientation_raw:** 0.48%

## Sources cited (pages crawled)

1. [https://whitepapercapital.com/](https://whitepapercapital.com/) — `en`, 106 tokens, 0 env hits
2. [https://whitepapercapital.com/about](https://whitepapercapital.com/about) — `en`, 62 tokens, 1 env hits — keywords: `environmental`×1
3. [https://whitepapercapital.com/portfolio](https://whitepapercapital.com/portfolio) — `en`, 1,577 tokens, 9 env hits — keywords: `environment`×4, `water`×2, `natural`×1, `waterproof`×1, `preserving`×1
4. [https://whitepapercapital.com/storage](https://whitepapercapital.com/storage) — `en`, 64 tokens, 0 env hits
5. [https://whitepapercapital.com/portfolio/center-for-humane-technology](https://whitepapercapital.com/portfolio/center-for-humane-technology) — `en`, 101 tokens, 1 env hits — keywords: `environment`×1
6. [https://whitepapercapital.com/portfolio/polkadot](https://whitepapercapital.com/portfolio/polkadot) — `en`, 160 tokens, 0 env hits
7. [https://whitepapercapital.com/portfolio/bitcoin-suisse](https://whitepapercapital.com/portfolio/bitcoin-suisse) — `en`, 103 tokens, 0 env hits
8. [https://whitepapercapital.com/portfolio/near](https://whitepapercapital.com/portfolio/near) — `en`, 154 tokens, 0 env hits
9. [https://whitepapercapital.com/portfolio/mintlayer](https://whitepapercapital.com/portfolio/mintlayer) — `en`, 152 tokens, 0 env hits
10. [https://whitepapercapital.com/portfolio/superworld](https://whitepapercapital.com/portfolio/superworld) — `en`, 72 tokens, 0 env hits
11. [https://whitepapercapital.com/portfolio/charity-water](https://whitepapercapital.com/portfolio/charity-water) — `en`, 42 tokens, 3 env hits — keywords: `water`×3
12. [https://whitepapercapital.com/portfolio/childs-dream](https://whitepapercapital.com/portfolio/childs-dream) — `en`, 81 tokens, 0 env hits
13. [https://whitepapercapital.com/portfolio/coinburp](https://whitepapercapital.com/portfolio/coinburp) — `en`, 57 tokens, 0 env hits
14. [https://whitepapercapital.com/portfolio/verida](https://whitepapercapital.com/portfolio/verida) — `en`, 83 tokens, 0 env hits
15. [https://whitepapercapital.com/portfolio/alephium](https://whitepapercapital.com/portfolio/alephium) — `en`, 108 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 5
- `water` × 5
- `environmental` × 1
- `natural` × 1
- `waterproof` × 1
- `preserving` × 1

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
