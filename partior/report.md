# Word Count Report: https://www.partior.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,052
- **env_word_count:** 6
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://partior.com/](https://partior.com/)

## Sources cited (pages crawled)

1. [https://partior.com/](https://partior.com/) — `en`, 634 tokens, 0 env hits
2. [https://partior.com/about-us/our-team](https://partior.com/about-us/our-team) — `en`, 55 tokens, 0 env hits
3. [https://partior.com/about-us/our-story](https://partior.com/about-us/our-story) — `en`, 471 tokens, 0 env hits
4. [https://partior.com/solutions/partior-fx](https://partior.com/solutions/partior-fx) — `en`, 650 tokens, 0 env hits
5. [https://partior.com/solutions/partior-payments](https://partior.com/solutions/partior-payments) — `en`, 660 tokens, 1 env hits — keywords: `preserving`×1
6. [https://partior.com/news-and-insights/nh-nonghyup-bank-pilots-blockchain-based-cross-border-payments-with-partior](https://partior.com/news-and-insights/nh-nonghyup-bank-pilots-blockchain-based-cross-border-payments-with-partior) — `en`, 609 tokens, 1 env hits — keywords: `environment`×1
7. [https://partior.com/news-and-insights/sbi-shinsei-bank-partior-and-decurret-dcp-agree-to-launch-full-scale-study-on-foreign-currency-transactions-using-tokenised-deposits](https://partior.com/news-and-insights/sbi-shinsei-bank-partior-and-decurret-dcp-agree-to-launch-full-scale-study-on-foreign-currency-transactions-using-tokenised-deposits) — `en`, 638 tokens, 2 env hits — keywords: `environments`×1, `environment`×1
8. [https://partior.com/news-and-insights](https://partior.com/news-and-insights) — `en`, 550 tokens, 0 env hits
9. [https://partior.com/news-and-insights/deutsche-bank-conducts-first-euro-transaction-via-blockchain](https://partior.com/news-and-insights/deutsche-bank-conducts-first-euro-transaction-via-blockchain) — `en`, 631 tokens, 0 env hits
10. [https://partior.com/news-and-insights/partior-partners-with-koreas-nonghyup-bank-to-enhance-cross-border-payments-with-blockchain-technology](https://partior.com/news-and-insights/partior-partners-with-koreas-nonghyup-bank-to-enhance-cross-border-payments-with-blockchain-technology) — `en`, 402 tokens, 0 env hits
11. [https://partior.com/team-leadership/humphrey-valenbreder](https://partior.com/team-leadership/humphrey-valenbreder) — `en`, 153 tokens, 1 env hits — keywords: `environments`×1
12. [https://partior.com/team-leadership/edward-budd](https://partior.com/team-leadership/edward-budd) — `en`, 113 tokens, 0 env hits
13. [https://partior.com/team-leadership/chris-ashe](https://partior.com/team-leadership/chris-ashe) — `en`, 190 tokens, 0 env hits
14. [https://partior.com/team-leadership/vivien-yao](https://partior.com/team-leadership/vivien-yao) — `en`, 141 tokens, 0 env hits
15. [https://partior.com/team-leadership/patrick-ellis-2](https://partior.com/team-leadership/patrick-ellis-2) — `en`, 155 tokens, 1 env hits — keywords: `environments`×1

## Env-word breakdown (matched, in original language)

- `environments` × 3
- `environment` × 2
- `preserving` × 1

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
