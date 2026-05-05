# Word Count Report: https://goventures.com.mt

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,765
- **env_word_count:** 3
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://goventures.com.mt/](https://goventures.com.mt/)

## Sources cited (pages crawled)

1. [https://goventures.com.mt/](https://goventures.com.mt/) — `en`, 276 tokens, 0 env hits
2. [https://goventures.com.mt/investments](https://goventures.com.mt/investments) — `en`, 338 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://goventures.com.mt/people](https://goventures.com.mt/people) — `en`, 382 tokens, 0 env hits
4. [https://goventures.com.mt/what-we-can-offer](https://goventures.com.mt/what-we-can-offer) — `en`, 250 tokens, 0 env hits
5. [https://goventures.com.mt/what-were-looking-for](https://goventures.com.mt/what-were-looking-for) — `en`, 322 tokens, 0 env hits
6. [https://goventures.com.mt/updates](https://goventures.com.mt/updates) — `en`, 487 tokens, 0 env hits
7. [https://goventures.com.mt/get-in-touch](https://goventures.com.mt/get-in-touch) — `en`, 112 tokens, 0 env hits
8. [https://goventures.com.mt/technology/go-ventures-invests-in-digital-coaching-platform-mindbeat](https://goventures.com.mt/technology/go-ventures-invests-in-digital-coaching-platform-mindbeat) — `en`, 609 tokens, 0 env hits
9. [https://goventures.com.mt/technology/go-ventures-part-of-e41m-investment-in-apple-and-samsung-partner-servify-2](https://goventures.com.mt/technology/go-ventures-part-of-e41m-investment-in-apple-and-samsung-partner-servify-2) — `en`, 416 tokens, 2 env hits — keywords: `ecologically`×1, `climate`×1
10. [https://goventures.com.mt/technology/american-tech-startup-receives-go-ventures-investment](https://goventures.com.mt/technology/american-tech-startup-receives-go-ventures-investment) — `en`, 531 tokens, 0 env hits
11. [https://goventures.com.mt/company-overview](https://goventures.com.mt/company-overview) — `en`, 548 tokens, 0 env hits
12. [https://goventures.com.mt/startup/10-terms-you-need-to-know-to-grow-your-startup](https://goventures.com.mt/startup/10-terms-you-need-to-know-to-grow-your-startup) — `en`, 1,383 tokens, 0 env hits
13. [https://goventures.com.mt/startup/go-ventures-and-tunisie-telecom-host-successful-startup-challenge](https://goventures.com.mt/startup/go-ventures-and-tunisie-telecom-host-successful-startup-challenge) — `en`, 1,562 tokens, 0 env hits
14. [https://goventures.com.mt/founder-chat/founder-chat-daniel-camilleri-of-cyberselves](https://goventures.com.mt/founder-chat/founder-chat-daniel-camilleri-of-cyberselves) — `en`, 746 tokens, 0 env hits
15. [https://goventures.com.mt/founder-chat/founder-chat-max-thake-of-peaq](https://goventures.com.mt/founder-chat/founder-chat-max-thake-of-peaq) — `en`, 803 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 1
- `ecologically` × 1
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
