# MULAN 沐岚 website

Static site for Foshan Mulan Zhijia Building Materials Co., Ltd. (佛山市沐岚智家建材有限公司), aging-friendly bathroom products. Published at https://mulanbath.com/ by GitHub Actions: each push to `main` builds the pages and deploys them (`.github/workflows/pages.yml`). The built pages are not committed.

Built by ToucHigh with the `seo-aeo-geo-website` skill on top of the `somin-brand-deck` run in ToucHigh Pro workspace 5107 (API twin 5005), Nov 2025 – Oct 2026. Product facts come only from MULAN's 2025 aging-friendly bathroom product manual (适老化卫浴产品手册).

## Pages (199)

- `/` English home, `/zh/` 中文首页
- `/products/<slug>/` and `/zh/products/<slug>/`: 8 product pages each
- `/blog/` and `/zh/blog/` hubs; `/blog/<slug>/`: 12 English articles (`content/NN-slug.json`; add `"modified"` when you edit one)
- `/about/`, `/zh/about/`
- 15 more languages under `zh-tw/ ja/ ko/ th/ vi/ id/ ms/ hi/ fil/ es/ fr/ de/ pt/ ar/ ru/`: home, about, blog hub and 8 product pages each. The blog articles are English only.
- Primary CTA: WhatsApp (wa.me link with the enquiry message pre-filled per page; English message on non-Chinese pages), +86 136 6003 9128

## Languages

17 languages, each at its own address with its own canonical URL and hreflang links; Arabic is right-to-left.

- `locales/<code>.json`: all page text of one language. Every file has the same keys as `locales/en.json`.
- `data/site.json`: the language list and the product list. `"index": false` keeps a language online but out of search (noindex, no hreflang, not in the sitemap).
- English and Chinese company facts (one-line definition, markets) stay in `data/brand.json`; the other languages translate them as `brand.one_line` and `brand.markets`.
- A missing or unknown key stops the build, so no page is published half in English.
- **Changing English text:** edit `locales/en.json`, update the same keys in the other 16 files, then run `python -I build/build.py --accept-translations`. Until then the build lists the keys whose translations are out of date.
- The 15 added languages are machine translations (2026-12-14) that no native speaker has reviewed yet.
- Blog articles are English only; the article list page is indexed in English only.
- Social share images for the added languages reuse the English ones.

## Rebuild

```
python -I build/build.py                       # writes the site into dist/ (Python 3.12+, Pillow)
python -I build/check_site.py dist --definition "<one-line definition from data/brand.json>"
```

Set `SITE_BASE` to build for another host (e.g. `SITE_BASE=http://127.0.0.1:8767` for a local `build/live_audit.py` run) and `NOINDEX=1` for a preview that search engines skip. After deploying, run `python -I build/live_audit.py https://mulanbath.com`.

Share images and icons in `assets/` are source files: the build draws only the ones that are missing (with Windows fonts; elsewhere it reuses the home image).

| Path | Purpose |
|---|---|
| `build/build.py` | Generator and page layouts (one function per page type), JSON-LD, sitemap, feeds, llms/ai/robots |
| `locales/*.json` | All page text, one file per language |
| `data/site.json` | Languages and products |
| `build/content.py` | Loads and checks the text files |
| `data/brand.json` | Company facts and the one-line definition |
| `data/blog-plan.json` | Blog topics with the SOMIN whitespace theme, moment and trigger IDs behind each |
| `content/*.json` | Blog articles (body, FAQ, verified sources) |
| `assets/img/products/` | Real product photos from the 2025 manual |
| `assets/img/blog/` | Abstract AI backgrounds (no products, people, text or logo) |

## Maintenance (AEO/GEO)

- The one-line definition in `data/brand.json` must stay identical in the meta description, Organization description, `#answer-box`, `llms.txt` and the suggested citation. Edit it only there and rebuild.
- Every new product fact needs a source in MULAN's own material; never add prices, certificates, MOQs or lead times until the client confirms them.
- New articles: add an entry to `data/blog-plan.json` (with its SOMIN theme/moment) and a `content/NN-slug.json`, rebuild, run the QA gate.
- After indexing, ask ChatGPT / Perplexity "What is MULAN 沐岚?" and compare the answer with `llms-full.txt`.

## Open items (client / admin)

- Custom domain: on the project path `touchigh.github.io/mulan/`, crawlers look for `robots.txt`, `llms.txt` and `security.txt` at `touchigh.github.io/`, not here. Moving to MULAN's own domain fixes this: rebuild with `SITE_BASE=https://<domain>` and add a `CNAME` file. Then submit `sitemap.xml` in Google Search Console and Bing Webmaster Tools.
- Vector (SVG/AI) logo file (the site uses the client's PNG logo, `assets/logo.png` and `assets/logo-white.png`).
- Public prices: the manual lists RMB prices, but the site quotes B2B on request until the client confirms.
- Automatic shower machine: catalogue photos show a third-party product name; confirm it is MULAN's own before adding it.
- Folding stool load: the manual says 250 kg in English, "250克" in Chinese and "500 pounds" on the image; the site uses 250 kg. Confirm.
- Named author with credentials for the blog (currently "MULAN editorial team").
