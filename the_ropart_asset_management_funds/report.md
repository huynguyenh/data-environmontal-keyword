# Word Count Report: https://www.ropartfunds.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,461
- **env_word_count:** 14
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `en` → [https://ropartfunds.com/](https://ropartfunds.com/)

## Sources cited (pages crawled)

1. [https://ropartfunds.com/](https://ropartfunds.com/) — `en`, 2,778 tokens, 2 env hits — keywords: `sustainable`×2
2. [https://ropartfunds.com/todd-a-goergen-interviews-brooke-shields-at-dgh-security-token-summit](https://ropartfunds.com/todd-a-goergen-interviews-brooke-shields-at-dgh-security-token-summit) — `en`, 313 tokens, 0 env hits
3. [https://ropartfunds.com/todd-a-goergen-speaks-at-investopia-conference-2023-in-abu-dhabi](https://ropartfunds.com/todd-a-goergen-speaks-at-investopia-conference-2023-in-abu-dhabi) — `en`, 748 tokens, 7 env hits — keywords: `sustainable`×2, `environmental`×2, `sustainability`×1, `preservation`×1, `environment`×1
4. [https://ropartfunds.com/brooke-shields-make-international-casper-association-and-wisekey-unveil-first-secure-nft-minted-from-space-featuring-shields-digital-imagery](https://ropartfunds.com/brooke-shields-make-international-casper-association-and-wisekey-unveil-first-secure-nft-minted-from-space-featuring-shields-digital-imagery) — `en`, 1,211 tokens, 2 env hits — keywords: `environmentally`×1, `environments`×1
5. [https://ropartfunds.com/realized-investments](https://ropartfunds.com/realized-investments) — `en`, 1,049 tokens, 3 env hits — keywords: `environmental`×2, `landscaping`×1
6. [https://ropartfunds.com/todd-a-goergen-interviews-brock-pierce-at-blockchain-hub-davos](https://ropartfunds.com/todd-a-goergen-interviews-brock-pierce-at-blockchain-hub-davos) — `en`, 325 tokens, 0 env hits
7. [https://ropartfunds.com/ownera-announces-20m-series-a-financing-including-j-p-morgan-and-lrc-group](https://ropartfunds.com/ownera-announces-20m-series-a-financing-including-j-p-morgan-and-lrc-group) — `en`, 602 tokens, 0 env hits
8. [https://ropartfunds.com/news](https://ropartfunds.com/news) — `en`, 407 tokens, 0 env hits
9. [https://ropartfunds.com/tooltip](https://ropartfunds.com/tooltip) — `en`, 4 tokens, 0 env hits
10. [https://ropartfunds.com/realized-investments/vericenter](https://ropartfunds.com/realized-investments/vericenter) — `nl`, 4 tokens, 0 env hits
11. [https://ropartfunds.com/realized-investments/visalus-2](https://ropartfunds.com/realized-investments/visalus-2) — `lv`, 4 tokens, 0 env hits
12. [https://ropartfunds.com/realized-investments/office-2](https://ropartfunds.com/realized-investments/office-2) — `en`, 4 tokens, 0 env hits
13. [https://ropartfunds.com/realized-investments/deertech-2](https://ropartfunds.com/realized-investments/deertech-2) — `nl`, 4 tokens, 0 env hits
14. [https://ropartfunds.com/realized-investments/mediatrust-2](https://ropartfunds.com/realized-investments/mediatrust-2) — `ro`, 4 tokens, 0 env hits
15. [https://ropartfunds.com/realized-investments/mediatrust-3](https://ropartfunds.com/realized-investments/mediatrust-3) — `ro`, 4 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 4
- `environmental` × 4
- `sustainability` × 1
- `preservation` × 1
- `environment` × 1
- `environmentally` × 1
- `environments` × 1
- `landscaping` × 1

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
