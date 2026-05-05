# Word Count Report: https://www.whiteventurecap.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,818
- **env_word_count:** 4
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://whiteventurecap.com/](https://whiteventurecap.com/)

## Sources cited (pages crawled)

1. [https://whiteventurecap.com/](https://whiteventurecap.com/) — `en`, 94 tokens, 1 env hits — keywords: `environment`×1
2. [https://whiteventurecap.com/team](https://whiteventurecap.com/team) — `en`, 357 tokens, 0 env hits
3. [https://whiteventurecap.com/calltoadventure](https://whiteventurecap.com/calltoadventure) — `en`, 827 tokens, 0 env hits
4. [https://whiteventurecap.com/portfolio](https://whiteventurecap.com/portfolio) — `en`, 454 tokens, 1 env hits — keywords: `sustainable`×1
5. [https://whiteventurecap.com/media](https://whiteventurecap.com/media) — `en`, 330 tokens, 0 env hits
6. [https://whiteventurecap.com/home-1](https://whiteventurecap.com/home-1) — `en`, 94 tokens, 1 env hits — keywords: `environment`×1
7. [https://whiteventurecap.com/homepage-backup](https://whiteventurecap.com/homepage-backup) — `en`, 93 tokens, 1 env hits — keywords: `environment`×1
8. [https://whiteventurecap.com/abuts](https://whiteventurecap.com/abuts) — `?`, 0 tokens, 0 env hits
9. [https://whiteventurecap.com/faq](https://whiteventurecap.com/faq) — `en`, 222 tokens, 0 env hits
10. [https://whiteventurecap.com/media/madhusudanan-r-talks-about-starting-up](https://whiteventurecap.com/media/madhusudanan-r-talks-about-starting-up) — `en`, 56 tokens, 0 env hits
11. [https://whiteventurecap.com/media?author=608cc402c8af183cbf4ae423](https://whiteventurecap.com/media?author=608cc402c8af183cbf4ae423) — `en`, 330 tokens, 0 env hits
12. [https://whiteventurecap.com/media/prachi-talks-about-starting-up](https://whiteventurecap.com/media/prachi-talks-about-starting-up) — `en`, 68 tokens, 0 env hits
13. [https://whiteventurecap.com/media/jitendra-gupta-shares-about-starting-up](https://whiteventurecap.com/media/jitendra-gupta-shares-about-starting-up) — `en`, 76 tokens, 0 env hits
14. [https://whiteventurecap.com/media/driffle-raises-34-mn-seed-funding-to-build-gaming-ecommerce-experience](https://whiteventurecap.com/media/driffle-raises-34-mn-seed-funding-to-build-gaming-ecommerce-experience) — `en`, 438 tokens, 0 env hits
15. [https://whiteventurecap.com/media/white-venture-capital-to-back-executives-former-founders-to-build-startups](https://whiteventurecap.com/media/white-venture-capital-to-back-executives-former-founders-to-build-startups) — `en`, 379 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 3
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
