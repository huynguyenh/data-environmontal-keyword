# Word Count Report: https://www.lumikai.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,051
- **env_word_count:** 1
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://lumikai.com/](https://lumikai.com/)

## Sources cited (pages crawled)

1. [https://lumikai.com/](https://lumikai.com/) — `en`, 26 tokens, 0 env hits
2. [https://lumikai.com/about-us](https://lumikai.com/about-us) — `en`, 235 tokens, 0 env hits
3. [https://lumikai.com/post/lumikai-at-india-ai-impact-summit-2026](https://lumikai.com/post/lumikai-at-india-ai-impact-summit-2026) — `en`, 264 tokens, 0 env hits
4. [https://lumikai.com/post/the-indian-video-game-revolution-history-social-impact-of-gaming-the-indian-female-gamer-unit-e](https://lumikai.com/post/the-indian-video-game-revolution-history-social-impact-of-gaming-the-indian-female-gamer-unit-e) — `en`, 475 tokens, 0 env hits
5. [https://lumikai.com/post/new-on-inc42-media-what-first-time-founders-get-wrong-and-right-about-fundraising](https://lumikai.com/post/new-on-inc42-media-what-first-time-founders-get-wrong-and-right-about-fundraising) — `en`, 177 tokens, 0 env hits
6. [https://lumikai.com/post/how-coronavirus-outbreak-is-impacting-the-gaming-industry-by-salone-sehgal](https://lumikai.com/post/how-coronavirus-outbreak-is-impacting-the-gaming-industry-by-salone-sehgal) — `en`, 856 tokens, 0 env hits
7. [https://lumikai.com/post/building-an-inclusive-environment-in-tech-industry-filterkoffee-podcast](https://lumikai.com/post/building-an-inclusive-environment-in-tech-industry-filterkoffee-podcast) — `en`, 278 tokens, 1 env hits — keywords: `environment`×1
8. [https://lumikai.com/thesis](https://lumikai.com/thesis) — `en`, 132 tokens, 0 env hits
9. [https://lumikai.com/portfolio](https://lumikai.com/portfolio) — `en`, 56 tokens, 0 env hits
10. [https://lumikai.com/blog](https://lumikai.com/blog) — `en`, 552 tokens, 0 env hits
11. [https://lumikai.com/pixels](https://lumikai.com/pixels) — `en`, 1,185 tokens, 0 env hits
12. [https://lumikai.com/people](https://lumikai.com/people) — `en`, 193 tokens, 0 env hits
13. [https://lumikai.com/post/lumikai-featured-in-drake-star-s-top-10-financial-gaming-investors-ytd-2023](https://lumikai.com/post/lumikai-featured-in-drake-star-s-top-10-financial-gaming-investors-ytd-2023) — `en`, 84 tokens, 0 env hits
14. [https://lumikai.com/post/participated-in-seed-round-of-house-of-x-a-platform-allowing-creators-to-launch-their-d2c-brands](https://lumikai.com/post/participated-in-seed-round-of-house-of-x-a-platform-allowing-creators-to-launch-their-d2c-brands) — `en`, 288 tokens, 0 env hits
15. [https://lumikai.com/post/op-ed-could-india-shape-the-future-of-immersive-ar-vr-technology](https://lumikai.com/post/op-ed-could-india-shape-the-future-of-immersive-ar-vr-technology) — `en`, 250 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 1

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
