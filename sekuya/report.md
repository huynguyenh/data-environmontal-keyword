# Word Count Report: https://sekuya.io

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 15,021
- **env_word_count:** 27
- **env_orientation_raw:** 0.18%

## Multi-language alternates declared by site

- `en` → [https://sekuya.io/](https://sekuya.io/)

## Sources cited (pages crawled)

1. [https://sekuya.io/](https://sekuya.io/) — `en`, 222 tokens, 0 env hits
2. [https://sekuya.io/about-us](https://sekuya.io/about-us) — `en`, 525 tokens, 1 env hits — keywords: `energy`×1
3. [https://sekuya.io/speed-society](https://sekuya.io/speed-society) — `en`, 54 tokens, 0 env hits
4. [https://sekuya.io/indonesia-legend](https://sekuya.io/indonesia-legend) — `en`, 329 tokens, 0 env hits
5. [https://sekuya.io/work-with-us](https://sekuya.io/work-with-us) — `en`, 207 tokens, 1 env hits — keywords: `environment`×1
6. [https://sekuya.io/web3-racing-legend](https://sekuya.io/web3-racing-legend) — `en`, 191 tokens, 0 env hits
7. [https://sekuya.io/news](https://sekuya.io/news) — `en`, 30 tokens, 0 env hits
8. [https://sekuya.io/skya](https://sekuya.io/skya) — `en`, 661 tokens, 1 env hits — keywords: `sustainable`×1
9. [https://sekuya.io/ecosystem](https://sekuya.io/ecosystem) — `en`, 11,907 tokens, 22 env hits — keywords: `environment`×9, `sustainable`×4, `carbon`×2, `sustainability`×2, `natural`×1, `preservation`×1, `environmental`×1, `waste`×1, `energy-efficient`×1
10. [https://sekuya.io/music](https://sekuya.io/music) — `en`, 62 tokens, 1 env hits — keywords: `energy`×1
11. [https://sekuya.io/racing](https://sekuya.io/racing) — `en`, 254 tokens, 0 env hits
12. [https://sekuya.io/generation](https://sekuya.io/generation) — `en`, 60 tokens, 0 env hits
13. [https://sekuya.io/saga](https://sekuya.io/saga) — `tl`, 1 tokens, 0 env hits
14. [https://sekuya.io/news/tale-x-sign-mou-with-mobile-legends](https://sekuya.io/news/tale-x-sign-mou-with-mobile-legends) — `en`, 518 tokens, 1 env hits — keywords: `sustainable`×1
15. [https://sekuya.io/cdn-cgi/l/email-protection](https://sekuya.io/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 10
- `sustainable` × 6
- `energy` × 2
- `carbon` × 2
- `sustainability` × 2
- `natural` × 1
- `preservation` × 1
- `environmental` × 1
- `waste` × 1
- `energy-efficient` × 1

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
