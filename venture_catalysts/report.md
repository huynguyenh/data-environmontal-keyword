# Word Count Report: https://www.venture-catalysts.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 4,703
- **env_word_count:** 7
- **env_orientation_raw:** 0.15%

## Sources cited (pages crawled)

1. [https://venture-catalysts.com/](https://venture-catalysts.com/) — `en`, 758 tokens, 0 env hits
2. [https://venture-catalysts.com/content/valley-death-are-you-ready](https://venture-catalysts.com/content/valley-death-are-you-ready) — `en`, 655 tokens, 1 env hits — keywords: `air`×1
3. [https://venture-catalysts.com/content/3-ways-talking-about-%E2%80%9Centrepreneurship%E2%80%9D-without-numbers%E2%80%A6](https://venture-catalysts.com/content/3-ways-talking-about-%E2%80%9Centrepreneurship%E2%80%9D-without-numbers%E2%80%A6) — `en`, 717 tokens, 3 env hits — keywords: `waste`×2, `wasting`×1
4. [https://venture-catalysts.com/listarticles](https://venture-catalysts.com/listarticles) — `en`, 116 tokens, 0 env hits
5. [https://venture-catalysts.com/listnews](https://venture-catalysts.com/listnews) — `en`, 310 tokens, 0 env hits
6. [https://venture-catalysts.com/content/abyssal%E2%80%99s-augmented-reality-technology-contributes-improve-execution-and-increase-safety](https://venture-catalysts.com/content/abyssal%E2%80%99s-augmented-reality-technology-contributes-improve-execution-and-increase-safety) — `en`, 167 tokens, 0 env hits
7. [https://venture-catalysts.com/content/ge-and-chevron-select-abyssal-sa-one-top-10-startup-companies-worldwide-oil-gas-technology](https://venture-catalysts.com/content/ge-and-chevron-select-abyssal-sa-one-top-10-startup-companies-worldwide-oil-gas-technology) — `en`, 221 tokens, 0 env hits
8. [https://venture-catalysts.com/content/happy-2015-and-bring-it](https://venture-catalysts.com/content/happy-2015-and-bring-it) — `en`, 257 tokens, 0 env hits
9. [https://venture-catalysts.com/content/you-can-find-way-or-you-can-find-excuse](https://venture-catalysts.com/content/you-can-find-way-or-you-can-find-excuse) — `en`, 685 tokens, 2 env hits — keywords: `environment`×2
10. [https://venture-catalysts.com/content/abyssal-acquired-ocean-infinity](https://venture-catalysts.com/content/abyssal-acquired-ocean-infinity) — `en`, 250 tokens, 1 env hits — keywords: `sustainable`×1
11. [https://venture-catalysts.com/content/immunethep-uma-vacina-que-combate-amea%C3%A7a-das-bact%C3%A9rias-nos-beb%C3%A9s](https://venture-catalysts.com/content/immunethep-uma-vacina-que-combate-amea%C3%A7a-das-bact%C3%A9rias-nos-beb%C3%A9s) — `en`, 101 tokens, 0 env hits
12. [https://venture-catalysts.com/content/abyssal-unveils-its-new-abyssal-operating-system-rovs-and-real-time-operations](https://venture-catalysts.com/content/abyssal-unveils-its-new-abyssal-operating-system-rovs-and-real-time-operations) — `en`, 85 tokens, 0 env hits
13. [https://venture-catalysts.com/content/immunethep-succefully-closes-first-round-investment](https://venture-catalysts.com/content/immunethep-succefully-closes-first-round-investment) — `en`, 381 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waste` × 2
- `environment` × 2
- `air` × 1
- `wasting` × 1
- `sustainable` × 1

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
