# Word Count Report: https://www.bca.fund

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,329
- **env_word_count:** 2
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://bca.fund/](https://bca.fund/)

## Sources cited (pages crawled)

1. [https://bca.fund/](https://bca.fund/) — `en`, 674 tokens, 0 env hits
2. [https://bca.fund/about](https://bca.fund/about) — `en`, 324 tokens, 0 env hits
3. [https://bca.fund/about/regulation](https://bca.fund/about/regulation) — `en`, 452 tokens, 0 env hits
4. [https://bca.fund/about/leadership](https://bca.fund/about/leadership) — `en`, 1,210 tokens, 0 env hits
5. [https://bca.fund/european-commission-regulatory-environment-for-consumer-fintech](https://bca.fund/european-commission-regulatory-environment-for-consumer-fintech) — `en`, 223 tokens, 2 env hits — keywords: `environment`×2
6. [https://bca.fund/why-the-us-security-exchange-commissions-approval-of-a-cryptocurrency-backed-etf-will-be-so-important](https://bca.fund/why-the-us-security-exchange-commissions-approval-of-a-cryptocurrency-backed-etf-will-be-so-important) — `en`, 236 tokens, 0 env hits
7. [https://bca.fund/are-icos-subject-to-the-usual-securities-law-according-to-the-australian-securities-and-investment-commission](https://bca.fund/are-icos-subject-to-the-usual-securities-law-according-to-the-australian-securities-and-investment-commission) — `en`, 207 tokens, 0 env hits
8. [https://bca.fund/we-have-heard-of-banking-the-unbanked-but-what-about-unbanking-the-banked](https://bca.fund/we-have-heard-of-banking-the-unbanked-but-what-about-unbanking-the-banked) — `en`, 367 tokens, 0 env hits
9. [https://bca.fund/blockchain-assets-pty-ltd%e2%80%8a-%e2%80%8asubmission-to-australian-treasurys-review-into-initial-coin-offerings](https://bca.fund/blockchain-assets-pty-ltd%e2%80%8a-%e2%80%8asubmission-to-australian-treasurys-review-into-initial-coin-offerings) — `en`, 144 tokens, 0 env hits
10. [https://bca.fund/19h-38m-and-42s-until-the-3rd-bitcoin-halving-event-what-is-this-all-about](https://bca.fund/19h-38m-and-42s-until-the-3rd-bitcoin-halving-event-what-is-this-all-about) — `en`, 313 tokens, 0 env hits
11. [https://bca.fund/57192-2](https://bca.fund/57192-2) — `en`, 359 tokens, 0 env hits
12. [https://bca.fund/fund-performance](https://bca.fund/fund-performance) — `en`, 222 tokens, 0 env hits
13. [https://bca.fund/bitcoin-and-human-rights](https://bca.fund/bitcoin-and-human-rights) — `en`, 275 tokens, 0 env hits
14. [https://bca.fund/ians-writings](https://bca.fund/ians-writings) — `en`, 144 tokens, 0 env hits
15. [https://bca.fund/application-forms](https://bca.fund/application-forms) — `en`, 179 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 2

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
