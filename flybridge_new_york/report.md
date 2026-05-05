# Word Count Report: https://www.flybridge.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 15,830
- **env_word_count:** 11
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://flybridge.com/](https://flybridge.com/)

## Sources cited (pages crawled)

1. [https://flybridge.com/](https://flybridge.com/) — `en`, 798 tokens, 0 env hits
2. [https://flybridge.com/approach](https://flybridge.com/approach) — `en`, 915 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://flybridge.com/platform](https://flybridge.com/platform) — `en`, 75 tokens, 0 env hits
4. [https://flybridge.com/next-wave](https://flybridge.com/next-wave) — `en`, 275 tokens, 0 env hits
5. [https://flybridge.com/team](https://flybridge.com/team) — `en`, 2,318 tokens, 0 env hits
6. [https://flybridge.com/founder-resources](https://flybridge.com/founder-resources) — `en`, 499 tokens, 0 env hits
7. [https://flybridge.com/events](https://flybridge.com/events) — `en`, 75 tokens, 0 env hits
8. [https://flybridge.com/ideas/the-bow/why-95-of-startups-get-the-forward-deployed-engineer-role-completely-wrong](https://flybridge.com/ideas/the-bow/why-95-of-startups-get-the-forward-deployed-engineer-role-completely-wrong) — `en`, 963 tokens, 2 env hits — keywords: `environment`×1, `environments`×1
9. [https://flybridge.com/portfolio](https://flybridge.com/portfolio) — `en`, 1,499 tokens, 1 env hits — keywords: `sustainability`×1
10. [https://flybridge.com/ideas/the-bow/the-internet-is-closing](https://flybridge.com/ideas/the-bow/the-internet-is-closing) — `en`, 911 tokens, 1 env hits — keywords: `erode`×1
11. [https://flybridge.com/ai-index](https://flybridge.com/ai-index) — `en`, 3,520 tokens, 6 env hits — keywords: `preserved`×2, `preserve`×2, `energy-efficient`×1, `environment`×1
12. [https://flybridge.com/ideas/the-bow/why-ai-hasnt-broken-through-in-the-145b-accounting-sector](https://flybridge.com/ideas/the-bow/why-ai-hasnt-broken-through-in-the-145b-accounting-sector) — `en`, 667 tokens, 0 env hits
13. [https://flybridge.com/ideas/the-bow](https://flybridge.com/ideas/the-bow) — `en`, 1,038 tokens, 0 env hits
14. [https://flybridge.com/ideas/the-bow/announcing-flybridge-2025](https://flybridge.com/ideas/the-bow/announcing-flybridge-2025) — `en`, 1,239 tokens, 0 env hits
15. [https://flybridge.com/ideas](https://flybridge.com/ideas) — `en`, 1,038 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 2
- `preserved` × 2
- `preserve` × 2
- `sustainable` × 1
- `environments` × 1
- `sustainability` × 1
- `erode` × 1
- `energy-efficient` × 1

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
