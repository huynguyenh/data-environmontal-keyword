# Word Count Report: https://corporate.saisoncard.co.jp/en

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** mixed
- **languages_available:** ja (primary: `ja`)
- **translated:** 0
- **total_word_count:** 5,720
- **env_word_count:** 11
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `ja` → [https://corporate.saisoncard.co.jp/en](https://corporate.saisoncard.co.jp/en)

## Sources cited (pages crawled)

1. [https://corporate.saisoncard.co.jp/en](https://corporate.saisoncard.co.jp/en) — `en`, 174 tokens, 3 env hits — keywords: `sustainability`×2, `sustainable`×1
2. [https://corporate.saisoncard.co.jp/en/company/about_cs](https://corporate.saisoncard.co.jp/en/company/about_cs) — `en`, 130 tokens, 0 env hits
3. [https://corporate.saisoncard.co.jp/en/sustainability](https://corporate.saisoncard.co.jp/en/sustainability) — `en`, 76 tokens, 8 env hits — keywords: `sustainability`×5, `sustainable`×1, `environment`×1, `environmental`×1
4. [https://corporate.saisoncard.co.jp/sustainability](https://corporate.saisoncard.co.jp/sustainability) — `pt`, 106 tokens, 0 env hits
5. [https://corporate.saisoncard.co.jp/sustainability/diversity](https://corporate.saisoncard.co.jp/sustainability/diversity) — `pt`, 119 tokens, 0 env hits
6. [https://corporate.saisoncard.co.jp/sustainability/diversity/health](https://corporate.saisoncard.co.jp/sustainability/diversity/health) — `pt`, 895 tokens, 0 env hits
7. [https://corporate.saisoncard.co.jp/sustainability/diversity/gender](https://corporate.saisoncard.co.jp/sustainability/diversity/gender) — `pt`, 1,159 tokens, 0 env hits
8. [https://corporate.saisoncard.co.jp/company/about_cs](https://corporate.saisoncard.co.jp/company/about_cs) — `pt`, 205 tokens, 0 env hits
9. [https://corporate.saisoncard.co.jp/sustainability/diversity/education](https://corporate.saisoncard.co.jp/sustainability/diversity/education) — `pt`, 549 tokens, 0 env hits
10. [https://corporate.saisoncard.co.jp/sustainability/topmessage](https://corporate.saisoncard.co.jp/sustainability/topmessage) — `pt`, 492 tokens, 0 env hits
11. [https://corporate.saisoncard.co.jp/sustainability/diversity/csr](https://corporate.saisoncard.co.jp/sustainability/diversity/csr) — `en`, 2 tokens, 0 env hits
12. [https://corporate.saisoncard.co.jp/sustainability/diversity/governance](https://corporate.saisoncard.co.jp/sustainability/diversity/governance) — `en`, 2 tokens, 0 env hits
13. [https://corporate.saisoncard.co.jp/sustainability/esg2](https://corporate.saisoncard.co.jp/sustainability/esg2) — `pt`, 148 tokens, 0 env hits
14. [https://corporate.saisoncard.co.jp/sustainability/esg](https://corporate.saisoncard.co.jp/sustainability/esg) — `pt`, 1,661 tokens, 0 env hits
15. [https://corporate.saisoncard.co.jp/sustainability/diversity/environment](https://corporate.saisoncard.co.jp/sustainability/diversity/environment) — `en`, 2 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 7
- `sustainable` × 2
- `environment` × 1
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
