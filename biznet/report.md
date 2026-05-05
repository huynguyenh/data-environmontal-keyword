# Word Count Report: https://www.biznetnetworks.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** id (primary: `id`)
- **translated:** 0
- **total_word_count:** 16,306
- **env_word_count:** 5
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `id` → [https://biznetnetworks.com/](https://biznetnetworks.com/)

## Sources cited (pages crawled)

1. [https://biznetnetworks.com/](https://biznetnetworks.com/) — `id`, 739 tokens, 0 env hits
2. [https://biznetnetworks.com/company/about-us](https://biznetnetworks.com/company/about-us) — `id`, 3,630 tokens, 0 env hits
3. [https://biznetnetworks.com/id-all-news/id-learn/the-impact-of-internet-speed-on-a-countrys-development](https://biznetnetworks.com/id-all-news/id-learn/the-impact-of-internet-speed-on-a-countrys-development) — `id`, 731 tokens, 1 env hits — keywords: `air`×1
4. [https://biznetnetworks.com/id-en/company/about-us](https://biznetnetworks.com/id-en/company/about-us) — `en`, 3,767 tokens, 0 env hits
5. [https://biznetnetworks.com/id-en/id-en-all-news/id-en-learn/the-impact-of-internet-speed-on-a-countrys-development](https://biznetnetworks.com/id-en/id-en-all-news/id-en-learn/the-impact-of-internet-speed-on-a-countrys-development) — `en`, 672 tokens, 0 env hits
6. [https://biznetnetworks.com/company/technovillage](https://biznetnetworks.com/company/technovillage) — `id`, 463 tokens, 2 env hits — keywords: `recycling`×1, `water`×1
7. [https://biznetnetworks.com/solution/cyber-city](https://biznetnetworks.com/solution/cyber-city) — `id`, 598 tokens, 0 env hits
8. [https://biznetnetworks.com/solution/retailnet](https://biznetnetworks.com/solution/retailnet) — `id`, 443 tokens, 0 env hits
9. [https://biznetnetworks.com/solution/financenet](https://biznetnetworks.com/solution/financenet) — `id`, 477 tokens, 0 env hits
10. [https://biznetnetworks.com/company/foundation](https://biznetnetworks.com/company/foundation) — `id`, 546 tokens, 0 env hits
11. [https://biznetnetworks.com/company/studio](https://biznetnetworks.com/company/studio) — `id`, 696 tokens, 0 env hits
12. [https://biznetnetworks.com/solution/educationnet](https://biznetnetworks.com/solution/educationnet) — `id`, 871 tokens, 0 env hits
13. [https://biznetnetworks.com/solution/internet-service-solution-tool](https://biznetnetworks.com/solution/internet-service-solution-tool) — `id`, 1,210 tokens, 0 env hits
14. [https://biznetnetworks.com/solution/telconet](https://biznetnetworks.com/solution/telconet) — `id`, 448 tokens, 0 env hits
15. [https://biznetnetworks.com/solution/medianet](https://biznetnetworks.com/solution/medianet) — `id`, 1,015 tokens, 2 env hits — keywords: `air`×2

## Env-word breakdown (matched, in original language)

- `air` × 3
- `recycling` × 1
- `water` × 1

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
