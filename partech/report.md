# Word Count Report: https://www.partechpartners.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,881
- **env_word_count:** 105
- **env_orientation_raw:** 1.33%

## Multi-language alternates declared by site

- `en` → [https://partechpartners.com/](https://partechpartners.com/)

## Sources cited (pages crawled)

1. [https://partechpartners.com/](https://partechpartners.com/) — `en`, 317 tokens, 2 env hits — keywords: `sustainability`×2
2. [https://partechpartners.com/sustainability](https://partechpartners.com/sustainability) — `en`, 360 tokens, 14 env hits — keywords: `sustainability`×10, `sustainable`×2, `environmental`×1, `climate`×1
3. [https://partechpartners.com/sustainability/sustainability-report-2024](https://partechpartners.com/sustainability/sustainability-report-2024) — `en`, 706 tokens, 21 env hits — keywords: `sustainability`×12, `sustainable`×5, `environmental`×3, `carbon`×1
4. [https://partechpartners.com/sustainability/sustainability-report-2025](https://partechpartners.com/sustainability/sustainability-report-2025) — `en`, 465 tokens, 11 env hits — keywords: `sustainability`×8, `sustainable`×1, `environmental`×1, `carbon`×1
5. [https://partechpartners.com/funds](https://partechpartners.com/funds) — `en`, 951 tokens, 3 env hits — keywords: `environmental`×2, `sustainability`×1
6. [https://partechpartners.com/companies?filter=%7B%22Fund%22%3A%22impact%22%7D](https://partechpartners.com/companies?filter=%7B%22Fund%22%3A%22impact%22%7D) — `en`, 1,205 tokens, 12 env hits — keywords: `energy`×6, `sustainable`×2, `sustainability`×2, `environments`×1, `climate`×1
7. [https://partechpartners.com/sfdr](https://partechpartners.com/sfdr) — `en`, 169 tokens, 6 env hits — keywords: `sustainable`×3, `sustainability`×2, `environmental`×1
8. [https://partechpartners.com/sfdr/partech-impact-fund](https://partechpartners.com/sfdr/partech-impact-fund) — `en`, 30 tokens, 1 env hits — keywords: `sustainability`×1
9. [https://partechpartners.com/regulatory-disclosure](https://partechpartners.com/regulatory-disclosure) — `fr`, 1,097 tokens, 3 env hits — keywords: `sustainability`×3
10. [https://partechpartners.com/en/sustainability](https://partechpartners.com/en/sustainability) — `en`, 360 tokens, 14 env hits — keywords: `sustainability`×10, `sustainable`×2, `environmental`×1, `climate`×1
11. [https://partechpartners.com/companies](https://partechpartners.com/companies) — `en`, 1,205 tokens, 12 env hits — keywords: `energy`×6, `sustainable`×2, `sustainability`×2, `environments`×1, `climate`×1
12. [https://partechpartners.com/news?category=press](https://partechpartners.com/news?category=press) — `en`, 498 tokens, 1 env hits — keywords: `sustainability`×1
13. [https://partechpartners.com/sitemap](https://partechpartners.com/sitemap) — `en`, 42 tokens, 2 env hits — keywords: `sustainability`×2
14. [https://partechpartners.com/the-outlier](https://partechpartners.com/the-outlier) — `en`, 235 tokens, 1 env hits — keywords: `sustainable`×1
15. [https://partechpartners.com/story](https://partechpartners.com/story) — `en`, 241 tokens, 2 env hits — keywords: `sustainability`×2

## Env-word breakdown (matched, in original language)

- `sustainability` × 58
- `sustainable` × 18
- `energy` × 12
- `environmental` × 9
- `climate` × 4
- `carbon` × 2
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
