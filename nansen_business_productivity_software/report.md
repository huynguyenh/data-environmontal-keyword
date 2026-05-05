# Word Count Report: https://www.nansen.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 29,658
- **env_word_count:** 13
- **env_orientation_raw:** 0.04%

## Sources cited (pages crawled)

1. [https://nansen.ai/](https://nansen.ai/) — `en`, 1,517 tokens, 0 env hits
2. [https://nansen.ai/post/aztec-nansen-permissionless-rewards](https://nansen.ai/post/aztec-nansen-permissionless-rewards) — `en`, 1,874 tokens, 3 env hits — keywords: `preserving`×3
3. [https://nansen.ai/post/are-crypto-transactions-traceable-the-truth-about-blockchain-privacy](https://nansen.ai/post/are-crypto-transactions-traceable-the-truth-about-blockchain-privacy) — `en`, 2,774 tokens, 0 env hits
4. [https://nansen.ai/post/defai-explained-everything-you-need-to-know-about-decentralized-finance-ai](https://nansen.ai/post/defai-explained-everything-you-need-to-know-about-decentralized-finance-ai) — `en`, 2,247 tokens, 0 env hits
5. [https://nansen.ai/post/how-to-stake-solana-on-ledger-complete-guide-for-0-commission-on-sol](https://nansen.ai/post/how-to-stake-solana-on-ledger-complete-guide-for-0-commission-on-sol) — `en`, 1,780 tokens, 3 env hits — keywords: `environment`×3
6. [https://nansen.ai/brand](https://nansen.ai/brand) — `mixed`, 512 tokens, 0 env hits
7. [https://nansen.ai/blog](https://nansen.ai/blog) — `en`, 382 tokens, 0 env hits
8. [https://nansen.ai/affiliates](https://nansen.ai/affiliates) — `en`, 674 tokens, 0 env hits
9. [https://nansen.ai/categories/company](https://nansen.ai/categories/company) — `en`, 719 tokens, 1 env hits — keywords: `erode`×1
10. [https://nansen.ai/post/nansen-points-s03-partner-spotlight-solana-name-service](https://nansen.ai/post/nansen-points-s03-partner-spotlight-solana-name-service) — `en`, 1,800 tokens, 0 env hits
11. [https://nansen.ai/post/top-crypto-analytics-platforms-2025](https://nansen.ai/post/top-crypto-analytics-platforms-2025) — `en`, 3,548 tokens, 0 env hits
12. [https://nansen.ai/post/top-crypto-research-tools-essential-platforms-for-onchain-analysis-market-insights-2025-guide](https://nansen.ai/post/top-crypto-research-tools-essential-platforms-for-onchain-analysis-market-insights-2025-guide) — `en`, 2,938 tokens, 0 env hits
13. [https://nansen.ai/post/the-best-crypto-trading-tools-for-2025-onchain-analytics-advanced-platforms-ai-insights](https://nansen.ai/post/the-best-crypto-trading-tools-for-2025-onchain-analytics-advanced-platforms-ai-insights) — `en`, 2,587 tokens, 0 env hits
14. [https://nansen.ai/post/top-crypto-analytics-platforms-used-by-vcs-for-strategic-insights-due-diligence](https://nansen.ai/post/top-crypto-analytics-platforms-used-by-vcs-for-strategic-insights-due-diligence) — `en`, 2,462 tokens, 3 env hits — keywords: `environment`×3
15. [https://nansen.ai/post/what-is-stader-labs-liquid-staking-platform-for-bigger-rewards](https://nansen.ai/post/what-is-stader-labs-liquid-staking-platform-for-bigger-rewards) — `en`, 3,844 tokens, 3 env hits — keywords: `sustainable`×3

## Env-word breakdown (matched, in original language)

- `environment` × 6
- `preserving` × 3
- `sustainable` × 3
- `erode` × 1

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
