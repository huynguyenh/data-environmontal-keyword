# Word Count Report: https://www.alertmend.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 30,086
- **env_word_count:** 51
- **env_orientation_raw:** 0.17%

## Multi-language alternates declared by site

- `en` → [https://alertmend.io/](https://alertmend.io/)

## Sources cited (pages crawled)

1. [https://alertmend.io/](https://alertmend.io/) — `en`, 2,556 tokens, 5 env hits — keywords: `environments`×2, `waste`×1, `environment-scoped`×1, `sustainable`×1
2. [https://alertmend.io/about](https://alertmend.io/about) — `en`, 359 tokens, 0 env hits
3. [https://alertmend.io/blogs/Debugging-Kubernetes-Admission-Webhooks.html](https://alertmend.io/blogs/Debugging-Kubernetes-Admission-Webhooks.html) — `en`, 498 tokens, 0 env hits
4. [https://alertmend.io/pricing](https://alertmend.io/pricing) — `en`, 94 tokens, 0 env hits
5. [https://alertmend.io/blog](https://alertmend.io/blog) — `en`, 17,329 tokens, 38 env hits — keywords: `environments`×27, `environment`×6, `natural`×3, `carbon`×2
6. [https://alertmend.io/blogs/Error-Kv-Get-Failed-503-Service-Temporarily-Unavailable.html](https://alertmend.io/blogs/Error-Kv-Get-Failed-503-Service-Temporarily-Unavailable.html) — `en`, 869 tokens, 2 env hits — keywords: `environments`×1, `environment`×1
7. [https://alertmend.io/blogs/DNS-Resolution-Failures-in-Kubernetes.html](https://alertmend.io/blogs/DNS-Resolution-Failures-in-Kubernetes.html) — `en`, 1,071 tokens, 0 env hits
8. [https://alertmend.io/blogs/Kubernetes-Service-Discovery-Failures.html](https://alertmend.io/blogs/Kubernetes-Service-Discovery-Failures.html) — `en`, 1,197 tokens, 0 env hits
9. [https://alertmend.io/blogs/Debugging-Kubernetes-OOMKilled-(Exit-Code-137)-Causes-and-Solutions.html](https://alertmend.io/blogs/Debugging-Kubernetes-OOMKilled-(Exit-Code-137)-Causes-and-Solutions.html) — `en`, 1,000 tokens, 0 env hits
10. [https://alertmend.io/auto-remediation](https://alertmend.io/auto-remediation) — `en`, 846 tokens, 0 env hits
11. [https://alertmend.io/kubernetes-management](https://alertmend.io/kubernetes-management) — `en`, 849 tokens, 1 env hits — keywords: `natural`×1
12. [https://alertmend.io/on-call-management](https://alertmend.io/on-call-management) — `en`, 838 tokens, 0 env hits
13. [https://alertmend.io/kubernetes-cost-optimization](https://alertmend.io/kubernetes-cost-optimization) — `en`, 839 tokens, 2 env hits — keywords: `waste`×1, `wasted`×1
14. [https://alertmend.io/blogs/Errimagepull.html](https://alertmend.io/blogs/Errimagepull.html) — `en`, 886 tokens, 1 env hits — keywords: `environment`×1
15. [https://alertmend.io/blogs/Error-Remote-Origin-Already-Exists-1.html](https://alertmend.io/blogs/Error-Remote-Origin-Already-Exists-1.html) — `en`, 855 tokens, 2 env hits — keywords: `environments`×2

## Env-word breakdown (matched, in original language)

- `environments` × 32
- `environment` × 8
- `natural` × 4
- `waste` × 2
- `carbon` × 2
- `environment-scoped` × 1
- `sustainable` × 1
- `wasted` × 1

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
