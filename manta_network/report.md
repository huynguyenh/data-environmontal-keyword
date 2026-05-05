# Word Count Report: https://www.manta.network

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,854
- **env_word_count:** 3
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://manta.network/](https://manta.network/)

## Sources cited (pages crawled)

1. [https://manta.network/](https://manta.network/) — `en`, 357 tokens, 0 env hits
2. [https://manta.network/about.html](https://manta.network/about.html) — `en`, 129 tokens, 0 env hits
3. [https://manta.network/ecosystem.html](https://manta.network/ecosystem.html) — `en`, 62 tokens, 0 env hits
4. [https://manta.network/atlantic-migration-faq.html](https://manta.network/atlantic-migration-faq.html) — `en`, 1,790 tokens, 3 env hits — keywords: `preserve`×2, `preserved`×1
5. [https://manta.network/build.html](https://manta.network/build.html) — `en`, 318 tokens, 0 env hits
6. [https://manta.network/community.html](https://manta.network/community.html) — `en`, 588 tokens, 0 env hits
7. [https://manta.network/networks.html](https://manta.network/networks.html) — `en`, 135 tokens, 0 env hits
8. [https://manta.network/wallet-privacy-policy.html](https://manta.network/wallet-privacy-policy.html) — `en`, 1,459 tokens, 0 env hits
9. [https://manta.network/components/ad-banner.html](https://manta.network/components/ad-banner.html) — `en`, 16 tokens, 0 env hits
10. [https://manta.network/components/common-head.html](https://manta.network/components/common-head.html) — `unknown`, 0 tokens, 0 env hits
11. [https://manta.network/components/footer.html](https://manta.network/components/footer.html) — `unknown`, 0 tokens, 0 env hits
12. [https://manta.network/components/header-desktop.html](https://manta.network/components/header-desktop.html) — `unknown`, 0 tokens, 0 env hits
13. [https://manta.network/components/header-mobile.html](https://manta.network/components/header-mobile.html) — `unknown`, 0 tokens, 0 env hits
14. [https://manta.network/components/header.html](https://manta.network/components/header.html) — `unknown`, 0 tokens, 0 env hits
15. [https://manta.network/components/scripts/common.html](https://manta.network/components/scripts/common.html) — `unknown`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preserve` × 2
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
