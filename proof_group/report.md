# Word Count Report: https://proofgroup.xyz

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 29,681
- **env_word_count:** 19
- **env_orientation_raw:** 0.06%

## Sources cited (pages crawled)

1. [https://proofgroup.xyz/](https://proofgroup.xyz/) — `en`, 284 tokens, 0 env hits
2. [https://proofgroup.xyz/writing/writing.html](https://proofgroup.xyz/writing/writing.html) — `en`, 308 tokens, 1 env hits — keywords: `conservation`×1
3. [https://proofgroup.xyz/writing/5-unanswered-questions-about-vc-deal-flow.html](https://proofgroup.xyz/writing/5-unanswered-questions-about-vc-deal-flow.html) — `en`, 1,828 tokens, 0 env hits
4. [https://proofgroup.xyz/writing/5-things-ray-dalio-hasn-t-learned-about-crypto-yet.html](https://proofgroup.xyz/writing/5-things-ray-dalio-hasn-t-learned-about-crypto-yet.html) — `en`, 2,200 tokens, 1 env hits — keywords: `energy`×1
5. [https://proofgroup.xyz/writing/venture-situations.html](https://proofgroup.xyz/writing/venture-situations.html) — `en`, 2,476 tokens, 2 env hits — keywords: `erode`×1, `sustainability`×1
6. [https://proofgroup.xyz/writing/tunnels-and-bridges-oh-my.html](https://proofgroup.xyz/writing/tunnels-and-bridges-oh-my.html) — `en`, 1,356 tokens, 1 env hits — keywords: `environment`×1
7. [https://proofgroup.xyz/writing/defi-101-some-basic-primitives.html](https://proofgroup.xyz/writing/defi-101-some-basic-primitives.html) — `en`, 4,959 tokens, 2 env hits — keywords: `conservation`×1, `wasted`×1
8. [https://proofgroup.xyz/writing/on-homeschooling.html](https://proofgroup.xyz/writing/on-homeschooling.html) — `en`, 6,079 tokens, 5 env hits — keywords: `natural`×2, `preserve`×1, `energy`×1, `environment`×1
9. [https://proofgroup.xyz/writing/what-bankers-wont-tell-you.html](https://proofgroup.xyz/writing/what-bankers-wont-tell-you.html) — `en`, 2,760 tokens, 2 env hits — keywords: `air`×1, `eroding`×1
10. [https://proofgroup.xyz/writing/the-market-vs-the-frontier.html](https://proofgroup.xyz/writing/the-market-vs-the-frontier.html) — `en`, 753 tokens, 0 env hits
11. [https://proofgroup.xyz/writing/the-conservation-of-centralization.html](https://proofgroup.xyz/writing/the-conservation-of-centralization.html) — `en`, 959 tokens, 5 env hits — keywords: `conservation`×5
12. [https://proofgroup.xyz/writing/common-rules-for-uncommon-people.html](https://proofgroup.xyz/writing/common-rules-for-uncommon-people.html) — `en`, 1,898 tokens, 0 env hits
13. [https://proofgroup.xyz/writing/the-dark-side-of-data-confessions-of-a-former-data-hitman.html](https://proofgroup.xyz/writing/the-dark-side-of-data-confessions-of-a-former-data-hitman.html) — `en`, 1,673 tokens, 0 env hits
14. [https://proofgroup.xyz/writing/the-ghost-ships-of-crypto.html](https://proofgroup.xyz/writing/the-ghost-ships-of-crypto.html) — `en`, 959 tokens, 0 env hits
15. [https://proofgroup.xyz/writing/what-crypto-investors-and-warren-buffett-can-learn-from-vc.html](https://proofgroup.xyz/writing/what-crypto-investors-and-warren-buffett-can-learn-from-vc.html) — `en`, 1,189 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `conservation` × 7
- `energy` × 2
- `environment` × 2
- `natural` × 2
- `erode` × 1
- `sustainability` × 1
- `wasted` × 1
- `preserve` × 1
- `air` × 1
- `eroding` × 1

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
