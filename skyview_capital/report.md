# Word Count Report: https://www.skyviewcapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,890
- **env_word_count:** 40
- **env_orientation_raw:** 0.45%

## Multi-language alternates declared by site

- `en` → [https://skyviewcapital.com/](https://skyviewcapital.com/)

## Sources cited (pages crawled)

1. [https://skyviewcapital.com/](https://skyviewcapital.com/) — `en`, 207 tokens, 0 env hits
2. [https://skyviewcapital.com/about-us](https://skyviewcapital.com/about-us) — `en`, 79 tokens, 0 env hits
3. [https://skyviewcapital.com/growth-decisions-and-their-impact-on-cash](https://skyviewcapital.com/growth-decisions-and-their-impact-on-cash) — `en`, 3,322 tokens, 9 env hits — keywords: `environment`×2, `environments`×2, `environmental`×1, `sustainability`×1, `sustainable`×1, `air`×1, `climate`×1
4. [https://skyviewcapital.com/working-towards-a-more-healthy-and-safe-employee-environment](https://skyviewcapital.com/working-towards-a-more-healthy-and-safe-employee-environment) — `en`, 2,666 tokens, 19 env hits — keywords: `air`×7, `environment`×5, `environments`×3, `climate`×2, `sustainability`×1, `sustainable`×1
5. [https://skyviewcapital.com/shrikar-kasturi](https://skyviewcapital.com/shrikar-kasturi) — `en`, 274 tokens, 0 env hits
6. [https://skyviewcapital.com/team](https://skyviewcapital.com/team) — `en`, 210 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://skyviewcapital.com/alex-soltani](https://skyviewcapital.com/alex-soltani) — `en`, 347 tokens, 0 env hits
8. [https://skyviewcapital.com/jeffrey-luft](https://skyviewcapital.com/jeffrey-luft) — `en`, 265 tokens, 0 env hits
9. [https://skyviewcapital.com/darren-loos](https://skyviewcapital.com/darren-loos) — `en`, 204 tokens, 0 env hits
10. [https://skyviewcapital.com/Strategy](https://skyviewcapital.com/Strategy) — `en`, 415 tokens, 2 env hits — keywords: `sustainable`×1, `environmental`×1
11. [https://skyviewcapital.com/jim-hall](https://skyviewcapital.com/jim-hall) — `en`, 207 tokens, 0 env hits
12. [https://skyviewcapital.com/naeem-arastu](https://skyviewcapital.com/naeem-arastu) — `en`, 225 tokens, 0 env hits
13. [https://skyviewcapital.com/sean-karye](https://skyviewcapital.com/sean-karye) — `en`, 105 tokens, 0 env hits
14. [https://skyviewcapital.com/esc-initiatives](https://skyviewcapital.com/esc-initiatives) — `en`, 299 tokens, 9 env hits — keywords: `environmental`×3, `sustainable`×2, `pollution`×1, `waste`×1, `energy`×1, `carbon`×1
15. [https://skyviewcapital.com/portfolio](https://skyviewcapital.com/portfolio) — `en`, 65 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `air` × 8
- `environment` × 7
- `sustainable` × 6
- `environmental` × 5
- `environments` × 5
- `climate` × 3
- `sustainability` × 2
- `pollution` × 1
- `waste` × 1
- `energy` × 1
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
