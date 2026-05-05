# Word Count Report: https://www.bnbchain.org

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,320
- **env_word_count:** 3
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://bnbchain.org/en](https://bnbchain.org/en)

## Sources cited (pages crawled)

1. [https://bnbchain.org/en](https://bnbchain.org/en) — `en`, 359 tokens, 1 env hits — keywords: `natural`×1
2. [https://bnbchain.org/en/solutions/ai-agent](https://bnbchain.org/en/solutions/ai-agent) — `en`, 975 tokens, 0 env hits
3. [https://bnbchain.org/en/solutions/tokenization/rwa-real-world-assets](https://bnbchain.org/en/solutions/tokenization/rwa-real-world-assets) — `en`, 262 tokens, 0 env hits
4. [https://bnbchain.org/en/solutions/stablecoin](https://bnbchain.org/en/solutions/stablecoin) — `en`, 231 tokens, 0 env hits
5. [https://bnbchain.org/en/solutions/institutions](https://bnbchain.org/en/solutions/institutions) — `en`, 821 tokens, 0 env hits
6. [https://bnbchain.org/en/solutions/meme-coin](https://bnbchain.org/en/solutions/meme-coin) — `en`, 392 tokens, 0 env hits
7. [https://bnbchain.org/en/solutions/tokenization/rwa-tokenization](https://bnbchain.org/en/solutions/tokenization/rwa-tokenization) — `en`, 262 tokens, 0 env hits
8. [https://bnbchain.org/en/bnb-chain-bridge](https://bnbchain.org/en/bnb-chain-bridge) — `en`, 63 tokens, 0 env hits
9. [https://bnbchain.org/en/programs/kickstart](https://bnbchain.org/en/programs/kickstart) — `en`, 358 tokens, 0 env hits
10. [https://bnbchain.org/en/bnb-smart-chain](https://bnbchain.org/en/bnb-smart-chain) — `en`, 796 tokens, 0 env hits
11. [https://bnbchain.org/en/testnet-faucet](https://bnbchain.org/en/testnet-faucet) — `en`, 236 tokens, 0 env hits
12. [https://bnbchain.org/en/cookbook](https://bnbchain.org/en/cookbook) — `en`, 830 tokens, 2 env hits — keywords: `natural`×2
13. [https://bnbchain.org/en/events](https://bnbchain.org/en/events) — `en`, 317 tokens, 0 env hits
14. [https://bnbchain.org/en/bnb-chain-governance](https://bnbchain.org/en/bnb-chain-governance) — `en`, 296 tokens, 0 env hits
15. [https://bnbchain.org/en/blog](https://bnbchain.org/en/blog) — `en`, 2,122 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 3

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
