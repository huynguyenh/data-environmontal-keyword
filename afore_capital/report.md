# Word Count Report: https://www.afore.vc

## Summary

- **crawl_status:** partial
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,278
- **env_word_count:** 4
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://afore.vc/](https://afore.vc/)

## Sources cited (pages crawled)

1. [https://afore.vc/](https://afore.vc/) — `en`, 163 tokens, 0 env hits
2. [https://afore.vc/students](https://afore.vc/students) — `en`, 1,169 tokens, 0 env hits
3. [https://afore.vc/portfolio](https://afore.vc/portfolio) — `en`, 3,740 tokens, 4 env hits — keywords: `carbon`×2, `emissions`×2
4. [https://afore.vc/follow-on-investors/rethink-impact](https://afore.vc/follow-on-investors/rethink-impact) — `?`, 0 tokens, 0 env hits
5. [https://afore.vc/residence](https://afore.vc/residence) — `en`, 2,190 tokens, 0 env hits
6. [https://afore.vc/success-stories/benchsci](https://afore.vc/success-stories/benchsci) — `ro`, 2 tokens, 0 env hits
7. [https://afore.vc/success-stories/modern-health](https://afore.vc/success-stories/modern-health) — `ro`, 2 tokens, 0 env hits
8. [https://afore.vc/success-stories/overtime](https://afore.vc/success-stories/overtime) — `ro`, 2 tokens, 0 env hits
9. [https://afore.vc/success-stories/neo-financial](https://afore.vc/success-stories/neo-financial) — `ro`, 2 tokens, 0 env hits
10. [https://afore.vc/success-stories/hightouch](https://afore.vc/success-stories/hightouch) — `ro`, 2 tokens, 0 env hits
11. [https://afore.vc/success-stories/betterup](https://afore.vc/success-stories/betterup) — `ro`, 2 tokens, 0 env hits
12. [https://afore.vc/success-stories/gamma-ws188](https://afore.vc/success-stories/gamma-ws188) — `ro`, 2 tokens, 0 env hits
13. [https://afore.vc/success-stories/flatfile](https://afore.vc/success-stories/flatfile) — `ro`, 2 tokens, 0 env hits
14. [https://afore.vc/follow-on-investors/645-ventures](https://afore.vc/follow-on-investors/645-ventures) — `?`, 0 tokens, 0 env hits
15. [https://afore.vc/follow-on-investors/dragonfly-ventures](https://afore.vc/follow-on-investors/dragonfly-ventures) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `carbon` × 2
- `emissions` × 2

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
