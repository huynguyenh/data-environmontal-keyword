# Word Count Report: https://www.cyber.co

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,277
- **env_word_count:** 6
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://cyber.co/](https://cyber.co/)

## Sources cited (pages crawled)

1. [https://cyber.co/](https://cyber.co/) — `en`, 293 tokens, 1 env hits — keywords: `natural`×1
2. [https://cyber.co/bridge](https://cyber.co/bridge) — `en`, 16 tokens, 0 env hits
3. [https://cyber.co/blog](https://cyber.co/blog) — `en`, 930 tokens, 0 env hits
4. [https://cyber.co/article/more-about-cyber-ai](https://cyber.co/article/more-about-cyber-ai) — `en`, 693 tokens, 1 env hits — keywords: `environments`×1
5. [https://cyber.co/article/what-is-a-social-graph-and-what-people-get-wrong-about-them](https://cyber.co/article/what-is-a-social-graph-and-what-people-get-wrong-about-them) — `en`, 1,628 tokens, 2 env hits — keywords: `water`×1, `environments`×1
6. [https://cyber.co/mint](https://cyber.co/mint) — `?`, 0 tokens, 0 env hits
7. [https://cyber.co/ecosystem](https://cyber.co/ecosystem) — `en`, 1,581 tokens, 0 env hits
8. [https://cyber.co/stake](https://cyber.co/stake) — `en`, 350 tokens, 0 env hits
9. [https://cyber.co/restaking](https://cyber.co/restaking) — `en`, 124 tokens, 0 env hits
10. [https://cyber.co/cyber-id](https://cyber.co/cyber-id) — `en`, 14 tokens, 0 env hits
11. [https://cyber.co/article/sunsetting-cyber-wallet-and-passkey-wallet](https://cyber.co/article/sunsetting-cyber-wallet-and-passkey-wallet) — `en`, 765 tokens, 0 env hits
12. [https://cyber.co/article/cyber-foundation-welcomes-enlightify-inc-20m-investment-in-cyber](https://cyber.co/article/cyber-foundation-welcomes-enlightify-inc-20m-investment-in-cyber) — `en`, 297 tokens, 0 env hits
13. [https://cyber.co/article/cyber-joins-the-crypto-ai-benchmark-alliance-caiba](https://cyber.co/article/cyber-joins-the-crypto-ai-benchmark-alliance-caiba) — `en`, 1,218 tokens, 0 env hits
14. [https://cyber.co/article/reflecting-on-2024](https://cyber.co/article/reflecting-on-2024) — `en`, 863 tokens, 0 env hits
15. [https://cyber.co/article/own-your-identity-with-cyberid](https://cyber.co/article/own-your-identity-with-cyberid) — `en`, 505 tokens, 2 env hits — keywords: `preserves`×1, `preserving`×1

## Env-word breakdown (matched, in original language)

- `environments` × 2
- `natural` × 1
- `water` × 1
- `preserves` × 1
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
