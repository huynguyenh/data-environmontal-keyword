# Word Count Report: https://www.slice.id

## Summary

- **crawl_status:** partial
- **pages_crawled:** 11
- **language_detected:** en
- **languages_available:** en, id (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,452
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://slice.id](https://slice.id)
- `id` → [https://slice.id/id/home](https://slice.id/id/home)

## Sources cited (pages crawled)

1. [https://slice.id/](https://slice.id/) — `en`, 385 tokens, 0 env hits
2. [https://slice.id/en/about-us](https://slice.id/en/about-us) — `en`, 235 tokens, 0 env hits
3. [https://slice.id/id/about-us](https://slice.id/id/about-us) — `id`, 427 tokens, 0 env hits
4. [https://slice.id/en/managed-service](https://slice.id/en/managed-service) — `en`, 323 tokens, 0 env hits
5. [https://slice.id/en/analytics](https://slice.id/en/analytics) — `?`, 0 tokens, 0 env hits
6. [https://slice.id/en/instagram-engagement-calculator](https://slice.id/en/instagram-engagement-calculator) — `en`, 877 tokens, 0 env hits
7. [https://slice.id/en/tiktok-engagement-calculator](https://slice.id/en/tiktok-engagement-calculator) — `en`, 844 tokens, 0 env hits
8. [https://slice.id/blog](https://slice.id/blog) — `id`, 988 tokens, 0 env hits
9. [https://slice.id/en/pricing-annually](https://slice.id/en/pricing-annually) — `?`, 0 tokens, 0 env hits
10. [https://slice.id/en/contracts](https://slice.id/en/contracts) — `en`, 312 tokens, 0 env hits
11. [https://slice.id/en/influencer-analytics](https://slice.id/en/influencer-analytics) — `en`, 334 tokens, 0 env hits
12. [https://slice.id/en/rate-card](https://slice.id/en/rate-card) — `?`, 0 tokens, 0 env hits
13. [https://slice.id/en/digital-wallet](https://slice.id/en/digital-wallet) — `?`, 0 tokens, 0 env hits
14. [https://slice.id/en/creator-discovery](https://slice.id/en/creator-discovery) — `en`, 354 tokens, 0 env hits
15. [https://slice.id/en/campaign-reporting](https://slice.id/en/campaign-reporting) — `en`, 373 tokens, 0 env hits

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
