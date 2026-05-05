# Word Count Report: https://archangel.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,844
- **env_word_count:** 4
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://archangel.vc/](https://archangel.vc/)

## Sources cited (pages crawled)

1. [https://archangel.vc/](https://archangel.vc/) — `en`, 432 tokens, 0 env hits
2. [https://archangel.vc/our-approach](https://archangel.vc/our-approach) — `en`, 341 tokens, 0 env hits
3. [https://archangel.vc/meet-our-team](https://archangel.vc/meet-our-team) — `en`, 326 tokens, 0 env hits
4. [https://archangel.vc/post/software-security-for-startups-and-scale-ups](https://archangel.vc/post/software-security-for-startups-and-scale-ups) — `en`, 1,595 tokens, 1 env hits — keywords: `environment`×1
5. [https://archangel.vc/blog](https://archangel.vc/blog) — `en`, 197 tokens, 0 env hits
6. [https://archangel.vc/post/5-things-startup-founders-should-know-about-marketing](https://archangel.vc/post/5-things-startup-founders-should-know-about-marketing) — `en`, 1,819 tokens, 1 env hits — keywords: `energy`×1
7. [https://archangel.vc/post/backing-heidi-and-inviting-the-community-alongside-us](https://archangel.vc/post/backing-heidi-and-inviting-the-community-alongside-us) — `en`, 382 tokens, 0 env hits
8. [https://archangel.vc/post/the-next-wave-of-australian-healthcare-and-how-startups-can-engage-with-large-organisations](https://archangel.vc/post/the-next-wave-of-australian-healthcare-and-how-startups-can-engage-with-large-organisations) — `en`, 644 tokens, 0 env hits
9. [https://archangel.vc/2026-fund](https://archangel.vc/2026-fund) — `en`, 151 tokens, 0 env hits
10. [https://archangel.vc/our-portfolio](https://archangel.vc/our-portfolio) — `en`, 53 tokens, 1 env hits — keywords: `energy`×1
11. [https://archangel.vc/heidi-health](https://archangel.vc/heidi-health) — `en`, 382 tokens, 0 env hits
12. [https://archangel.vc/post/building-brand-resilience-through-rebranding-lessons-from-our-startup-journey](https://archangel.vc/post/building-brand-resilience-through-rebranding-lessons-from-our-startup-journey) — `en`, 1,605 tokens, 1 env hits — keywords: `erosion`×1
13. [https://archangel.vc/post/archangel-ventures-2022-year-in-review](https://archangel.vc/post/archangel-ventures-2022-year-in-review) — `en`, 536 tokens, 0 env hits
14. [https://archangel.vc/post/resources-for-angel-investors](https://archangel.vc/post/resources-for-angel-investors) — `en`, 244 tokens, 0 env hits
15. [https://archangel.vc/post/be-prepared-commercial-due-diligence](https://archangel.vc/post/be-prepared-commercial-due-diligence) — `en`, 1,137 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2
- `environment` × 1
- `erosion` × 1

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
