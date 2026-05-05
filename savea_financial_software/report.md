# Word Count Report: https://www.savea.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,898
- **env_word_count:** 4
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://savea.com/](https://savea.com/)

## Sources cited (pages crawled)

1. [https://savea.com/](https://savea.com/) — `en`, 820 tokens, 0 env hits
2. [https://savea.com/about-us](https://savea.com/about-us) — `en`, 1,174 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://savea.com/our-product](https://savea.com/our-product) — `en`, 614 tokens, 0 env hits
4. [https://savea.com/insights](https://savea.com/insights) — `en`, 969 tokens, 1 env hits — keywords: `climate`×1
5. [https://savea.com/get-started](https://savea.com/get-started) — `en`, 26 tokens, 0 env hits
6. [https://savea.com/price-list](https://savea.com/price-list) — `en`, 41 tokens, 0 env hits
7. [https://savea.com/redemption-gate-policy](https://savea.com/redemption-gate-policy) — `en`, 293 tokens, 0 env hits
8. [https://savea.com/insights/a-brief-introduction-to-german-wine](https://savea.com/insights/a-brief-introduction-to-german-wine) — `en`, 592 tokens, 1 env hits — keywords: `natural`×1
9. [https://savea.com/insights/a-picture-is-worth-a-thousand-wines](https://savea.com/insights/a-picture-is-worth-a-thousand-wines) — `en`, 650 tokens, 0 env hits
10. [https://savea.com/insights/diversification-in-the-crypto-era-how-tokenized-wine-offers-stability](https://savea.com/insights/diversification-in-the-crypto-era-how-tokenized-wine-offers-stability) — `en`, 663 tokens, 0 env hits
11. [https://savea.com/insights/elbows-up-the-dos-and-donts-of-wine-portfolio-tasting-for-beginners](https://savea.com/insights/elbows-up-the-dos-and-donts-of-wine-portfolio-tasting-for-beginners) — `en`, 766 tokens, 0 env hits
12. [https://savea.com/insights/fine-wine-is-showing-early-signs-of-strength-is-this-the-start-of-a-turn](https://savea.com/insights/fine-wine-is-showing-early-signs-of-strength-is-this-the-start-of-a-turn) — `en`, 878 tokens, 1 env hits — keywords: `environment`×1
13. [https://savea.com/insights/fine-wines-investment-potential----an-underutilized-asset-class](https://savea.com/insights/fine-wines-investment-potential----an-underutilized-asset-class) — `en`, 1,112 tokens, 0 env hits
14. [https://savea.com/insights/from-hodling-to-sipping-why-tokenized-wine-could-be-the-next-big-thing-for-crypto-natives](https://savea.com/insights/from-hodling-to-sipping-why-tokenized-wine-could-be-the-next-big-thing-for-crypto-natives) — `en`, 625 tokens, 0 env hits
15. [https://savea.com/insights/from-nfts-to-fine-wine-exploring-the-next-frontier-of-tokenized-assets](https://savea.com/insights/from-nfts-to-fine-wine-exploring-the-next-frontier-of-tokenized-assets) — `en`, 675 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 1
- `climate` × 1
- `natural` × 1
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
