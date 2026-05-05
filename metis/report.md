# Word Count Report: https://www.metis.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 44,078
- **env_word_count:** 32
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://metis.io/](https://metis.io/)

## Sources cited (pages crawled)

1. [https://metis.io/](https://metis.io/) — `en`, 763 tokens, 0 env hits
2. [https://metis.io/platform](https://metis.io/platform) — `en`, 224 tokens, 0 env hits
3. [https://metis.io/company](https://metis.io/company) — `en`, 370 tokens, 0 env hits
4. [https://metis.io/ceg](https://metis.io/ceg) — `en`, 579 tokens, 0 env hits
5. [https://metis.io/ecosystem?type=DEX](https://metis.io/ecosystem?type=DEX) — `en`, 5,157 tokens, 4 env hits — keywords: `sustainable`×2, `environment`×2
6. [https://metis.io/ecosystem?type=Wallet](https://metis.io/ecosystem?type=Wallet) — `en`, 5,157 tokens, 4 env hits — keywords: `sustainable`×2, `environment`×2
7. [https://metis.io/ecosystem?type=SocialFi](https://metis.io/ecosystem?type=SocialFi) — `en`, 5,157 tokens, 4 env hits — keywords: `sustainable`×2, `environment`×2
8. [https://metis.io/ecosystem?type=GameFi](https://metis.io/ecosystem?type=GameFi) — `en`, 5,157 tokens, 4 env hits — keywords: `sustainable`×2, `environment`×2
9. [https://metis.io/ecosystem?type=Bridge](https://metis.io/ecosystem?type=Bridge) — `en`, 5,157 tokens, 4 env hits — keywords: `sustainable`×2, `environment`×2
10. [https://metis.io/ecosystem?type=Metaverse](https://metis.io/ecosystem?type=Metaverse) — `en`, 5,157 tokens, 4 env hits — keywords: `sustainable`×2, `environment`×2
11. [https://metis.io/ecosystem?type=CEX](https://metis.io/ecosystem?type=CEX) — `en`, 5,157 tokens, 4 env hits — keywords: `sustainable`×2, `environment`×2
12. [https://metis.io/community](https://metis.io/community) — `en`, 197 tokens, 0 env hits
13. [https://metis.io/bridge](https://metis.io/bridge) — `en`, 594 tokens, 0 env hits
14. [https://metis.io/ecosystem](https://metis.io/ecosystem) — `en`, 5,157 tokens, 4 env hits — keywords: `sustainable`×2, `environment`×2
15. [https://metis.io/newsletter](https://metis.io/newsletter) — `en`, 95 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 16
- `environment` × 16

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
