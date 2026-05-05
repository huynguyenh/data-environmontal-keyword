# Word Count Report: https://www.wiharper.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,930
- **env_word_count:** 35
- **env_orientation_raw:** 1.19%

## Multi-language alternates declared by site

- `en` → [https://wiharper.com/](https://wiharper.com/)
- `zh` → [https://wiharper.com/?lang=zh-hant](https://wiharper.com/?lang=zh-hant)

## Sources cited (pages crawled)

1. [https://wiharper.com/](https://wiharper.com/) — `en`, 439 tokens, 3 env hits — keywords: `sustainability`×2, `energy`×1
2. [https://wiharper.com/our-companies?sector=sustainability](https://wiharper.com/our-companies?sector=sustainability) — `en`, 24 tokens, 1 env hits — keywords: `sustainability`×1
3. [https://wiharper.com/about](https://wiharper.com/about) — `en`, 372 tokens, 2 env hits — keywords: `sustainability`×1, `sustainable`×1
4. [https://wiharper.com/wi-harper-group-backed-roadzen-joins-ai-alliance-as-founding-member-to-advance-responsible-ai-2](https://wiharper.com/wi-harper-group-backed-roadzen-joins-ai-alliance-as-founding-member-to-advance-responsible-ai-2) — `en`, 352 tokens, 0 env hits
5. [https://wiharper.com/?lang=zh-hant](https://wiharper.com/?lang=zh-hant) — `ko`, 20 tokens, 0 env hits
6. [https://wiharper.com/%e6%8a%95%e8%b3%87-%e7%b5%84%e5%90%88?lang=zh-hant?sector=sustainability](https://wiharper.com/%e6%8a%95%e8%b3%87-%e7%b5%84%e5%90%88?lang=zh-hant?sector=sustainability) — `en`, 23 tokens, 1 env hits — keywords: `sustainability`×1
7. [https://wiharper.com/wi-harper-group-hosts-2024-shareholders-meeting-in-historic-tainan-global-ai-and-energy-focus-unites-industry-leaders-and-experts-worldwide](https://wiharper.com/wi-harper-group-hosts-2024-shareholders-meeting-in-historic-tainan-global-ai-and-energy-focus-unites-industry-leaders-and-experts-worldwide) — `en`, 793 tokens, 16 env hits — keywords: `energy`×10, `sustainable`×4, `climate`×1, `sustainability`×1
8. [https://wiharper.com/our-companies?sector=deeptech](https://wiharper.com/our-companies?sector=deeptech) — `en`, 23 tokens, 1 env hits — keywords: `sustainability`×1
9. [https://wiharper.com/news](https://wiharper.com/news) — `en`, 382 tokens, 2 env hits — keywords: `energy`×2
10. [https://wiharper.com/our-companies?sector=semiconductor](https://wiharper.com/our-companies?sector=semiconductor) — `en`, 24 tokens, 1 env hits — keywords: `sustainability`×1
11. [https://wiharper.com/our-companies?sector=ai](https://wiharper.com/our-companies?sector=ai) — `en`, 23 tokens, 1 env hits — keywords: `sustainability`×1
12. [https://wiharper.com/our-companies?sector=biotech](https://wiharper.com/our-companies?sector=biotech) — `en`, 27 tokens, 1 env hits — keywords: `sustainability`×1
13. [https://wiharper.com/our-companies?sector=enterprise-en](https://wiharper.com/our-companies?sector=enterprise-en) — `en`, 23 tokens, 1 env hits — keywords: `sustainability`×1
14. [https://wiharper.com/our-companies?sector=healthcare-en](https://wiharper.com/our-companies?sector=healthcare-en) — `en`, 26 tokens, 1 env hits — keywords: `sustainability`×1
15. [https://wiharper.com/alpha-ring-rolls-out-alpha-e-educational-fusion-device-in-both-us-and-europe](https://wiharper.com/alpha-ring-rolls-out-alpha-e-educational-fusion-device-in-both-us-and-europe) — `en`, 379 tokens, 4 env hits — keywords: `energy`×2, `environments`×2

## Env-word breakdown (matched, in original language)

- `energy` × 15
- `sustainability` × 12
- `sustainable` × 5
- `environments` × 2
- `climate` × 1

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
