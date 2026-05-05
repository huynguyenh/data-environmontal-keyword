# Word Count Report: https://www.andholon.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ja
- **languages_available:** ja, en (primary: `ja`)
- **translated:** 0
- **total_word_count:** 2,309
- **env_word_count:** 27
- **env_orientation_raw:** 1.17%

## Multi-language alternates declared by site

- `ja` → [https://andholon.com/](https://andholon.com/)
- `en` → [https://andholon.com/en/](https://andholon.com/en/)

## Sources cited (pages crawled)

1. [https://andholon.com/](https://andholon.com/) — `ja`, 77 tokens, 0 env hits
2. [https://andholon.com/ir/library/sustainability](https://andholon.com/ir/library/sustainability) — `ja`, 33 tokens, 0 env hits
3. [https://andholon.com/company/about](https://andholon.com/company/about) — `ja`, 37 tokens, 0 env hits
4. [https://andholon.com/ir/library/vision](https://andholon.com/ir/library/vision) — `ja`, 207 tokens, 0 env hits
5. [https://andholon.com/company/message](https://andholon.com/company/message) — `ja`, 23 tokens, 0 env hits
6. [https://andholon.com/company/access](https://andholon.com/company/access) — `ja`, 18 tokens, 0 env hits
7. [https://andholon.com/company/philosophy](https://andholon.com/company/philosophy) — `ja`, 10 tokens, 0 env hits
8. [https://andholon.com/company/group](https://andholon.com/company/group) — `mixed`, 314 tokens, 0 env hits
9. [https://andholon.com/company/board](https://andholon.com/company/board) — `mixed`, 29 tokens, 0 env hits
10. [https://andholon.com/company](https://andholon.com/company) — `ja`, 14 tokens, 0 env hits
11. [https://andholon.com/company/history](https://andholon.com/company/history) — `ja`, 206 tokens, 0 env hits
12. [https://andholon.com/en](https://andholon.com/en) — `en`, 315 tokens, 2 env hits — keywords: `sustainability`×1, `carbon`×1
13. [https://andholon.com/en/company/about](https://andholon.com/en/company/about) — `en`, 301 tokens, 0 env hits
14. [https://andholon.com/en/ir/library/sustainability](https://andholon.com/en/ir/library/sustainability) — `en`, 424 tokens, 25 env hits — keywords: `sustainability`×13, `sustainable`×4, `environmental`×3, `conservation`×1, `environment`×1, `environmentally`×1, `carbon`×1, `natural`×1
15. [https://andholon.com/en//company/about](https://andholon.com/en//company/about) — `en`, 301 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 14
- `sustainable` × 4
- `environmental` × 3
- `carbon` × 2
- `conservation` × 1
- `environment` × 1
- `environmentally` × 1
- `natural` × 1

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
