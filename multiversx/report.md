# Word Count Report: https://www.multiversx.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,577
- **env_word_count:** 39
- **env_orientation_raw:** 0.41%

## Multi-language alternates declared by site

- `en` → [https://multiversx.com/](https://multiversx.com/)

## Sources cited (pages crawled)

1. [https://multiversx.com/](https://multiversx.com/) — `en`, 619 tokens, 4 env hits — keywords: `sustainable`×2, `energy-efficient`×1, `sustainability`×1
2. [https://multiversx.com/about-egld](https://multiversx.com/about-egld) — `en`, 892 tokens, 9 env hits — keywords: `emissions`×3, `sustainable`×2, `carbon`×1, `preserve`×1, `energy`×1, `emission`×1
3. [https://multiversx.com/builders/tutorials/in-depth/environment-setup](https://multiversx.com/builders/tutorials/in-depth/environment-setup) — `en`, 778 tokens, 4 env hits — keywords: `environment`×4
4. [https://multiversx.com/builders/tutorials/in-depth/part-2-setup-your-development-environment](https://multiversx.com/builders/tutorials/in-depth/part-2-setup-your-development-environment) — `en`, 543 tokens, 5 env hits — keywords: `environment`×5
5. [https://multiversx.com/builders/tutorials/in-depth/part-3-configure-nestjs-environment-settings](https://multiversx.com/builders/tutorials/in-depth/part-3-configure-nestjs-environment-settings) — `en`, 566 tokens, 5 env hits — keywords: `environment`×5
6. [https://multiversx.com/builders/tutorials/in-depth/part-1-setup-your-development-environment](https://multiversx.com/builders/tutorials/in-depth/part-1-setup-your-development-environment) — `en`, 566 tokens, 5 env hits — keywords: `environment`×5
7. [https://multiversx.com/builders/tutorials/in-depth/part-1-setup-your-development-environment-2](https://multiversx.com/builders/tutorials/in-depth/part-1-setup-your-development-environment-2) — `en`, 595 tokens, 4 env hits — keywords: `environment`×4
8. [https://multiversx.com/ecosystem/service-providers](https://multiversx.com/ecosystem/service-providers) — `en`, 905 tokens, 0 env hits
9. [https://multiversx.com/ecosystem/projects](https://multiversx.com/ecosystem/projects) — `en`, 915 tokens, 2 env hits — keywords: `ecologically`×1, `sustainable`×1
10. [https://multiversx.com/ecosystem/partner/tokocrypto](https://multiversx.com/ecosystem/partner/tokocrypto) — `en`, 327 tokens, 0 env hits
11. [https://multiversx.com/ecosystem/partners](https://multiversx.com/ecosystem/partners) — `en`, 1,418 tokens, 1 env hits — keywords: `sustainable`×1
12. [https://multiversx.com/roadmap](https://multiversx.com/roadmap) — `en`, 80 tokens, 0 env hits
13. [https://multiversx.com/staking](https://multiversx.com/staking) — `en`, 431 tokens, 0 env hits
14. [https://multiversx.com/ecosystem/partner/copper-f30d6](https://multiversx.com/ecosystem/partner/copper-f30d6) — `en`, 269 tokens, 0 env hits
15. [https://multiversx.com/releases](https://multiversx.com/releases) — `en`, 673 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 23
- `sustainable` × 6
- `emissions` × 3
- `energy-efficient` × 1
- `sustainability` × 1
- `carbon` × 1
- `preserve` × 1
- `energy` × 1
- `emission` × 1
- `ecologically` × 1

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
