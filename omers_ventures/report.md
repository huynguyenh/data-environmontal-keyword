# Word Count Report: https://www.omersventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,037
- **env_word_count:** 22
- **env_orientation_raw:** 0.20%

## Multi-language alternates declared by site

- `en` → [https://omersventures.com/](https://omersventures.com/)

## Sources cited (pages crawled)

1. [https://omersventures.com/](https://omersventures.com/) — `en`, 184 tokens, 0 env hits
2. [https://omersventures.com/news](https://omersventures.com/news) — `en`, 184 tokens, 0 env hits
3. [https://omersventures.com/team](https://omersventures.com/team) — `en`, 129 tokens, 0 env hits
4. [https://omersventures.com/companies](https://omersventures.com/companies) — `en`, 99 tokens, 0 env hits
5. [https://omersventures.com/news/navigating-an-unpredictable-world](https://omersventures.com/news/navigating-an-unpredictable-world) — `en`, 1,036 tokens, 7 env hits — keywords: `energy`×2, `climate`×1, `environmental`×1, `carbon`×1, `waterloo`×1, `environment`×1
6. [https://omersventures.com/news/the-rise-of-institutional-world-models](https://omersventures.com/news/the-rise-of-institutional-world-models) — `en`, 2,016 tokens, 7 env hits — keywords: `environments`×3, `climate`×2, `energy`×2
7. [https://omersventures.com/news/why-we-invested-in-octaura-the-modern-exchange-for-the-credit-markets](https://omersventures.com/news/why-we-invested-in-octaura-the-modern-exchange-for-the-credit-markets) — `en`, 1,127 tokens, 0 env hits
8. [https://omersventures.com/news/the-shape-of-the-ai-boom-is-shale](https://omersventures.com/news/the-shape-of-the-ai-boom-is-shale) — `en`, 1,219 tokens, 7 env hits — keywords: `energy`×2, `carbon`×2, `natural`×1, `solar`×1, `climate`×1
9. [https://omersventures.com/news/the-future-of-payments-a-look-at-the-stablecoin](https://omersventures.com/news/the-future-of-payments-a-look-at-the-stablecoin) — `en`, 733 tokens, 0 env hits
10. [https://omersventures.com/news/the-next-frontier-in-recruiting-and-talent-acquisition](https://omersventures.com/news/the-next-frontier-in-recruiting-and-talent-acquisition) — `en`, 998 tokens, 0 env hits
11. [https://omersventures.com/team/saar-pikar](https://omersventures.com/team/saar-pikar) — `en`, 396 tokens, 1 env hits — keywords: `energy`×1
12. [https://omersventures.com/team/henry-gladwyn](https://omersventures.com/team/henry-gladwyn) — `en`, 459 tokens, 0 env hits
13. [https://omersventures.com/team/brian-kobus](https://omersventures.com/team/brian-kobus) — `en`, 915 tokens, 0 env hits
14. [https://omersventures.com/team/eugene-lee](https://omersventures.com/team/eugene-lee) — `en`, 791 tokens, 0 env hits
15. [https://omersventures.com/team/laura-lenz](https://omersventures.com/team/laura-lenz) — `en`, 751 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 7
- `climate` × 4
- `carbon` × 3
- `environments` × 3
- `environmental` × 1
- `waterloo` × 1
- `environment` × 1
- `natural` × 1
- `solar` × 1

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
