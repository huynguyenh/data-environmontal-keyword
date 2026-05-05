# Word Count Report: https://www.standardcrypto.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 32,012
- **env_word_count:** 21
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://standardvc.com/](https://standardvc.com/)

## Sources cited (pages crawled)

1. [https://standardvc.com/](https://standardvc.com/) — `en`, 51 tokens, 0 env hits
2. [https://standardvc.com/thoughts](https://standardvc.com/thoughts) — `en`, 387 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://standardvc.com/team](https://standardvc.com/team) — `en`, 122 tokens, 0 env hits
4. [https://standardvc.com/info](https://standardvc.com/info) — `en`, 19 tokens, 0 env hits
5. [https://standardvc.com/portfolio](https://standardvc.com/portfolio) — `en`, 76 tokens, 0 env hits
6. [https://standardvc.com/disclosures](https://standardvc.com/disclosures) — `en`, 3,149 tokens, 0 env hits
7. [https://standardvc.com/agm2023](https://standardvc.com/agm2023) — `en`, 7 tokens, 0 env hits
8. [https://standardvc.com/thoughts/a-few-predictions](https://standardvc.com/thoughts/a-few-predictions) — `en`, 1,086 tokens, 3 env hits — keywords: `solar`×1, `environmental`×1, `sustainable`×1
9. [https://standardvc.com/thoughts/a-q-a-with-hilmar-of-ccp](https://standardvc.com/thoughts/a-q-a-with-hilmar-of-ccp) — `en`, 4,712 tokens, 2 env hits — keywords: `natural`×1, `energy`×1
10. [https://standardvc.com/thoughts/a-q-a-with-rune-christensen-of-makerdao](https://standardvc.com/thoughts/a-q-a-with-rune-christensen-of-makerdao) — `en`, 3,114 tokens, 3 env hits — keywords: `sustainable`×3
11. [https://standardvc.com/thoughts/a-q-a-with-sandeep-naiwal](https://standardvc.com/thoughts/a-q-a-with-sandeep-naiwal) — `en`, 5,591 tokens, 2 env hits — keywords: `wasting`×1, `environment`×1
12. [https://standardvc.com/thoughts/a-q-a-with-steven-goldfeder](https://standardvc.com/thoughts/a-q-a-with-steven-goldfeder) — `en`, 9,939 tokens, 9 env hits — keywords: `environment`×4, `sustainability`×2, `natural`×1, `conserving`×1, `conserve`×1
13. [https://standardvc.com/thoughts/axiom](https://standardvc.com/thoughts/axiom) — `en`, 780 tokens, 0 env hits
14. [https://standardvc.com/thoughts/batching-and-reviewing-ethereum-nft-transactions](https://standardvc.com/thoughts/batching-and-reviewing-ethereum-nft-transactions) — `en`, 1,082 tokens, 0 env hits
15. [https://standardvc.com/thoughts/bitcoin-is-dead-long-live-bitcoin](https://standardvc.com/thoughts/bitcoin-is-dead-long-live-bitcoin) — `en`, 1,897 tokens, 1 env hits — keywords: `energy`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 5
- `environment` × 5
- `natural` × 2
- `energy` × 2
- `sustainability` × 2
- `solar` × 1
- `environmental` × 1
- `wasting` × 1
- `conserving` × 1
- `conserve` × 1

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
