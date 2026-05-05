# Word Count Report: https://www.longhash.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,037
- **env_word_count:** 1
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://longhash.vc/](https://longhash.vc/)

## Sources cited (pages crawled)

1. [https://longhash.vc/](https://longhash.vc/) — `en`, 25 tokens, 0 env hits
2. [https://longhash.vc/about](https://longhash.vc/about) — `en`, 1 tokens, 0 env hits
3. [https://longhash.vc/accelerator](https://longhash.vc/accelerator) — `en`, 900 tokens, 1 env hits — keywords: `environment`×1
4. [https://longhash.vc/podcast](https://longhash.vc/podcast) — `pl`, 1 tokens, 0 env hits
5. [https://longhash.vc/portfolio](https://longhash.vc/portfolio) — `en`, 1,039 tokens, 0 env hits
6. [https://longhash.vc/writing](https://longhash.vc/writing) — `en`, 1 tokens, 0 env hits
7. [https://longhash.vc/post/automata-the-solution-for-privacy-in-web3](https://longhash.vc/post/automata-the-solution-for-privacy-in-web3) — `en`, 7 tokens, 0 env hits
8. [https://longhash.vc/post/discovery-reputation-the-missing-infrastructure-for-agentic-commerce](https://longhash.vc/post/discovery-reputation-the-missing-infrastructure-for-agentic-commerce) — `en`, 8 tokens, 0 env hits
9. [https://longhash.vc/post/agentic-commerce-why-x402-is-just-the-beginning](https://longhash.vc/post/agentic-commerce-why-x402-is-just-the-beginning) — `en`, 8 tokens, 0 env hits
10. [https://longhash.vc/post/wei-shi-me-virtuals-protocol-zheng-zai-cheng-wei-jie-zhi-bai-yi-mei-yuan-de-chao-ji-du-jiao-shou](https://longhash.vc/post/wei-shi-me-virtuals-protocol-zheng-zai-cheng-wei-jie-zhi-bai-yi-mei-yuan-de-chao-ji-du-jiao-shou) — `ca`, 2 tokens, 0 env hits
11. [https://longhash.vc/post/why-virtuals-protocol-is-a-decacorn-in-the-making](https://longhash.vc/post/why-virtuals-protocol-is-a-decacorn-in-the-making) — `en`, 9 tokens, 0 env hits
12. [https://longhash.vc/post/aidai-li-de-li-ming-jia-mi-huo-bi-jin-hua-de-xin-pian-zhang](https://longhash.vc/post/aidai-li-de-li-ming-jia-mi-huo-bi-jin-hua-de-xin-pian-zhang) — `ko`, 1 tokens, 0 env hits
13. [https://longhash.vc/post/the-dawn-of-ai-agents-a-new-chapter-in-crypto-evolution](https://longhash.vc/post/the-dawn-of-ai-agents-a-new-chapter-in-crypto-evolution) — `en`, 11 tokens, 0 env hits
14. [https://longhash.vc/post/the-proof-is-in-the-phone-why-zama-acquired-kakarot](https://longhash.vc/post/the-proof-is-in-the-phone-why-zama-acquired-kakarot) — `en`, 10 tokens, 0 env hits
15. [https://longhash.vc/post/the-oct-10-liquidation-a-real-time-stress-test-for-cryptos-market-design](https://longhash.vc/post/the-oct-10-liquidation-a-real-time-stress-test-for-cryptos-market-design) — `en`, 14 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 1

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
