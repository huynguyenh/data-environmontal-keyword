# Word Count Report: https://www.mynavi.jp

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ja
- **languages_available:** ja, en (primary: `ja`)
- **translated:** 0
- **total_word_count:** 569
- **env_word_count:** 6
- **env_orientation_raw:** 1.05%

## Multi-language alternates declared by site

- `ja` → [https://www.mynavi.jp/](https://www.mynavi.jp/)
- `en` → [https://www.mynavi.jp/eng/](https://www.mynavi.jp/eng/)

## Sources cited (pages crawled)

1. [https://mynavi.jp/](https://mynavi.jp/) — `ja`, 55 tokens, 1 env hits — keywords: `sustainability`×1
2. [https://mynavi.jp/sustainability/social](https://mynavi.jp/sustainability/social) — `ja`, 1 tokens, 0 env hits
3. [https://mynavi.jp/sustainability](https://mynavi.jp/sustainability) — `ja`, 11 tokens, 1 env hits — keywords: `sustainability`×1
4. [https://mynavi.jp/sustainability/management/policy-and-promotion-system](https://mynavi.jp/sustainability/management/policy-and-promotion-system) — `ja`, 8 tokens, 0 env hits
5. [https://mynavi.jp/sustainability/management/materiality](https://mynavi.jp/sustainability/management/materiality) — `ja`, 66 tokens, 0 env hits
6. [https://mynavi.jp/sustainability/governance](https://mynavi.jp/sustainability/governance) — `ja`, 1 tokens, 0 env hits
7. [https://mynavi.jp/sustainability/environment](https://mynavi.jp/sustainability/environment) — `ja`, 1 tokens, 1 env hits — keywords: `environment`×1
8. [https://mynavi.jp/sustainability/message](https://mynavi.jp/sustainability/message) — `ja`, 10 tokens, 1 env hits — keywords: `sustainability`×1
9. [https://mynavi.jp/sustainability/philanthropy](https://mynavi.jp/sustainability/philanthropy) — `ja`, 1 tokens, 0 env hits
10. [https://mynavi.jp/eng/sustainability/social](https://mynavi.jp/eng/sustainability/social) — `en`, 208 tokens, 2 env hits — keywords: `environment`×2
11. [https://mynavi.jp/sustainability/social/human-rights-policy](https://mynavi.jp/sustainability/social/human-rights-policy) — `ja`, 33 tokens, 0 env hits
12. [https://mynavi.jp/sustainability/social/human-capital](https://mynavi.jp/sustainability/social/human-capital) — `ja`, 16 tokens, 0 env hits
13. [https://mynavi.jp/sustainability/social/engagement](https://mynavi.jp/sustainability/social/engagement) — `ja`, 18 tokens, 0 env hits
14. [https://mynavi.jp/sustainability/social/health-management](https://mynavi.jp/sustainability/social/health-management) — `ja`, 55 tokens, 0 env hits
15. [https://mynavi.jp/sustainability/social/diversity](https://mynavi.jp/sustainability/social/diversity) — `ja`, 85 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 3
- `environment` × 3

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
