# Word Count Report: https://www.lobehold.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,746
- **env_word_count:** 17
- **env_orientation_raw:** 0.25%

## Multi-language alternates declared by site

- `en` → [https://lobehold.com/](https://lobehold.com/)

## Sources cited (pages crawled)

1. [https://lobehold.com/](https://lobehold.com/) — `en`, 460 tokens, 0 env hits
2. [https://lobehold.com/about](https://lobehold.com/about) — `en`, 817 tokens, 0 env hits
3. [https://lobehold.com/concepts/odette](https://lobehold.com/concepts/odette) — `en`, 160 tokens, 0 env hits
4. [https://lobehold.com/concepts/the-coconut-club](https://lobehold.com/concepts/the-coconut-club) — `en`, 277 tokens, 0 env hits
5. [https://lobehold.com/concepts/clink-clink](https://lobehold.com/concepts/clink-clink) — `en`, 118 tokens, 0 env hits
6. [https://lobehold.com/concepts/somma](https://lobehold.com/concepts/somma) — `en`, 184 tokens, 0 env hits
7. [https://lobehold.com/cityguide](https://lobehold.com/cityguide) — `en`, 3,601 tokens, 13 env hits — keywords: `natural`×4, `water`×4, `air`×2, `sustainable`×1, `waste`×1, `sustainability`×1
8. [https://lobehold.com/concepts/claudine](https://lobehold.com/concepts/claudine) — `en`, 211 tokens, 1 env hits — keywords: `preserved`×1
9. [https://lobehold.com/concepts/new-bahru](https://lobehold.com/concepts/new-bahru) — `en`, 174 tokens, 0 env hits
10. [https://lobehold.com/concepts/bar-bon-funk](https://lobehold.com/concepts/bar-bon-funk) — `en`, 117 tokens, 0 env hits
11. [https://lobehold.com/concepts/belimbing](https://lobehold.com/concepts/belimbing) — `en`, 128 tokens, 0 env hits
12. [https://lobehold.com/concepts/tanjong-beach-club](https://lobehold.com/concepts/tanjong-beach-club) — `en`, 147 tokens, 0 env hits
13. [https://lobehold.com/cdn-cgi/l/email-protection](https://lobehold.com/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
14. [https://lobehold.com/concepts/fico](https://lobehold.com/concepts/fico) — `en`, 140 tokens, 1 env hits — keywords: `waste-not`×1
15. [https://lobehold.com/concepts/le-bon-funk](https://lobehold.com/concepts/le-bon-funk) — `en`, 212 tokens, 2 env hits — keywords: `natural`×2

## Env-word breakdown (matched, in original language)

- `natural` × 6
- `water` × 4
- `air` × 2
- `sustainable` × 1
- `waste` × 1
- `sustainability` × 1
- `preserved` × 1
- `waste-not` × 1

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
