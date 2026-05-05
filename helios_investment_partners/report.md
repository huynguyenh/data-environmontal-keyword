# Word Count Report: https://www.heliosinvestment.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,726
- **env_word_count:** 71
- **env_orientation_raw:** 0.92%

## Multi-language alternates declared by site

- `en` → [https://heliosinvestment.com/](https://heliosinvestment.com/)

## Sources cited (pages crawled)

1. [https://heliosinvestment.com/](https://heliosinvestment.com/) — `en`, 307 tokens, 2 env hits — keywords: `climate`×2
2. [https://heliosinvestment.com/our-impact](https://heliosinvestment.com/our-impact) — `en`, 372 tokens, 3 env hits — keywords: `environmental`×1, `sustainable`×1, `climate`×1
3. [https://heliosinvestment.com/investments/impact-oil-and-gas](https://heliosinvestment.com/investments/impact-oil-and-gas) — `en`, 149 tokens, 2 env hits — keywords: `energy`×1, `climate`×1
4. [https://heliosinvestment.com/value-creation](https://heliosinvestment.com/value-creation) — `en`, 160 tokens, 7 env hits — keywords: `waste`×2, `energy`×2, `sustainable`×2, `preserves`×1
5. [https://heliosinvestment.com/news](https://heliosinvestment.com/news) — `en`, 201 tokens, 0 env hits
6. [https://heliosinvestment.com/strategies](https://heliosinvestment.com/strategies) — `en`, 86 tokens, 2 env hits — keywords: `climate`×2
7. [https://heliosinvestment.com/investments](https://heliosinvestment.com/investments) — `en`, 2,825 tokens, 26 env hits — keywords: `energy`×19, `climate`×2, `solar`×2, `natural`×1, `fertilizers`×1, `fertilizer`×1
8. [https://heliosinvestment.com/our-firm](https://heliosinvestment.com/our-firm) — `en`, 685 tokens, 2 env hits — keywords: `climate`×1, `environment`×1
9. [https://heliosinvestment.com/strategies/helios-private-equity](https://heliosinvestment.com/strategies/helios-private-equity) — `en`, 813 tokens, 1 env hits — keywords: `environment`×1
10. [https://heliosinvestment.com/statement-re-possible-offer](https://heliosinvestment.com/statement-re-possible-offer) — `en`, 179 tokens, 0 env hits
11. [https://heliosinvestment.com/strategies/helios-digital-ventures](https://heliosinvestment.com/strategies/helios-digital-ventures) — `en`, 782 tokens, 0 env hits
12. [https://heliosinvestment.com/strategies/seven-rivers](https://heliosinvestment.com/strategies/seven-rivers) — `en`, 334 tokens, 0 env hits
13. [https://heliosinvestment.com/team](https://heliosinvestment.com/team) — `en`, 252 tokens, 2 env hits — keywords: `climate`×2
14. [https://heliosinvestment.com/strategies/helios-climate](https://heliosinvestment.com/strategies/helios-climate) — `en`, 459 tokens, 23 env hits — keywords: `climate`×17, `energy`×4, `carbon`×1, `sustainable`×1
15. [https://heliosinvestment.com/investments/tema-lng-terminal-company](https://heliosinvestment.com/investments/tema-lng-terminal-company) — `en`, 122 tokens, 1 env hits — keywords: `energy`×1

## Env-word breakdown (matched, in original language)

- `climate` × 28
- `energy` × 27
- `sustainable` × 4
- `waste` × 2
- `solar` × 2
- `environment` × 2
- `environmental` × 1
- `preserves` × 1
- `natural` × 1
- `fertilizers` × 1
- `fertilizer` × 1
- `carbon` × 1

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
