# Word Count Report: https://ventures.crevisse.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** mixed
- **languages_available:** ko (primary: `ko`)
- **translated:** 0
- **total_word_count:** 6,610
- **env_word_count:** 70
- **env_orientation_raw:** 1.06%

## Multi-language alternates declared by site

- `ko` → [https://ventures.crevisse.com/](https://ventures.crevisse.com/)

## Sources cited (pages crawled)

1. [https://ventures.crevisse.com/](https://ventures.crevisse.com/) — `mixed`, 1,307 tokens, 0 env hits
2. [https://ventures.crevisse.com/impactx_backup](https://ventures.crevisse.com/impactx_backup) — `en`, 1,101 tokens, 32 env hits — keywords: `sustainable`×12, `environmental`×10, `environment`×6, `preserves`×2, `energy`×2
3. [https://ventures.crevisse.com/impactx_joinus_backup](https://ventures.crevisse.com/impactx_joinus_backup) — `en`, 1,784 tokens, 28 env hits — keywords: `sustainable`×12, `energy`×8, `environment`×4, `solar`×2, `environmental`×2
4. [https://ventures.crevisse.com/impactx_contactus_backup](https://ventures.crevisse.com/impactx_contactus_backup) — `en`, 64 tokens, 0 env hits
5. [https://ventures.crevisse.com/impactx_portfolios_backup](https://ventures.crevisse.com/impactx_portfolios_backup) — `en`, 692 tokens, 10 env hits — keywords: `solar`×6, `sustainable`×2, `environment`×2
6. [https://ventures.crevisse.com/impactx](https://ventures.crevisse.com/impactx) — `en`, 20 tokens, 0 env hits
7. [https://ventures.crevisse.com/impactx_portfolios](https://ventures.crevisse.com/impactx_portfolios) — `en`, 20 tokens, 0 env hits
8. [https://ventures.crevisse.com/impactx_joinus](https://ventures.crevisse.com/impactx_joinus) — `en`, 20 tokens, 0 env hits
9. [https://ventures.crevisse.com/impactx_contactus](https://ventures.crevisse.com/impactx_contactus) — `en`, 20 tokens, 0 env hits
10. [https://ventures.crevisse.com/logout.cm?back_url=Lw%3D%3D](https://ventures.crevisse.com/logout.cm?back_url=Lw%3D%3D) — `unknown`, 0 tokens, 0 env hits
11. [https://ventures.crevisse.com/index](https://ventures.crevisse.com/index) — `mixed`, 1,307 tokens, 0 env hits
12. [https://ventures.crevisse.com/nayoung](https://ventures.crevisse.com/nayoung) — `ko`, 69 tokens, 0 env hits
13. [https://ventures.crevisse.com/jaehyun](https://ventures.crevisse.com/jaehyun) — `ko`, 77 tokens, 0 env hits
14. [https://ventures.crevisse.com/wonyoung](https://ventures.crevisse.com/wonyoung) — `ko`, 65 tokens, 0 env hits
15. [https://ventures.crevisse.com/youngjun](https://ventures.crevisse.com/youngjun) — `ko`, 64 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 26
- `environmental` × 12
- `environment` × 12
- `energy` × 10
- `solar` × 8
- `preserves` × 2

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
