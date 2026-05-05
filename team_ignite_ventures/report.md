# Word Count Report: https://www.teamignite.ventures

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,664
- **env_word_count:** 1
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://teamignite.ventures/](https://teamignite.ventures/)

## Sources cited (pages crawled)

1. [https://teamignite.ventures/](https://teamignite.ventures/) — `en`, 182 tokens, 0 env hits
2. [https://teamignite.ventures/mission-vision](https://teamignite.ventures/mission-vision) — `en`, 6 tokens, 0 env hits
3. [https://teamignite.ventures/podcast](https://teamignite.ventures/podcast) — `en`, 91 tokens, 0 env hits
4. [https://teamignite.ventures/resources-1](https://teamignite.ventures/resources-1) — `en`, 4 tokens, 0 env hits
5. [https://teamignite.ventures/media](https://teamignite.ventures/media) — `en`, 39 tokens, 0 env hits
6. [https://teamignite.ventures/portfolio](https://teamignite.ventures/portfolio) — `en`, 1,890 tokens, 1 env hits — keywords: `environments`×1
7. [https://teamignite.ventures/join-the-syndicate](https://teamignite.ventures/join-the-syndicate) — `en`, 226 tokens, 0 env hits
8. [https://teamignite.ventures/team](https://teamignite.ventures/team) — `en`, 400 tokens, 0 env hits
9. [https://teamignite.ventures/overview-of-team-ignite-funds](https://teamignite.ventures/overview-of-team-ignite-funds) — `en`, 609 tokens, 0 env hits
10. [https://teamignite.ventures/home](https://teamignite.ventures/home) — `en`, 182 tokens, 0 env hits
11. [https://teamignite.ventures/history-of-team-ignite](https://teamignite.ventures/history-of-team-ignite) — `en`, 8 tokens, 0 env hits
12. [https://teamignite.ventures/team-members](https://teamignite.ventures/team-members) — `en`, 6 tokens, 0 env hits
13. [https://teamignite.ventures/our-investment-strategy](https://teamignite.ventures/our-investment-strategy) — `en`, 7 tokens, 0 env hits
14. [https://teamignite.ventures/sectors-we-focus-on](https://teamignite.ventures/sectors-we-focus-on) — `en`, 8 tokens, 0 env hits
15. [https://teamignite.ventures/success-stories](https://teamignite.ventures/success-stories) — `en`, 6 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 1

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
