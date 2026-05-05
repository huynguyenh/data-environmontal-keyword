# Word Count Report: https://www.issacompass.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 23,154
- **env_word_count:** 5
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://issacompass.com/](https://issacompass.com/)

## Sources cited (pages crawled)

1. [https://issacompass.com/](https://issacompass.com/) — `en`, 412 tokens, 0 env hits
2. [https://issacompass.com/about](https://issacompass.com/about) — `en`, 498 tokens, 0 env hits
3. [https://issacompass.com/app](https://issacompass.com/app) — `en`, 20 tokens, 0 env hits
4. [https://issacompass.com/dtv-packages](https://issacompass.com/dtv-packages) — `en`, 347 tokens, 0 env hits
5. [https://issacompass.com/visas](https://issacompass.com/visas) — `en`, 546 tokens, 0 env hits
6. [https://issacompass.com/insights](https://issacompass.com/insights) — `en`, 639 tokens, 1 env hits — keywords: `waste`×1
7. [https://issacompass.com/packages](https://issacompass.com/packages) — `en`, 236 tokens, 0 env hits
8. [https://issacompass.com/insights/5-best-thailand-visa-services-for-digital-nomads-in-2026-and-how-issa-compass-st](https://issacompass.com/insights/5-best-thailand-visa-services-for-digital-nomads-in-2026-and-how-issa-compass-st) — `en`, 2,073 tokens, 1 env hits — keywords: `wastes`×1
9. [https://issacompass.com/insights/6-best-long-term-visa-options-in-thailand-for-remote-workers-and-freelancers-in-](https://issacompass.com/insights/6-best-long-term-visa-options-in-thailand-for-remote-workers-and-freelancers-in-) — `en`, 2,193 tokens, 0 env hits
10. [https://issacompass.com/insights/americans-moving-to-thailand](https://issacompass.com/insights/americans-moving-to-thailand) — `en`, 3,291 tokens, 1 env hits — keywords: `waste`×1
11. [https://issacompass.com/insights/banking-sim-cards-and-co-working-spaces-the-practical-setup-guide-for-remote-wor](https://issacompass.com/insights/banking-sim-cards-and-co-working-spaces-the-practical-setup-guide-for-remote-wor) — `en`, 1,993 tokens, 2 env hits — keywords: `energy`×1, `wasted`×1
12. [https://issacompass.com/insights/behind-the-approval-guarantee-how-issa-compasss-pre-qualification-process-makes-](https://issacompass.com/insights/behind-the-approval-guarantee-how-issa-compasss-pre-qualification-process-makes-) — `en`, 1,877 tokens, 0 env hits
13. [https://issacompass.com/insights/best-retirement-visas-for-thailand-which-option-is-right-for-you](https://issacompass.com/insights/best-retirement-visas-for-thailand-which-option-is-right-for-you) — `en`, 2,099 tokens, 0 env hits
14. [https://issacompass.com/insights/best-thailand-visa-american](https://issacompass.com/insights/best-thailand-visa-american) — `en`, 3,868 tokens, 0 env hits
15. [https://issacompass.com/insights/best-thailand-visa-australian](https://issacompass.com/insights/best-thailand-visa-australian) — `en`, 3,062 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waste` × 2
- `wastes` × 1
- `energy` × 1
- `wasted` × 1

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
