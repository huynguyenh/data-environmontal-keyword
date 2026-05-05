# Word Count Report: https://w-inc.vc

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** ja (primary: `ja`)
- **translated:** 0
- **total_word_count:** 3,820
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `ja` → [https://w-inc.vc/](https://w-inc.vc/)

## Sources cited (pages crawled)

1. [https://w-inc.vc/](https://w-inc.vc/) — `en`, 704 tokens, 0 env hits
2. [https://w-inc.vc/company](https://w-inc.vc/company) — `en`, 321 tokens, 0 env hits
3. [https://w-inc.vc/company?lang=en](https://w-inc.vc/company?lang=en) — `en`, 321 tokens, 0 env hits
4. [https://w-inc.vc/incubation/w-consumer-bootcamp](https://w-inc.vc/incubation/w-consumer-bootcamp) — `ja`, 711 tokens, 0 env hits
5. [https://w-inc.vc/blog](https://w-inc.vc/blog) — `ja`, 85 tokens, 0 env hits
6. [https://w-inc.vc/community](https://w-inc.vc/community) — `?`, 0 tokens, 0 env hits
7. [https://w-inc.vc/team](https://w-inc.vc/team) — `ja`, 48 tokens, 0 env hits
8. [https://w-inc.vc/incubation](https://w-inc.vc/incubation) — `ja`, 21 tokens, 0 env hits
9. [https://w-inc.vc/?lang=en](https://w-inc.vc/?lang=en) — `en`, 704 tokens, 0 env hits
10. [https://w-inc.vc/team?lang=en](https://w-inc.vc/team?lang=en) — `ja`, 48 tokens, 0 env hits
11. [https://w-inc.vc/team/naoki-sato](https://w-inc.vc/team/naoki-sato) — `mixed`, 204 tokens, 0 env hits
12. [https://w-inc.vc/team/amanda-umezono](https://w-inc.vc/team/amanda-umezono) — `ja`, 166 tokens, 0 env hits
13. [https://w-inc.vc/team/akihiro-higashi](https://w-inc.vc/team/akihiro-higashi) — `mixed`, 257 tokens, 0 env hits
14. [https://w-inc.vc/blog/3660](https://w-inc.vc/blog/3660) — `ja`, 119 tokens, 0 env hits
15. [https://w-inc.vc/blog/3859](https://w-inc.vc/blog/3859) — `ja`, 111 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

_No environmental keywords detected._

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
