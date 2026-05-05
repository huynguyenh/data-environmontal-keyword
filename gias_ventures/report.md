# Word Count Report: https://gias.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,306
- **env_word_count:** 2
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://gias.co/](https://gias.co/)

## Sources cited (pages crawled)

1. [https://gias.co/](https://gias.co/) — `en`, 374 tokens, 0 env hits
2. [https://gias.co/score](https://gias.co/score) — `en`, 14 tokens, 0 env hits
3. [https://gias.co/os/gias/pitch?track=genesis](https://gias.co/os/gias/pitch?track=genesis) — `en`, 29 tokens, 0 env hits
4. [https://gias.co/studio](https://gias.co/studio) — `en`, 181 tokens, 0 env hits
5. [https://gias.co/signal](https://gias.co/signal) — `en`, 394 tokens, 1 env hits — keywords: `preserve`×1
6. [https://gias.co/os](https://gias.co/os) — `en`, 691 tokens, 0 env hits
7. [https://gias.co/os/gias/pitch?track=velocity](https://gias.co/os/gias/pitch?track=velocity) — `en`, 29 tokens, 0 env hits
8. [https://gias.co/disclosures](https://gias.co/disclosures) — `en`, 488 tokens, 0 env hits
9. [https://gias.co/investors](https://gias.co/investors) — `en`, 403 tokens, 0 env hits
10. [https://gias.co/signal/compliance-becomes-theater](https://gias.co/signal/compliance-becomes-theater) — `en`, 190 tokens, 0 env hits
11. [https://gias.co/signal/structured-reasoning-decision-tools](https://gias.co/signal/structured-reasoning-decision-tools) — `en`, 176 tokens, 1 env hits — keywords: `preserve`×1
12. [https://gias.co/signal/ai-agents-payments](https://gias.co/signal/ai-agents-payments) — `en`, 104 tokens, 0 env hits
13. [https://gias.co/signal/machine-identity-standards](https://gias.co/signal/machine-identity-standards) — `en`, 101 tokens, 0 env hits
14. [https://gias.co/signal/defi-agent-vaults](https://gias.co/signal/defi-agent-vaults) — `en`, 103 tokens, 0 env hits
15. [https://gias.co/os/gias/pitch](https://gias.co/os/gias/pitch) — `en`, 29 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preserve` × 2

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
