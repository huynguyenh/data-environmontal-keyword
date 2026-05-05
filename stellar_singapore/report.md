# Word Count Report: https://www.histellar.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,276
- **env_word_count:** 3
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://histellar.com/](https://histellar.com/)

## Sources cited (pages crawled)

1. [https://histellar.com/](https://histellar.com/) — `en`, 5 tokens, 0 env hits
2. [https://histellar.com/company/about-us](https://histellar.com/company/about-us) — `en`, 318 tokens, 0 env hits
3. [https://histellar.com/post/6-reasons-why-you-need-a-data-protection-officer-its-not-just-about-satisfying-regulation](https://histellar.com/post/6-reasons-why-you-need-a-data-protection-officer-its-not-just-about-satisfying-regulation) — `en`, 1,031 tokens, 0 env hits
4. [https://histellar.com/post/boi-reporting-blocked-what-businesses-need-to-know-about-the-nationwide-cta-injunction](https://histellar.com/post/boi-reporting-blocked-what-businesses-need-to-know-about-the-nationwide-cta-injunction) — `en`, 886 tokens, 2 env hits — keywords: `erode`×1, `preserving`×1
5. [https://histellar.com/post/data-protection-officer-role-responsibilities](https://histellar.com/post/data-protection-officer-role-responsibilities) — `en`, 1,154 tokens, 1 env hits — keywords: `water`×1
6. [https://histellar.com/post/everything-you-need-to-know-about-data-protection-for-singapore-companies-in-one-year](https://histellar.com/post/everything-you-need-to-know-about-data-protection-for-singapore-companies-in-one-year) — `en`, 588 tokens, 0 env hits
7. [https://histellar.com/post/whats-the-new-acra-2024-bill-about](https://histellar.com/post/whats-the-new-acra-2024-bill-about) — `en`, 1,122 tokens, 0 env hits
8. [https://histellar.com/us/services/incorporation](https://histellar.com/us/services/incorporation) — `en`, 1,270 tokens, 0 env hits
9. [https://histellar.com/us/services/incorporation/start-business](https://histellar.com/us/services/incorporation/start-business) — `en`, 24 tokens, 0 env hits
10. [https://histellar.com/us/services/accounting](https://histellar.com/us/services/accounting) — `en`, 1,045 tokens, 0 env hits
11. [https://histellar.com/us/services/compliance-and-registered-agent](https://histellar.com/us/services/compliance-and-registered-agent) — `en`, 1,038 tokens, 0 env hits
12. [https://histellar.com/us/services/tax-preparation](https://histellar.com/us/services/tax-preparation) — `en`, 1,026 tokens, 0 env hits
13. [https://histellar.com/us/services/bank-account](https://histellar.com/us/services/bank-account) — `en`, 894 tokens, 0 env hits
14. [https://histellar.com/us/services/payroll](https://histellar.com/us/services/payroll) — `en`, 874 tokens, 0 env hits
15. [https://histellar.com/us/services/virtual-business-address-and-digital-mailroom](https://histellar.com/us/services/virtual-business-address-and-digital-mailroom) — `en`, 1,001 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `erode` × 1
- `preserving` × 1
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
