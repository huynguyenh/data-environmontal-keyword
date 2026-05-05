# Word Count Report: https://ampverse.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,759
- **env_word_count:** 9
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://ampverse.com/](https://ampverse.com/)

## Sources cited (pages crawled)

1. [https://ampverse.com/](https://ampverse.com/) — `en`, 925 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://ampverse.com/about](https://ampverse.com/about) — `en`, 393 tokens, 0 env hits
3. [https://ampverse.com/developing-tech-enabled-products](https://ampverse.com/developing-tech-enabled-products) — `en`, 179 tokens, 0 env hits
4. [https://ampverse.com/blogs/kfc-x-ampverse-shortlisted-at-next-awards-philippines-2025](https://ampverse.com/blogs/kfc-x-ampverse-shortlisted-at-next-awards-philippines-2025) — `en`, 229 tokens, 0 env hits
5. [https://ampverse.com/blogs/bacon-time-welcomes-c-vitt-for-rpl-winter-2025](https://ampverse.com/blogs/bacon-time-welcomes-c-vitt-for-rpl-winter-2025) — `en`, 169 tokens, 1 env hits — keywords: `energy`×1
6. [https://ampverse.com/blogs/ampverse-pixel-launches-to-build-portfolio-of-own-gaming-communities-create-virtual-gaming-branded-experiences](https://ampverse.com/blogs/ampverse-pixel-launches-to-build-portfolio-of-own-gaming-communities-create-virtual-gaming-branded-experiences) — `en`, 683 tokens, 2 env hits — keywords: `environments`×1, `sustainable`×1
7. [https://ampverse.com/portfolio-bacon-time](https://ampverse.com/portfolio-bacon-time) — `en`, 591 tokens, 0 env hits
8. [https://ampverse.com/blogs/ampverse-2025-milestones-and-highlights](https://ampverse.com/blogs/ampverse-2025-milestones-and-highlights) — `en`, 452 tokens, 0 env hits
9. [https://ampverse.com/portfolio-college-rivals](https://ampverse.com/portfolio-college-rivals) — `en`, 422 tokens, 1 env hits — keywords: `environment`×1
10. [https://ampverse.com/security](https://ampverse.com/security) — `en`, 611 tokens, 2 env hits — keywords: `environment`×2
11. [https://ampverse.com/blogs/ampverse-wins-most-innovative-use-of-gamification-in-a-campaign-at-next-awards-philippines-2025](https://ampverse.com/blogs/ampverse-wins-most-innovative-use-of-gamification-in-a-campaign-at-next-awards-philippines-2025) — `en`, 307 tokens, 0 env hits
12. [https://ampverse.com/portfolio-mith](https://ampverse.com/portfolio-mith) — `en`, 925 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://ampverse.com/ampverse-privacy-policy](https://ampverse.com/ampverse-privacy-policy) — `en`, 588 tokens, 0 env hits
14. [https://ampverse.com/blogs/the-ampverse-playbook-your-definitive-guide-to-gaming-in-southeast-asia](https://ampverse.com/blogs/the-ampverse-playbook-your-definitive-guide-to-gaming-in-southeast-asia) — `en`, 582 tokens, 0 env hits
15. [https://ampverse.com/blogs/pioneering-gaming-influencer-ecosystem-in-southeast-asia](https://ampverse.com/blogs/pioneering-gaming-influencer-ecosystem-in-southeast-asia) — `en`, 703 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `environment` × 4
- `sustainable` × 3
- `energy` × 1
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
