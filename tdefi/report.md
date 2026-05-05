# Word Count Report: https://www.tde.fi

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,696
- **env_word_count:** 4
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://tde.fi/](https://tde.fi/)

## Sources cited (pages crawled)

1. [https://tde.fi/](https://tde.fi/) — `en`, 653 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://tde.fi/about](https://tde.fi/about) — `en`, 185 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://tde.fi/socialImpact](https://tde.fi/socialImpact) — `en`, 167 tokens, 0 env hits
4. [https://tde.fi/offerings/regulatory-and-compliance-advisory.html](https://tde.fi/offerings/regulatory-and-compliance-advisory.html) — `en`, 217 tokens, 0 env hits
5. [https://tde.fi/offerings/token-engineering.html](https://tde.fi/offerings/token-engineering.html) — `en`, 219 tokens, 0 env hits
6. [https://tde.fi/founder-resource/mentors](https://tde.fi/founder-resource/mentors) — `en`, 113 tokens, 0 env hits
7. [https://tde.fi/acceleration-program-with-DMCC-Cohort3.html](https://tde.fi/acceleration-program-with-DMCC-Cohort3.html) — `en`, 986 tokens, 0 env hits
8. [https://tde.fi/web3-acceleration-program-cohort1-report.html](https://tde.fi/web3-acceleration-program-cohort1-report.html) — `en`, 115 tokens, 0 env hits
9. [https://tde.fi/offerings/ecosystem-connect.html](https://tde.fi/offerings/ecosystem-connect.html) — `en`, 190 tokens, 0 env hits
10. [https://tde.fi/portfolio](https://tde.fi/portfolio) — `en`, 3,491 tokens, 1 env hits — keywords: `environments`×1
11. [https://tde.fi/offerings/marketing-and-branding-support.html](https://tde.fi/offerings/marketing-and-branding-support.html) — `en`, 221 tokens, 0 env hits
12. [https://tde.fi/founder-resource](https://tde.fi/founder-resource) — `en`, 258 tokens, 0 env hits
13. [https://tde.fi/brand-guidelines/index.html](https://tde.fi/brand-guidelines/index.html) — `en`, 479 tokens, 0 env hits
14. [https://tde.fi/project](https://tde.fi/project) — `en`, 3,157 tokens, 1 env hits — keywords: `environments`×1
15. [https://tde.fi/offerings/liquidity-and-token-market-management.html](https://tde.fi/offerings/liquidity-and-token-market-management.html) — `en`, 245 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2
- `environments` × 2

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
