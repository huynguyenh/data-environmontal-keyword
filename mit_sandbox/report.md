# Word Count Report: https://www.sandbox.mit.edu

## Summary

- **crawl_status:** partial
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 37,058
- **env_word_count:** 98
- **env_orientation_raw:** 0.26%

## Multi-language alternates declared by site

- `en` → [https://sandbox.mit.edu/](https://sandbox.mit.edu/)

## Sources cited (pages crawled)

1. [https://sandbox.mit.edu/](https://sandbox.mit.edu/) — `en`, 317 tokens, 2 env hits — keywords: `solar`×1, `energy`×1
2. [https://sandbox.mit.edu/impact-report](https://sandbox.mit.edu/impact-report) — `en`, 6 tokens, 0 env hits
3. [https://sandbox.mit.edu/afropup-pet-brand-on-a-mission](https://sandbox.mit.edu/afropup-pet-brand-on-a-mission) — `en`, 660 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://sandbox.mit.edu/what-is-sandbox](https://sandbox.mit.edu/what-is-sandbox) — `en`, 712 tokens, 0 env hits
5. [https://sandbox.mit.edu/prospective-students](https://sandbox.mit.edu/prospective-students) — `en`, 1,760 tokens, 0 env hits
6. [https://sandbox.mit.edu/board-members](https://sandbox.mit.edu/board-members) — `en`, 12,458 tokens, 35 env hits — keywords: `energy`×17, `air`×4, `environment`×3, `energy-efficient`×2, `environmental`×2, `sustainable`×2, `climate`×2, `water`×1, `emissions`×1, `sustainability`×1
7. [https://sandbox.mit.edu/info-for-mentors-mit-sandbox](https://sandbox.mit.edu/info-for-mentors-mit-sandbox) — `?`, 0 tokens, 0 env hits
8. [https://sandbox.mit.edu/dhive-talks-all](https://sandbox.mit.edu/dhive-talks-all) — `en`, 1,134 tokens, 0 env hits
9. [https://sandbox.mit.edu/10-year-anniversary](https://sandbox.mit.edu/10-year-anniversary) — `?`, 0 tokens, 0 env hits
10. [https://sandbox.mit.edu/sandbox-staff](https://sandbox.mit.edu/sandbox-staff) — `en`, 1,735 tokens, 8 env hits — keywords: `climate`×2, `sustainability`×1, `air`×1, `emissions`×1, `environment`×1, `energy`×1, `environmental`×1
11. [https://sandbox.mit.edu/dhive](https://sandbox.mit.edu/dhive) — `en`, 911 tokens, 0 env hits
12. [https://sandbox.mit.edu/sandbox-mentor](https://sandbox.mit.edu/sandbox-mentor) — `en`, 850 tokens, 0 env hits
13. [https://sandbox.mit.edu/funding-board](https://sandbox.mit.edu/funding-board) — `?`, 0 tokens, 0 env hits
14. [https://sandbox.mit.edu/after-mit-sandbox-sbxi-fund](https://sandbox.mit.edu/after-mit-sandbox-sbxi-fund) — `en`, 317 tokens, 0 env hits
15. [https://sandbox.mit.edu/mentors](https://sandbox.mit.edu/mentors) — `en`, 16,198 tokens, 52 env hits — keywords: `energy`×14, `climate`×6, `sustainable`×4, `environmental`×3, `water`×3, `sustainability`×3, `preservation`×2, `solar`×2, `environments`×2, `emissions`×2, `environment`×2, `ecology`×2, `air`×1, `wastewater`×1, `natural`×1, `recycle`×1, `watertown`×1, `carbon`×1, `recycled`×1

## Env-word breakdown (matched, in original language)

- `energy` × 33
- `climate` × 10
- `sustainable` × 7
- `environment` × 6
- `environmental` × 6
- `air` × 6
- `sustainability` × 5
- `water` × 4
- `emissions` × 4
- `solar` × 3
- `energy-efficient` × 2
- `preservation` × 2
- `environments` × 2
- `ecology` × 2
- `wastewater` × 1
- `natural` × 1
- `recycle` × 1
- `watertown` × 1
- `carbon` × 1
- `recycled` × 1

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
