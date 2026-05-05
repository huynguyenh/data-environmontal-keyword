# Word Count Report: https://www.cmcm.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 11
- **language_detected:** zh-cn
- **languages_available:** zh, en (primary: `zh`)
- **translated:** 0
- **total_word_count:** 942
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `zh` → [https://cmcm.com/zh-CN](https://cmcm.com/zh-CN)
- `en` → [https://www.cmcm.com/en](https://www.cmcm.com/en)

## Sources cited (pages crawled)

1. [https://cmcm.com/zh-CN](https://cmcm.com/zh-CN) — `zh-cn`, 64 tokens, 0 env hits
2. [https://cmcm.com/zh-CN/about](https://cmcm.com/zh-CN/about) — `zh-cn`, 240 tokens, 0 env hits
3. [https://cmcm.com/about](https://cmcm.com/about) — `?`, 0 tokens, 0 env hits
4. [https://cmcm.com/policies](https://cmcm.com/policies) — `?`, 0 tokens, 0 env hits
5. [https://cmcm.com/zh-CN/int-business](https://cmcm.com/zh-CN/int-business) — `zh-cn`, 53 tokens, 0 env hits
6. [https://cmcm.com/int-business](https://cmcm.com/int-business) — `?`, 0 tokens, 0 env hits
7. [https://cmcm.com/zh-CN/industry-case](https://cmcm.com/zh-CN/industry-case) — `zh-cn`, 194 tokens, 0 env hits
8. [https://cmcm.com/zh-CN/cm-news](https://cmcm.com/zh-CN/cm-news) — `zh-cn`, 79 tokens, 0 env hits
9. [https://cmcm.com/licenseAgreement](https://cmcm.com/licenseAgreement) — `?`, 0 tokens, 0 env hits
10. [https://cmcm.com/](https://cmcm.com/) — `zh-cn`, 64 tokens, 0 env hits
11. [https://cmcm.com/zh-CN/case/47fe5530398411ed91d3b58600524df6](https://cmcm.com/zh-CN/case/47fe5530398411ed91d3b58600524df6) — `zh-cn`, 62 tokens, 0 env hits
12. [https://cmcm.com/zh-CN/case/a90acdf0398311edaaae435372a1b1f9](https://cmcm.com/zh-CN/case/a90acdf0398311edaaae435372a1b1f9) — `zh-cn`, 58 tokens, 0 env hits
13. [https://cmcm.com/zh-CN/case/1a3e6870398311ed85837bb477c70bef](https://cmcm.com/zh-CN/case/1a3e6870398311ed85837bb477c70bef) — `zh-cn`, 41 tokens, 0 env hits
14. [https://cmcm.com/zh-CN/case/00297660009011eb9108e73cfb0ec415](https://cmcm.com/zh-CN/case/00297660009011eb9108e73cfb0ec415) — `zh-cn`, 29 tokens, 0 env hits
15. [https://cmcm.com/zh-CN/case/6bb5c0900b6411ea888667027a9da629](https://cmcm.com/zh-CN/case/6bb5c0900b6411ea888667027a9da629) — `zh-cn`, 58 tokens, 0 env hits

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
