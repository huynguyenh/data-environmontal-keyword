# Word Count Report: https://www.lamcapital.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,634
- **env_word_count:** 19
- **env_orientation_raw:** 0.34%

## Multi-language alternates declared by site

- `en` → [https://lamcapital.com/](https://lamcapital.com/)

## Sources cited (pages crawled)

1. [https://lamcapital.com/](https://lamcapital.com/) — `en`, 1,627 tokens, 8 env hits — keywords: `sustainability`×3, `wastewater`×2, `waste`×1, `water`×1, `sustainable`×1
2. [https://lamcapital.com/lam_logos/mission-bio](https://lamcapital.com/lam_logos/mission-bio) — `en`, 123 tokens, 0 env hits
3. [https://lamcapital.com/meet-our-team](https://lamcapital.com/meet-our-team) — `en`, 1,389 tokens, 3 env hits — keywords: `energy`×2, `environmental`×1
4. [https://lamcapital.com/news](https://lamcapital.com/news) — `en`, 1,300 tokens, 7 env hits — keywords: `sustainable`×2, `climate`×2, `wastewater`×1, `eco-friendly`×1, `sustainability`×1
5. [https://lamcapital.com/2026-venture-competition](https://lamcapital.com/2026-venture-competition) — `en`, 404 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://lamcapital.com/www.silicon-box.com](https://lamcapital.com/www.silicon-box.com) — `?`, 0 tokens, 0 env hits
7. [https://lamcapital.com/lam_logos/evolve-additive-solutions](https://lamcapital.com/lam_logos/evolve-additive-solutions) — `en`, 122 tokens, 0 env hits
8. [https://lamcapital.com/2026-thank-you-interest](https://lamcapital.com/2026-thank-you-interest) — `en`, 39 tokens, 0 env hits
9. [https://lamcapital.com/lam_logos/geminus-ai](https://lamcapital.com/lam_logos/geminus-ai) — `en`, 94 tokens, 0 env hits
10. [https://lamcapital.com/lam_logos/fabric8labs](https://lamcapital.com/lam_logos/fabric8labs) — `en`, 102 tokens, 0 env hits
11. [https://lamcapital.com/lam_logos/velo3d](https://lamcapital.com/lam_logos/velo3d) — `en`, 100 tokens, 0 env hits
12. [https://lamcapital.com/lam_logos/omniome](https://lamcapital.com/lam_logos/omniome) — `en`, 64 tokens, 0 env hits
13. [https://lamcapital.com/lam_logos/reno](https://lamcapital.com/lam_logos/reno) — `en`, 127 tokens, 0 env hits
14. [https://lamcapital.com/lam_logos/antheia](https://lamcapital.com/lam_logos/antheia) — `en`, 75 tokens, 0 env hits
15. [https://lamcapital.com/lam_logos/tetramem](https://lamcapital.com/lam_logos/tetramem) — `en`, 68 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 4
- `sustainable` × 4
- `wastewater` × 3
- `energy` × 2
- `climate` × 2
- `waste` × 1
- `water` × 1
- `environmental` × 1
- `eco-friendly` × 1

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
