# Word Count Report: https://www.nascent.xyz

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 22,722
- **env_word_count:** 10
- **env_orientation_raw:** 0.04%

## Sources cited (pages crawled)

1. [https://nascent.xyz/](https://nascent.xyz/) — `en`, 246 tokens, 0 env hits
2. [https://nascent.xyz/idea/security-budgets-and-the-bounty-flywheel](https://nascent.xyz/idea/security-budgets-and-the-bounty-flywheel) — `en`, 2,568 tokens, 0 env hits
3. [https://nascent.xyz/idea/youre-writing-require-statements-wrong](https://nascent.xyz/idea/youre-writing-require-statements-wrong) — `en`, 2,274 tokens, 0 env hits
4. [https://nascent.xyz/idea/why-defi-is-broken-and-how-to-fix-it-pt-1-oracle-free-protocols](https://nascent.xyz/idea/why-defi-is-broken-and-how-to-fix-it-pt-1-oracle-free-protocols) — `en`, 2,768 tokens, 0 env hits
5. [https://nascent.xyz/idea/from-defi-to-neofi](https://nascent.xyz/idea/from-defi-to-neofi) — `en`, 2,451 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://nascent.xyz/ideas](https://nascent.xyz/ideas) — `en`, 32 tokens, 0 env hits
7. [https://nascent.xyz/portfolio](https://nascent.xyz/portfolio) — `en`, 68 tokens, 0 env hits
8. [https://nascent.xyz/idea/cryptos-airtag-moment](https://nascent.xyz/idea/cryptos-airtag-moment) — `en`, 2,327 tokens, 0 env hits
9. [https://nascent.xyz/team](https://nascent.xyz/team) — `en`, 803 tokens, 0 env hits
10. [https://nascent.xyz/idea/a-new-chapter-for-finance](https://nascent.xyz/idea/a-new-chapter-for-finance) — `en`, 843 tokens, 1 env hits — keywords: `waste`×1
11. [https://nascent.xyz/idea/aquaponic-yield-farming](https://nascent.xyz/idea/aquaponic-yield-farming) — `en`, 2,267 tokens, 8 env hits — keywords: `sustainable`×2, `water`×2, `natural`×2, `waste`×1, `externalities`×1
12. [https://nascent.xyz/idea/deth-of-ethereum](https://nascent.xyz/idea/deth-of-ethereum) — `en`, 1,979 tokens, 0 env hits
13. [https://nascent.xyz/idea/introducing-nascent-security](https://nascent.xyz/idea/introducing-nascent-security) — `en`, 899 tokens, 0 env hits
14. [https://nascent.xyz/idea/introducing-pyrometer](https://nascent.xyz/idea/introducing-pyrometer) — `en`, 1,229 tokens, 0 env hits
15. [https://nascent.xyz/idea/pyrometer-enters-beta](https://nascent.xyz/idea/pyrometer-enters-beta) — `en`, 1,968 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 3
- `waste` × 2
- `water` × 2
- `natural` × 2
- `externalities` × 1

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
