# Word Count Report: https://zvc.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ja
- **languages_available:** jp, ja, en (primary: `jp`)
- **translated:** 0
- **total_word_count:** 3,059
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `jp` → [https://zvc.vc/](https://zvc.vc/)
- `ja` → [https://zvc.vc/](https://zvc.vc/)
- `en` → [https://zvc.vc/en/](https://zvc.vc/en/)

## Sources cited (pages crawled)

1. [https://zvc.vc/](https://zvc.vc/) — `en`, 60 tokens, 0 env hits
2. [https://zvc.vc/about](https://zvc.vc/about) — `ja`, 85 tokens, 0 env hits
3. [https://zvc.vc/platform](https://zvc.vc/platform) — `en`, 14 tokens, 0 env hits
4. [https://zvc.vc/content/zvc_connect_vol5](https://zvc.vc/content/zvc_connect_vol5) — `ja`, 116 tokens, 0 env hits
5. [https://zvc.vc/content](https://zvc.vc/content) — `ja`, 75 tokens, 0 env hits
6. [https://zvc.vc/content/investing_in_sygaldry](https://zvc.vc/content/investing_in_sygaldry) — `ja`, 137 tokens, 0 env hits
7. [https://zvc.vc/content/investing_in_ballas](https://zvc.vc/content/investing_in_ballas) — `ja`, 144 tokens, 0 env hits
8. [https://zvc.vc/member](https://zvc.vc/member) — `en`, 93 tokens, 0 env hits
9. [https://zvc.vc/news](https://zvc.vc/news) — `en`, 79 tokens, 0 env hits
10. [https://zvc.vc/portfolio](https://zvc.vc/portfolio) — `en`, 1,659 tokens, 0 env hits
11. [https://zvc.vc/fund](https://zvc.vc/fund) — `ca`, 11 tokens, 0 env hits
12. [https://zvc.vc/content/investing_in_rlwrld](https://zvc.vc/content/investing_in_rlwrld) — `ja`, 87 tokens, 0 env hits
13. [https://zvc.vc/content/zvc_openai_ai_event](https://zvc.vc/content/zvc_openai_ai_event) — `ja`, 179 tokens, 0 env hits
14. [https://zvc.vc/content/takeoff_tokyo_kaylim](https://zvc.vc/content/takeoff_tokyo_kaylim) — `ja`, 128 tokens, 0 env hits
15. [https://zvc.vc/content/zvc-2024%e5%b9%b4%e6%8a%95%e8%b3%87%e5%ae%9f%e7%b8%be%e7%b4%b9%e4%bb%8b](https://zvc.vc/content/zvc-2024%e5%b9%b4%e6%8a%95%e8%b3%87%e5%ae%9f%e7%b8%be%e7%b4%b9%e4%bb%8b) — `ja`, 192 tokens, 0 env hits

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
