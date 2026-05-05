# Word Count Report: https://info.basedvc.fund

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,583
- **env_word_count:** 1
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://info.basedvc.fund/](https://info.basedvc.fund/)

## Sources cited (pages crawled)

1. [https://info.basedvc.fund/](https://info.basedvc.fund/) — `en`, 172 tokens, 0 env hits
2. [https://info.basedvc.fund/overview/about-basedvc](https://info.basedvc.fund/overview/about-basedvc) — `en`, 237 tokens, 0 env hits
3. [https://info.basedvc.fund/overview/roles-and-responsibilities](https://info.basedvc.fund/overview/roles-and-responsibilities) — `en`, 511 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://info.basedvc.fund/overview/the-investment-process](https://info.basedvc.fund/overview/the-investment-process) — `en`, 266 tokens, 0 env hits
5. [https://info.basedvc.fund/overview/how-to-join](https://info.basedvc.fund/overview/how-to-join) — `en`, 285 tokens, 0 env hits
6. [https://info.basedvc.fund/overview/managing-your-investments](https://info.basedvc.fund/overview/managing-your-investments) — `en`, 365 tokens, 0 env hits
7. [https://info.basedvc.fund/overview/investor-portal](https://info.basedvc.fund/overview/investor-portal) — `en`, 215 tokens, 0 env hits
8. [https://info.basedvc.fund/overview/upgrades](https://info.basedvc.fund/overview/upgrades) — `en`, 811 tokens, 0 env hits
9. [https://info.basedvc.fund/overview/whitepaper](https://info.basedvc.fund/overview/whitepaper) — `en`, 258 tokens, 0 env hits
10. [https://info.basedvc.fund/overview/otc-trading](https://info.basedvc.fund/overview/otc-trading) — `en`, 271 tokens, 0 env hits
11. [https://info.basedvc.fund/overview/fees](https://info.basedvc.fund/overview/fees) — `en`, 258 tokens, 0 env hits
12. [https://info.basedvc.fund/cdn-cgi/l/email-protection](https://info.basedvc.fund/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
13. [https://info.basedvc.fund/support](https://info.basedvc.fund/support) — `en`, 86 tokens, 0 env hits
14. [https://info.basedvc.fund/overview/mystery-boxes](https://info.basedvc.fund/overview/mystery-boxes) — `en`, 320 tokens, 0 env hits
15. [https://info.basedvc.fund/overview/multichain](https://info.basedvc.fund/overview/multichain) — `en`, 528 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 1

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
