# Word Count Report: https://dev-nuventures.pantheonsite.io

## Summary

- **crawl_status:** partial
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,082
- **env_word_count:** 24
- **env_orientation_raw:** 0.26%

## Multi-language alternates declared by site

- `en` → [https://dev-nuventures.pantheonsite.io/](https://dev-nuventures.pantheonsite.io/)

## Sources cited (pages crawled)

1. [https://dev-nuventures.pantheonsite.io/](https://dev-nuventures.pantheonsite.io/) — `en`, 3,184 tokens, 8 env hits — keywords: `natural`×3, `environment`×2, `sustainable`×1, `conservation`×1, `environmental`×1
2. [https://dev-nuventures.pantheonsite.io/about](https://dev-nuventures.pantheonsite.io/about) — `en`, 1,334 tokens, 5 env hits — keywords: `sustainable`×3, `environment`×2
3. [https://dev-nuventures.pantheonsite.io/nutennis-tournament](https://dev-nuventures.pantheonsite.io/nutennis-tournament) — `en`, 593 tokens, 0 env hits
4. [https://dev-nuventures.pantheonsite.io/tie-global-summit](https://dev-nuventures.pantheonsite.io/tie-global-summit) — `en`, 459 tokens, 1 env hits — keywords: `climate`×1
5. [https://dev-nuventures.pantheonsite.io/highlights-of-numeet-2022-nuventures](https://dev-nuventures.pantheonsite.io/highlights-of-numeet-2022-nuventures) — `en`, 721 tokens, 3 env hits — keywords: `sustainable`×2, `sustainability`×1
6. [https://dev-nuventures.pantheonsite.io/nupod-nuventures](https://dev-nuventures.pantheonsite.io/nupod-nuventures) — `en`, 402 tokens, 0 env hits
7. [https://dev-nuventures.pantheonsite.io/testimonials](https://dev-nuventures.pantheonsite.io/testimonials) — `en`, 219 tokens, 0 env hits
8. [https://dev-nuventures.pantheonsite.io/highlights-of-ai-mavericks-nuventures](https://dev-nuventures.pantheonsite.io/highlights-of-ai-mavericks-nuventures) — `en`, 248 tokens, 0 env hits
9. [https://dev-nuventures.pantheonsite.io/nuventures-portfolio](https://dev-nuventures.pantheonsite.io/nuventures-portfolio) — `en`, 590 tokens, 1 env hits — keywords: `preservatives`×1
10. [https://dev-nuventures.pantheonsite.io/numeet-2022-2](https://dev-nuventures.pantheonsite.io/numeet-2022-2) — `?`, 0 tokens, 0 env hits
11. [https://dev-nuventures.pantheonsite.io/ai-mavericks-2](https://dev-nuventures.pantheonsite.io/ai-mavericks-2) — `?`, 0 tokens, 0 env hits
12. [https://dev-nuventures.pantheonsite.io/nusocial-initiatives-nuventures](https://dev-nuventures.pantheonsite.io/nusocial-initiatives-nuventures) — `en`, 216 tokens, 3 env hits — keywords: `sustainable`×1, `conservation`×1, `environmental`×1
13. [https://dev-nuventures.pantheonsite.io/portfolio](https://dev-nuventures.pantheonsite.io/portfolio) — `?`, 0 tokens, 0 env hits
14. [https://dev-nuventures.pantheonsite.io/meet-the-team-nuventures](https://dev-nuventures.pantheonsite.io/meet-the-team-nuventures) — `en`, 1,084 tokens, 3 env hits — keywords: `sustainable`×3
15. [https://dev-nuventures.pantheonsite.io/hello-world](https://dev-nuventures.pantheonsite.io/hello-world) — `en`, 32 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 10
- `environment` × 4
- `natural` × 3
- `conservation` × 2
- `environmental` × 2
- `climate` × 1
- `sustainability` × 1
- `preservatives` × 1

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
