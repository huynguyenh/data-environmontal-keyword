# Word Count Report: https://www.superscrypt.xyz

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 27,525
- **env_word_count:** 9
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://superscrypt.xyz/](https://superscrypt.xyz/)

## Sources cited (pages crawled)

1. [https://superscrypt.xyz/](https://superscrypt.xyz/) — `en`, 185 tokens, 0 env hits
2. [https://superscrypt.xyz/about-us](https://superscrypt.xyz/about-us) — `en`, 10 tokens, 0 env hits
3. [https://superscrypt.xyz/talent](https://superscrypt.xyz/talent) — `en`, 421 tokens, 0 env hits
4. [https://superscrypt.xyz/research](https://superscrypt.xyz/research) — `en`, 395 tokens, 0 env hits
5. [https://superscrypt.xyz/blockchain-interoperability-part-iii-storage-proofs-powering-new-cross-chain-use-cases](https://superscrypt.xyz/blockchain-interoperability-part-iii-storage-proofs-powering-new-cross-chain-use-cases) — `en`, 2,143 tokens, 0 env hits
6. [https://superscrypt.xyz/web3-social-driving-new-forms-of-identity-connection-value-creation](https://superscrypt.xyz/web3-social-driving-new-forms-of-identity-connection-value-creation) — `en`, 2,422 tokens, 0 env hits
7. [https://superscrypt.xyz/blockchain-interoperability-part-i-the-current-state-of-bridging](https://superscrypt.xyz/blockchain-interoperability-part-i-the-current-state-of-bridging) — `en`, 1,836 tokens, 0 env hits
8. [https://superscrypt.xyz/blockchain-interoperability-part-ii-consensus-proofs-trust-minimized-bridging](https://superscrypt.xyz/blockchain-interoperability-part-ii-consensus-proofs-trust-minimized-bridging) — `en`, 1,803 tokens, 0 env hits
9. [https://superscrypt.xyz/web3-social-part-ii-unpacking-the-stack](https://superscrypt.xyz/web3-social-part-ii-unpacking-the-stack) — `en`, 5,196 tokens, 2 env hits — keywords: `sustainable`×1, `environment`×1
10. [https://superscrypt.xyz/uniswapx-moving-toward-intent-centric-swaps](https://superscrypt.xyz/uniswapx-moving-toward-intent-centric-swaps) — `bn`, 3,585 tokens, 0 env hits
11. [https://superscrypt.xyz/identity-part-i-identity-in-the-digital-age](https://superscrypt.xyz/identity-part-i-identity-in-the-digital-age) — `en`, 3,833 tokens, 2 env hits — keywords: `preserving`×2
12. [https://superscrypt.xyz/the-restaking-ecosystem-and-what-comes-next](https://superscrypt.xyz/the-restaking-ecosystem-and-what-comes-next) — `en`, 3,335 tokens, 4 env hits — keywords: `natural`×3, `waters`×1
13. [https://superscrypt.xyz/oracle-extractable-value](https://superscrypt.xyz/oracle-extractable-value) — `en`, 2,124 tokens, 1 env hits — keywords: `externalities`×1
14. [https://superscrypt.xyz/team](https://superscrypt.xyz/team) — `en`, 227 tokens, 0 env hits
15. [https://superscrypt.xyz/our-portfolio](https://superscrypt.xyz/our-portfolio) — `en`, 10 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 3
- `preserving` × 2
- `sustainable` × 1
- `environment` × 1
- `waters` × 1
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
