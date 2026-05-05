# Word Count Report: https://www.rtp.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 17,111
- **env_word_count:** 30
- **env_orientation_raw:** 0.18%

## Multi-language alternates declared by site

- `en` → [https://rtp.vc/](https://rtp.vc/)

## Sources cited (pages crawled)

1. [https://rtp.vc/](https://rtp.vc/) — `en`, 350 tokens, 0 env hits
2. [https://rtp.vc/about-us](https://rtp.vc/about-us) — `en`, 686 tokens, 1 env hits — keywords: `climate`×1
3. [https://rtp.vc/what-investors-think-about-chatgpt](https://rtp.vc/what-investors-think-about-chatgpt) — `en`, 750 tokens, 0 env hits
4. [https://rtp.vc/why-we-invested-in-ahead-health-combining-medical-and-company-building-expertise-to-reimagine-preventative-healthcare](https://rtp.vc/why-we-invested-in-ahead-health-combining-medical-and-company-building-expertise-to-reimagine-preventative-healthcare) — `en`, 720 tokens, 0 env hits
5. [https://rtp.vc/team](https://rtp.vc/team) — `en`, 371 tokens, 0 env hits
6. [https://rtp.vc/our-companies](https://rtp.vc/our-companies) — `en`, 4,466 tokens, 14 env hits — keywords: `climate`×5, `energy`×3, `natural`×2, `carbon`×2, `environments`×1, `air`×1
7. [https://rtp.vc/rtp-global-uk-privacy-policy-2](https://rtp.vc/rtp-global-uk-privacy-policy-2) — `en`, 3,152 tokens, 3 env hits — keywords: `environment`×2, `water`×1
8. [https://rtp.vc/hipp-health-raises-6-2m-to-accelerate-its-ai-native-reimagining-of-behavioural-healthcare](https://rtp.vc/hipp-health-raises-6-2m-to-accelerate-its-ai-native-reimagining-of-behavioural-healthcare) — `en`, 598 tokens, 0 env hits
9. [https://rtp.vc/views-and-news](https://rtp.vc/views-and-news) — `en`, 191 tokens, 0 env hits
10. [https://rtp.vc/tern-group-raises-24m-to-tackle-the-global-healthcare-workforce-shortage-with-ai](https://rtp.vc/tern-group-raises-24m-to-tackle-the-global-healthcare-workforce-shortage-with-ai) — `en`, 568 tokens, 0 env hits
11. [https://rtp.vc/how-to-grow-an-agritech-company](https://rtp.vc/how-to-grow-an-agritech-company) — `en`, 1,868 tokens, 2 env hits — keywords: `climate`×1, `preserving`×1
12. [https://rtp.vc/sdf-joins-forces-with-dbt-labs](https://rtp.vc/sdf-joins-forces-with-dbt-labs) — `en`, 501 tokens, 0 env hits
13. [https://rtp.vc/when-to-hire-a-chief-human-resources-officer](https://rtp.vc/when-to-hire-a-chief-human-resources-officer) — `en`, 849 tokens, 2 env hits — keywords: `environments`×2
14. [https://rtp.vc/3-mistakes-entrepreneurs-can-avoid](https://rtp.vc/3-mistakes-entrepreneurs-can-avoid) — `en`, 1,057 tokens, 0 env hits
15. [https://rtp.vc/our-2025-predictions](https://rtp.vc/our-2025-predictions) — `en`, 984 tokens, 8 env hits — keywords: `climate`×5, `energy`×2, `sustainable`×1

## Env-word breakdown (matched, in original language)

- `climate` × 12
- `energy` × 5
- `environments` × 3
- `natural` × 2
- `carbon` × 2
- `environment` × 2
- `air` × 1
- `water` × 1
- `preserving` × 1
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
