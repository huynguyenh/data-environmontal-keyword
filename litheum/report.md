# Word Count Report: https://www.litheum.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 11
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 4,482
- **env_word_count:** 3
- **env_orientation_raw:** 0.07%

## Sources cited (pages crawled)

1. [https://litheum.com/](https://litheum.com/) — `en`, 580 tokens, 0 env hits
2. [https://litheum.com/company/about-us](https://litheum.com/company/about-us) — `en`, 216 tokens, 0 env hits
3. [https://litheum.com/company/company/about-us](https://litheum.com/company/company/about-us) — `?`, 0 tokens, 0 env hits
4. [https://litheum.com/technology/runners](https://litheum.com/technology/runners) — `en`, 419 tokens, 0 env hits
5. [https://litheum.com/technology/company/about-us](https://litheum.com/technology/company/about-us) — `?`, 0 tokens, 0 env hits
6. [https://litheum.com/technology/true-decentralization](https://litheum.com/technology/true-decentralization) — `en`, 1,184 tokens, 0 env hits
7. [https://litheum.com/technology/ai-platform](https://litheum.com/technology/ai-platform) — `en`, 398 tokens, 1 env hits — keywords: `environmental`×1
8. [https://litheum.com/technology/proof-of-performance](https://litheum.com/technology/proof-of-performance) — `en`, 356 tokens, 0 env hits
9. [https://litheum.com/technology/dapps](https://litheum.com/technology/dapps) — `en`, 724 tokens, 0 env hits
10. [https://litheum.com/community/roadmap](https://litheum.com/community/roadmap) — `en`, 72 tokens, 0 env hits
11. [https://litheum.com/community/company/about-us](https://litheum.com/community/company/about-us) — `?`, 0 tokens, 0 env hits
12. [https://litheum.com/roadmap](https://litheum.com/roadmap) — `?`, 0 tokens, 0 env hits
13. [https://litheum.com/community/lucky-hash](https://litheum.com/community/lucky-hash) — `en`, 370 tokens, 2 env hits — keywords: `waste`×2
14. [https://litheum.com/community/tokenomics](https://litheum.com/community/tokenomics) — `en`, 72 tokens, 0 env hits
15. [https://litheum.com/builders-program-account](https://litheum.com/builders-program-account) — `en`, 91 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waste` × 2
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
