# Word Count Report: https://www.bullperks.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,469
- **env_word_count:** 13
- **env_orientation_raw:** 0.17%

## Multi-language alternates declared by site

- `en` → [https://bullperks.com/](https://bullperks.com/)

## Sources cited (pages crawled)

1. [https://bullperks.com/](https://bullperks.com/) — `en`, 599 tokens, 0 env hits
2. [https://bullperks.com/about-bullperks](https://bullperks.com/about-bullperks) — `en`, 1,163 tokens, 2 env hits — keywords: `environments`×2
3. [https://bullperks.com/smart-contract-audits](https://bullperks.com/smart-contract-audits) — `en`, 25 tokens, 0 env hits
4. [https://bullperks.com/decentralizedventure-capital](https://bullperks.com/decentralizedventure-capital) — `en`, 27 tokens, 0 env hits
5. [https://bullperks.com/bullperks-ido-application-form](https://bullperks.com/bullperks-ido-application-form) — `en`, 62 tokens, 0 env hits
6. [https://bullperks.com/swap-bridge](https://bullperks.com/swap-bridge) — `en`, 210 tokens, 0 env hits
7. [https://bullperks.com/blog](https://bullperks.com/blog) — `en`, 214 tokens, 0 env hits
8. [https://bullperks.com/project/radardrop](https://bullperks.com/project/radardrop) — `en`, 1,435 tokens, 2 env hits — keywords: `environments`×1, `sustainability`×1
9. [https://bullperks.com/project/nitrodome](https://bullperks.com/project/nitrodome) — `en`, 1,125 tokens, 6 env hits — keywords: `sustainable`×4, `preserves`×1, `environment`×1
10. [https://bullperks.com/how-to-get-started-with-bullperks](https://bullperks.com/how-to-get-started-with-bullperks) — `en`, 977 tokens, 0 env hits
11. [https://bullperks.com/incubation](https://bullperks.com/incubation) — `en`, 270 tokens, 1 env hits — keywords: `environment`×1
12. [https://bullperks.com/project/pix-fun](https://bullperks.com/project/pix-fun) — `en`, 941 tokens, 2 env hits — keywords: `environment`×2
13. [https://bullperks.com/projects](https://bullperks.com/projects) — `en`, 137 tokens, 0 env hits
14. [https://bullperks.com/tokenomics](https://bullperks.com/tokenomics) — `en`, 213 tokens, 0 env hits
15. [https://bullperks.com/branding](https://bullperks.com/branding) — `en`, 71 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 4
- `environment` × 4
- `environments` × 3
- `sustainability` × 1
- `preserves` × 1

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
