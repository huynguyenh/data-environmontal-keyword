# Word Count Report: https://www.maioraventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 6
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,510
- **env_word_count:** 37
- **env_orientation_raw:** 1.47%

## Multi-language alternates declared by site

- `en` → [https://maioraventures.com/](https://maioraventures.com/)

## Sources cited (pages crawled)

1. [https://maioraventures.com/](https://maioraventures.com/) — `en`, 295 tokens, 0 env hits
2. [https://maioraventures.com/cdn-cgi/content?id=7NrqhPDP976d4RtkZiN3fKiobbmBb3nbsjqjDgeh7Og-1777996922.166723-1.0.1.1-qwpGn7Fy72M43Hp3UqjdozRe3liUNsUgWXgKgCL4tX0](https://maioraventures.com/cdn-cgi/content?id=7NrqhPDP976d4RtkZiN3fKiobbmBb3nbsjqjDgeh7Og-1777996922.166723-1.0.1.1-qwpGn7Fy72M43Hp3UqjdozRe3liUNsUgWXgKgCL4tX0) — `en`, 625 tokens, 5 env hits — keywords: `toxicology`×5
3. [https://maioraventures.com/home-v7](https://maioraventures.com/home-v7) — `en`, 294 tokens, 0 env hits
4. [https://maioraventures.com/home-v6](https://maioraventures.com/home-v6) — `en`, 315 tokens, 0 env hits
5. [https://maioraventures.com/cdn-cgi/content?id=H1S.7pEZNupgOBMXzcgkxoYNlxYwpOiaZ1dmQsKNtL4-1777996925.560904-1.0.1.1-iLk6s9w2kdZpDgk49rgYqODu1DVgMWspsJ4Jmg2xYb8](https://maioraventures.com/cdn-cgi/content?id=H1S.7pEZNupgOBMXzcgkxoYNlxYwpOiaZ1dmQsKNtL4-1777996925.560904-1.0.1.1-iLk6s9w2kdZpDgk49rgYqODu1DVgMWspsJ4Jmg2xYb8) — `en`, 462 tokens, 23 env hits — keywords: `ecology`×8, `environment`×3, `conservation`×3, `climate`×1, `ecologists`×1, `ecological`×1, `environmental`×1, `conserving`×1, `preserving`×1, `sustainable`×1, `preserve`×1, `natural`×1
6. [https://maioraventures.com/cdn-cgi/content?id=HphZ6BUi4QH97grvM.K.TEKWNSQ.CqFGMaLuyf4gP9A-1777996927.8462436-1.0.1.1-v8.e3mIQCoDjOQd1AiD_kXaH3O4LLHYgpldCXZSSoi8](https://maioraventures.com/cdn-cgi/content?id=HphZ6BUi4QH97grvM.K.TEKWNSQ.CqFGMaLuyf4gP9A-1777996927.8462436-1.0.1.1-v8.e3mIQCoDjOQd1AiD_kXaH3O4LLHYgpldCXZSSoi8) — `en`, 519 tokens, 9 env hits — keywords: `energy`×4, `emissions`×1, `environmental`×1, `toxic`×1, `sustainability`×1, `sustainable`×1

## Env-word breakdown (matched, in original language)

- `ecology` × 8
- `toxicology` × 5
- `energy` × 4
- `environment` × 3
- `conservation` × 3
- `environmental` × 2
- `sustainable` × 2
- `climate` × 1
- `ecologists` × 1
- `ecological` × 1
- `conserving` × 1
- `preserving` × 1
- `preserve` × 1
- `natural` × 1
- `emissions` × 1
- `toxic` × 1
- `sustainability` × 1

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
