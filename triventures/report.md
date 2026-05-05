# Word Count Report: https://www.triventures.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,607
- **env_word_count:** 5
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://triventures.vc/](https://triventures.vc/)

## Sources cited (pages crawled)

1. [https://triventures.vc/](https://triventures.vc/) — `en`, 520 tokens, 0 env hits
2. [https://triventures.vc/about](https://triventures.vc/about) — `en`, 177 tokens, 0 env hits
3. [https://triventures.vc/silicon-valley-iot-security-startup-with-a-mission-to-cure-iot-healthcare-life-or-death-mission](https://triventures.vc/silicon-valley-iot-security-startup-with-a-mission-to-cure-iot-healthcare-life-or-death-mission) — `en`, 520 tokens, 0 env hits
4. [https://triventures.vc/fda-names-flatiron-healths-amy-abernethy-as-deputy-commissioner](https://triventures.vc/fda-names-flatiron-healths-amy-abernethy-as-deputy-commissioner) — `en`, 520 tokens, 0 env hits
5. [https://triventures.vc/fda-names-flatiron-healths-amy-abernethy-as-deputy-commissioner-2](https://triventures.vc/fda-names-flatiron-healths-amy-abernethy-as-deputy-commissioner-2) — `en`, 520 tokens, 0 env hits
6. [https://triventures.vc/tailormed-is-on-a-mission-to-end-financial-toxicity-bad-debt](https://triventures.vc/tailormed-is-on-a-mission-to-end-financial-toxicity-bad-debt) — `en`, 520 tokens, 0 env hits
7. [https://triventures.vc/joint-study-with-leading-us-hospital-to-assess-impact-of-feelbetters-precision-population-health-platform-on-polypharmacy-patient-management](https://triventures.vc/joint-study-with-leading-us-hospital-to-assess-impact-of-feelbetters-precision-population-health-platform-on-polypharmacy-patient-management) — `en`, 520 tokens, 0 env hits
8. [https://triventures.vc/brightside-health-earns-the-joint-commissions-gold-seal-of-approval](https://triventures.vc/brightside-health-earns-the-joint-commissions-gold-seal-of-approval) — `en`, 520 tokens, 0 env hits
9. [https://triventures.vc/team](https://triventures.vc/team) — `en`, 86 tokens, 0 env hits
10. [https://triventures.vc/partners](https://triventures.vc/partners) — `en`, 135 tokens, 0 env hits
11. [https://triventures.vc/updates](https://triventures.vc/updates) — `en`, 6,663 tokens, 5 env hits — keywords: `toxicity`×3, `preserved`×1, `air`×1
12. [https://triventures.vc/portfolio](https://triventures.vc/portfolio) — `en`, 346 tokens, 0 env hits
13. [https://triventures.vc/under-armour-is-now-the-largest-digital-health-and-fitness-company-on-earth](https://triventures.vc/under-armour-is-now-the-largest-digital-health-and-fitness-company-on-earth) — `en`, 520 tokens, 0 env hits
14. [https://triventures.vc/under-armour-is-now-the-largest-digital-health-and-fitness-company-on-earth-2](https://triventures.vc/under-armour-is-now-the-largest-digital-health-and-fitness-company-on-earth-2) — `en`, 520 tokens, 0 env hits
15. [https://triventures.vc/clinical-leakage-prevention-company-colospan-raises-7-7m](https://triventures.vc/clinical-leakage-prevention-company-colospan-raises-7-7m) — `en`, 520 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `toxicity` × 3
- `preserved` × 1
- `air` × 1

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
